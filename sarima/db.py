import sqlite3
import os
from contextlib import contextmanager
import hashlib
import binascii
import secrets
import typing

# Prefer bcrypt if available; fallback to PBKDF2
try:
    import bcrypt  # type: ignore
    _HAS_BCRYPT = True
except Exception:
    _HAS_BCRYPT = False

DB_FILENAME = os.path.join(os.path.dirname(__file__), "sarima.db")
DEFAULT_TIMEOUT = 5.0
PBKDF2_ITERS = 100_000


def init_db(path: str = None):
    global DB_FILENAME
    if path:
        DB_FILENAME = path
    create_tables()
    # Create a default admin account if none exists.
    # Prefer environment-configured credentials (safer for deployments).
    try:
        import os
        admin_username = os.environ.get("SARIMA_ADMIN_USERNAME", "admin")
        admin_email = os.environ.get("SARIMA_ADMIN_EMAIL", "admin@example.com")
        admin_password = os.environ.get("SARIMA_ADMIN_PASSWORD")

        # run after tables created
        with get_conn() as conn:
            cur = conn.cursor()
            cur.execute("SELECT COUNT(1) as c FROM users WHERE role = 'Admin'")
            row = cur.fetchone()
            if row is None or row["c"] == 0:
                # If password provided via env var, use it. Otherwise fall back to the
                # legacy default for development but emit a clear warning.
                if admin_password:
                    pw = admin_password
                else:
                    pw = "commodity123"
                    print("WARNING: No SARIMA_ADMIN_PASSWORD set; seeding default admin with weak password for development.\nPlease set SARIMA_ADMIN_PASSWORD in production to a secure value.")
                try:
                    add_user(name="Administrator", username=admin_username, email=admin_email, password=pw, role="Admin")
                except Exception:
                    # ignore if already exists concurrently
                    pass
    except Exception:
        pass
    # Ensure good pragmas for concurrency and FK support
    try:
        with get_conn() as conn:
            cur = conn.cursor()
            cur.execute("PRAGMA journal_mode=WAL;")
            cur.execute("PRAGMA foreign_keys=ON;")
    except Exception:
        # Non-fatal; continue
        pass


@contextmanager
def get_conn():
    conn = sqlite3.connect(DB_FILENAME, timeout=DEFAULT_TIMEOUT)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except:
        conn.rollback()
        raise
    finally:
        conn.close()


def create_tables():
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS commodities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            brand TEXT,
            size TEXT,
            price REAL,
            category TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")
        cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            username TEXT UNIQUE,
            email TEXT,
            password_hash TEXT,
            role TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")
        cur.execute("""
        CREATE TABLE IF NOT EXISTS login_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            username TEXT,
            login_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )""")


# -------------------- Commodity helpers --------------------

def add_commodity(name, brand, size, price, category=""):
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO commodities (name, brand, size, price, category) VALUES (?, ?, ?, ?, ?)",
            (name, brand, size, price, category)
        )
        return cur.lastrowid


def update_commodity(cid, name=None, brand=None, size=None, price=None, category=None):
    with get_conn() as conn:
        cur = conn.cursor()
        fields = []
        params = []
        if name is not None:
            fields.append("name = ?"); params.append(name)
        if brand is not None:
            fields.append("brand = ?"); params.append(brand)
        if size is not None:
            fields.append("size = ?"); params.append(size)
        if price is not None:
            fields.append("price = ?"); params.append(price)
        if category is not None:
            fields.append("category = ?"); params.append(category)
        if not fields:
            return
        params.append(cid)
        sql = f"UPDATE commodities SET {', '.join(fields)} WHERE id = ?"
        cur.execute(sql, params)


def delete_commodity(cid):
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM commodities WHERE id = ?", (cid,))


def list_commodities(filter_text=None):
    with get_conn() as conn:
        cur = conn.cursor()
        if filter_text:
            q = f"%{filter_text.lower()}%"
            cur.execute(
                "SELECT * FROM commodities WHERE lower(name) LIKE ? OR lower(brand) LIKE ? OR lower(category) LIKE ? ORDER BY id DESC",
                (q, q, q)
            )
        else:
            cur.execute("SELECT * FROM commodities ORDER BY id DESC")
        return [dict(row) for row in cur.fetchall()]


# -------------------- User helpers --------------------

def hash_password(plain):
    """Backward-compatible SHA256 helper (kept for compatibility)."""
    return hashlib.sha256(plain.encode('utf-8')).hexdigest()


def _pbkdf2_hash(password: str, iterations: int = PBKDF2_ITERS) -> str:
    """Return a string token containing algorithm, iterations, salt, and hash.

    Format: pbkdf2$<iterations>$<salt_hex>$<hash_hex>
    """
    salt = secrets.token_bytes(16)
    dk = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, iterations)
    return f"pbkdf2${iterations}${binascii.hexlify(salt).decode()}${binascii.hexlify(dk).decode()}"


def _verify_pbkdf2(stored_token: str, password: str) -> bool:
    try:
        parts = stored_token.split('$')
        if parts[0] != 'pbkdf2':
            return False
        iterations = int(parts[1])
        salt = binascii.unhexlify(parts[2])
        expected = binascii.unhexlify(parts[3])
        dk = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, iterations)
        return secrets.compare_digest(dk, expected)
    except Exception:
        return False


