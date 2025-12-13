"""Automated DB flow test (non-GUI):
- Registers a test user
- Verifies login via db.verify_user
- Adds a commodity
- Re-reads commodities to confirm persistence

Run: python -m tests.db_flow_test
"""
import os
import sys
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, ROOT)

from sarima import db


def run_test():
    print("DB flow test starting...")
    # Use a temporary DB file so test data doesn't pollute the project's main DB
    import tempfile
    tmp = tempfile.NamedTemporaryFile(prefix="sarima_test_", suffix=".db", delete=False)
    tmp_path = tmp.name
    tmp.close()
    try:
        db.init_db(path=tmp_path)
        # Use the temporary DB for the rest of this test

        # Create a unique test username to avoid conflicts
        import time
        suffix = str(int(time.time()))
        username = f"test_user_{suffix}"
        email = f"{username}@example.com"
        password = "password123"

        print("Registering user...", username)
        try:
            uid = db.add_user("Test User", username, email, password, role="Client")
            print("Registered user id:", uid)
        except Exception as e:
            print("Could not register user:", e)
            # Try to continue if user exists

        print("Verifying user login...")
        user = db.verify_user(username, password)
        if not user:
            print("Login verification failed for username; trying email...")
            user = db.verify_user(email, password)

        assert user, "User verification failed"
        print("User verified:", user.get("username"))

        # Add a commodity
        print("Adding commodity...")
        cid = db.add_commodity("Test Commodity", "TestBrand", "1kg", "9.99", "TestCategory")
        print("Inserted commodity id:", cid)

        # List commodities and ensure we find the one we added
        rows = db.list_commodities("Test Commodity")
        found = any(r for r in rows if r.get("id") == cid)
        assert found, "Inserted commodity not found in DB"
        print("Commodity persisted and found in DB.")
    finally:
        # Cleanup temporary DB file
        try:
            os.remove(tmp_path)
        except Exception:
            pass


if __name__ == "__main__":
    run_test()
