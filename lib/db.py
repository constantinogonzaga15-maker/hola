"""
Database models and utilities for SARIMA application.
"""
from typing import Optional, Dict, Any
import sqlite3
import os
import hashlib
import uuid

def get_db_path() -> str:
    """Get the path to the SQLite database file."""
    db_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
    os.makedirs(db_dir, exist_ok=True)
    return os.path.join(db_dir, 'sarima.db')

def init_db() -> None:
    """Initialize the database with required tables."""
    conn = sqlite3.connect(get_db_path())
    c = conn.cursor()
    
    # Create users table
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            is_admin BOOLEAN NOT NULL DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create default admin if none exists
    c.execute('SELECT COUNT(*) FROM users WHERE is_admin = 1')
    if c.fetchone()[0] == 0:
        create_user({
            'name': 'Admin',
            'email': 'admin@example.com',
            'password': 'commodity123',
            'is_admin': True
        })
    
    conn.commit()
    conn.close()

def hash_password(password: str) -> str:
    """Hash a password for storing."""
    salt = uuid.uuid4().hex
    return hashlib.sha256(salt.encode() + password.encode()).hexdigest() + ':' + salt

def verify_password(stored_password: str, provided_password: str) -> bool:
    """Verify a stored password against one provided by user."""
    stored_hash, salt = stored_password.split(':')
    return stored_hash == hashlib.sha256(salt.encode() + provided_password.encode()).hexdigest()

def create_user(user_data: Dict[str, Any]) -> str:
    """Create a new user in the database."""
    conn = sqlite3.connect(get_db_path())
    c = conn.cursor()
    
    user_id = str(uuid.uuid4())
    c.execute('''
        INSERT INTO users (id, name, email, password_hash, is_admin)
        VALUES (?, ?, ?, ?, ?)
    ''', (
        user_id,
        user_data['name'],
        user_data['email'],
        hash_password(user_data['password']),
        user_data.get('is_admin', False)
    ))
    
    conn.commit()
    conn.close()
    return user_id

def verify_user(email: str, password: str) -> Optional[Dict[str, Any]]:
    """Verify user credentials and return user data if valid."""
    conn = sqlite3.connect(get_db_path())
    c = conn.cursor()
    
    c.execute('SELECT * FROM users WHERE email = ?', (email,))
    user = c.fetchone()
    
    if user and verify_password(user[3], password):
        return {
            'id': user[0],
            'name': user[1],
            'email': user[2],
            'is_admin': user[4]
        }
    
    return None

def update_user_profile(user_id: str, data: Dict[str, Any]) -> None:
    """Update user profile information."""
    conn = sqlite3.connect(get_db_path())
    c = conn.cursor()
    
    updates = []
    values = []
    
    if 'name' in data:
        updates.append('name = ?')
        values.append(data['name'])
    if 'email' in data:
        updates.append('email = ?')
        values.append(data['email'])
    
    if updates:
        values.append(user_id)
        c.execute(f'''
            UPDATE users
            SET {', '.join(updates)}
            WHERE id = ?
        ''', values)
        
        conn.commit()
    conn.close()

def set_user_password(user_id: str, new_password: str) -> None:
    """Update user's password."""
    conn = sqlite3.connect(get_db_path())
    c = conn.cursor()
    
    c.execute('''
        UPDATE users
        SET password_hash = ?
        WHERE id = ?
    ''', (hash_password(new_password), user_id))
    
    conn.commit()
    conn.close()

def delete_user_by_id(user_id: str) -> None:
    """Delete a user by their ID."""
    conn = sqlite3.connect(get_db_path())
    c = conn.cursor()
    
    c.execute('DELETE FROM users WHERE id = ?', (user_id,))
    
    conn.commit()
    conn.close()

def list_users() -> list:
    """Get a list of all users."""
    conn = sqlite3.connect(get_db_path())
    c = conn.cursor()
    
    c.execute('SELECT id, name, email, is_admin FROM users')
    users = [{
        'id': row[0],
        'name': row[1],
        'email': row[2],
        'is_admin': row[3]
    } for row in c.fetchall()]
    
    conn.close()
    return users

# Initialize database on module import
init_db()