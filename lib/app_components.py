import tkinter as tk
from tkinter import messagebox
import hashlib
import re

class EntryField:
    @staticmethod
    def create(parent, show=None, is_password=False, width=250):
        """Create a modern entry field with optional password toggle."""
        frame = tk.Frame(parent, bg="white", width=340, height=36)
        frame.pack_propagate(False)
        
        entry = tk.Entry(frame, font=("Segoe UI", 12), bd=0, relief="flat",
                        bg="white", fg="black", width=width)
        if is_password:
            entry.config(show="*")
        entry.pack(pady=8)
        
        return frame, entry

class ModernButton:
    @staticmethod
    def create(parent, text, command, width=200, height=40):
        """Create a modern-looking button."""
        btn = tk.Button(parent, text=text, command=command,
                       font=("Segoe UI", 11, "bold"),
                       bg="#2196f3", fg="white",
                       activebackground="#1976d2",
                       activeforeground="white",
                       relief="flat", bd=0,
                       width=width, height=height)
        return btn

class Validator:
    @staticmethod
    def email(email):
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return re.match(pattern, email) is not None

    @staticmethod
    def phone(phone):
        pattern = r'^\+?1?\d{9,15}$'
        return re.match(pattern, phone) is not None

    @staticmethod
    def age(age):
        try:
            age_num = int(age)
            return 0 < age_num < 150
        except ValueError:
            return False

    @staticmethod
    def password(password):
        if len(password) < 8:
            return False, "Password must be at least 8 characters long"
        if not any(c.isupper() for c in password):
            return False, "Password must contain at least one uppercase letter"
        if not any(c.islower() for c in password):
            return False, "Password must contain at least one lowercase letter"
        if not any(c.isdigit() for c in password):
            return False, "Password must contain at least one number"
        return True, ""

class Security:
    @staticmethod
    def hash_password(password):
        """Secure password hashing using SHA-256."""
        return hashlib.sha256(password.encode()).hexdigest()

    @staticmethod
    def verify_password(password, hashed):
        """Verify a password against its hash."""
        return Security.hash_password(password) == hashed