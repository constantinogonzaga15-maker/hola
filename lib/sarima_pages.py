"""
SARIMA application pages using the enhanced navigation system.
"""
import tkinter as tk
from tkinter import messagebox
import re
from lib.sarima_navigation import get_nav
import app_globals
from get_started import show_get_started
from lib.sarima_analysis import show_analysis_setup, show_history
from lib.pages.profile import show_profile
try:
    # top-level admin/user management lives in SARIMA_pages.py (legacy)
    from SARIMA_pages import show_user_management
except Exception:
    show_user_management = None

def show_login_page(content_frame):
    """Show the login page with enhanced navigation."""
    nav = get_nav()
    
    # Login form frame
    form_frame = tk.Frame(content_frame, bg="white")
    form_frame.pack(pady=20, padx=20)
    
    # Username
    tk.Label(form_frame, text="Username:", bg="white", font=("Segoe UI", 10)).pack(anchor="w", pady=(0, 5))
    username_entry = tk.Entry(form_frame, width=30)
    username_entry.pack(pady=(0, 15))
    
    # Password
    tk.Label(form_frame, text="Password:", bg="white", font=("Segoe UI", 10)).pack(anchor="w", pady=(0, 5))
    password_entry = tk.Entry(form_frame, width=30, show="*")
    password_entry.pack(pady=(0, 20))
    
    def login_action():
        username = username_entry.get().strip()
        password = password_entry.get().strip()
        
        if not username or not password:
            nav.show_error("Please enter both username and password")
            return
            
        try:
            from db import verify_user
            user_data = verify_user(username, password)
            if user_data:
                nav.set_session(username=user_data['username'], role=user_data['role'])
                nav.navigate_to(show_dashboard)
            else:
                nav.show_error("Invalid username or password")
        except Exception as e:
            nav.show_error(f"Login error: {str(e)}")
    
    # Login button
    nav.create_button(form_frame, "Login", login_action).pack(pady=10)
    
    # Navigation buttons
    nav.add_nav_button("Back to Start", lambda: nav.navigate_to(show_get_started))
    nav.add_nav_button("Register", lambda: nav.navigate_to(show_register), side=tk.RIGHT)

def show_register(content_frame):
    """Show the registration page with enhanced navigation."""
    nav = get_nav()
    
    form_frame = tk.Frame(content_frame, bg="white")
    form_frame.pack(pady=20, padx=20)
    
    # Username
    tk.Label(form_frame, text="Username:", bg="white", font=("Segoe UI", 10)).pack(anchor="w", pady=(0, 5))
    username_entry = tk.Entry(form_frame, width=30)
    username_entry.pack(pady=(0, 15))
    
    # Email
    tk.Label(form_frame, text="Email:", bg="white", font=("Segoe UI", 10)).pack(anchor="w", pady=(0, 5))
    email_entry = tk.Entry(form_frame, width=30)
    email_entry.pack(pady=(0, 15))
    
    # Password
    tk.Label(form_frame, text="Password:", bg="white", font=("Segoe UI", 10)).pack(anchor="w", pady=(0, 5))
    password_entry = tk.Entry(form_frame, width=30, show="*")
    password_entry.pack(pady=(0, 15))
    
    # Confirm Password
    tk.Label(form_frame, text="Confirm Password:", bg="white", font=("Segoe UI", 10)).pack(anchor="w", pady=(0, 5))
    confirm_entry = tk.Entry(form_frame, width=30, show="*")
    confirm_entry.pack(pady=(0, 20))
    
    def register_action():
        username = username_entry.get().strip()
        email = email_entry.get().strip()
        password = password_entry.get()
        confirm = confirm_entry.get()
        
        if not all([username, email, password, confirm]):
            nav.show_error("Please fill in all fields")
            return
            
        if password != confirm:
            nav.show_error("Passwords do not match")
            return
            
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            nav.show_error("Please enter a valid email address")
            return
            
        try:
            from db import create_user
            if create_user(username, email, password):
                messagebox.showinfo("Success", "Registration successful! Please login.")
                nav.navigate_to(show_login_page)
            else:
                nav.show_error("Registration failed. Username may be taken.")
        except Exception as e:
            nav.show_error(f"Registration error: {str(e)}")
    
    # Register button
    nav.create_button(form_frame, "Register", register_action).pack(pady=10)
    
    # Navigation
    nav.add_nav_button("Back", lambda: nav.navigate_to(show_login_page))

def show_dashboard(content_frame):
    """Show the main dashboard after login."""
    nav = get_nav()
    
    # Welcome message
    tk.Label(content_frame, 
            text=f"Welcome {nav.current_user}!",
            font=("Segoe UI", 16, "bold"),
            bg="white").pack(pady=(0, 20))
    
    # Main actions frame
    actions_frame = tk.Frame(content_frame, bg="white")
    actions_frame.pack(pady=20)
    
    def create_action_button(text, command):
        return nav.create_button(actions_frame, text, command, width=200).pack(pady=5)
    
    # Main action buttons
    create_action_button("New SARIMA Analysis", lambda: nav.navigate_to(show_analysis_setup))
    create_action_button("View Past Analyses", lambda: nav.navigate_to(show_history))
    
    if nav.user_role == "admin":
        create_action_button("User Management", lambda: nav.navigate_to(show_user_management))
    
    create_action_button("My Profile", lambda: nav.navigate_to(show_profile))
    
    # Navigation
    nav.add_nav_button("Logout", lambda: logout_action())
    
def logout_action():
    """Handle user logout."""
    nav = get_nav()
    nav.clear_session()
    nav.navigate_to(show_login_page)

# Export the entry point for the application
def initialize_app():
    """Initialize the application with navigation."""
    nav = get_nav()
    nav.setup_main_layout()
    nav.navigate_to(show_login_page)

if __name__ == "__main__":
    initialize_app()
    if getattr(app_globals, 'root', None):
        app_globals.root.mainloop()