def make_password_hash(password: str) -> str:
    """Create a secure password hash token.

    If bcrypt is available, use bcrypt and store as 'bcrypt$<hash>'.
    Otherwise fall back to PBKDF2 token format.
    """
    if _HAS_BCRYPT:
        # bcrypt returns the full hash including salt; store with prefix
        hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt(rounds=12))
        return f"bcrypt${hashed.decode('utf-8')}"
    return _pbkdf2_hash(password)


def verify_password_token(stored: str, provided: str) -> bool:
    """Verify a stored password token. Supports new PBKDF2 tokens and legacy SHA256 hex strings.

    Returns True if provided password matches stored token.
    """
    if not stored:
        return False
    if stored.startswith('pbkdf2$'):
        return _verify_pbkdf2(stored, provided)
    if stored.startswith('bcrypt$'):
        if not _HAS_BCRYPT:
            # Can't verify bcrypt without the library
            return False
        try:
            hashed = stored.split('$', 1)[1].encode('utf-8')
            return bcrypt.checkpw(provided.encode('utf-8'), hashed)
        except Exception:
            return False
    # Legacy fallback (plain sha256 hex)
    return secrets.compare_digest(stored, hashlib.sha256(provided.encode('utf-8')).hexdigest())


def add_user(name, username, email, password, role="Client"):
    # Store secure pbkdf2 token
    token = make_password_hash(password)
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("INSERT INTO users (name, username, email, password_hash, role) VALUES (?, ?, ?, ?, ?)",
                    (name, username, email, token, role))
        return cur.lastrowid


def get_user_by_username(username):
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username = ?", (username,))
        row = cur.fetchone()
        return dict(row) if row else None


def get_user_by_email(email):
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE email = ?", (email,))
        row = cur.fetchone()
        return dict(row) if row else None


def verify_user(username, password):
    # Accept either username or email
    u = get_user_by_username(username)
    if not u:
        u = get_user_by_email(username)
    if not u:
        return None
    token = u.get("password_hash")
    if verify_password_token(token, password):
        # Optional: upgrade legacy sha256 hashes to pbkdf2 format on successful login
        if not token.startswith('pbkdf2$'):
            try:
                new_token = make_password_hash(password)
                with get_conn() as conn:
                    cur = conn.cursor()
                    cur.execute("UPDATE users SET password_hash = ? WHERE id = ?", (new_token, u["id"]))
            except Exception:
                pass
        # Log the successful login
        try:
            log_login(u["id"], u["username"])
        except Exception:
            pass  # Non-fatal if logging fails
        return u
    return None


# -------------------- User management helpers --------------------
def list_users():
    """Return list of all users as dicts."""
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("SELECT id, name, username, email, role, created_at FROM users ORDER BY id DESC")
        return [dict(r) for r in cur.fetchall()]


def set_user_password(user_id, new_password):
    """Set a user's password to a new value (admin operation)."""
    token = make_password_hash(new_password)
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("UPDATE users SET password_hash = ? WHERE id = ?", (token, user_id))
        return cur.rowcount


def update_user_profile(user_id, name=None, username=None, email=None, role=None):
    """Update user's profile fields. Only provided fields are changed."""
    fields = []
    params = []
    if name is not None:
        fields.append("name = ?"); params.append(name)
    if username is not None:
        fields.append("username = ?"); params.append(username)
    if email is not None:
        fields.append("email = ?"); params.append(email)
    if role is not None:
        fields.append("role = ?"); params.append(role)
    if not fields:
        return 0
    params.append(user_id)
    sql = f"UPDATE users SET {', '.join(fields)} WHERE id = ?"
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute(sql, params)
        return cur.rowcount


def delete_user_by_id(user_id):
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM users WHERE id = ?", (user_id,))
        return cur.rowcount


# -------------------- Commodity helpers --------------------

def get_commodity_by_id(cid: typing.Union[int, str]):
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM commodities WHERE id = ?", (cid,))
        row = cur.fetchone()
        return dict(row) if row else None


# -------------------- Login History helpers --------------------

def log_login(user_id, username):
    """Record a login event for a user."""
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("INSERT INTO login_history (user_id, username) VALUES (?, ?)", (user_id, username))
        return cur.lastrowid


def get_login_history(user_id=None, limit=None):
    """Get login history. If user_id provided, get only that user's logins. Otherwise get all."""
    with get_conn() as conn:
        cur = conn.cursor()
        if user_id:
            cur.execute(
                "SELECT user_id, username, login_time FROM login_history WHERE user_id = ? ORDER BY login_time DESC LIMIT ?",
                (user_id, limit or 50)
            )
        else:
            cur.execute(
                "SELECT user_id, username, login_time FROM login_history ORDER BY login_time DESC LIMIT ?",
                (limit or 100,)
            )
        return [dict(row) for row in cur.fetchall()]


def get_user_by_id(user_id):
    """Get user record by ID."""
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        row = cur.fetchone()
        return dict(row) if row else None
