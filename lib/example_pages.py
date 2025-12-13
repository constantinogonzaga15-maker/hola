"""
Example page implementation using the unified navigation system.
"""
import tkinter as tk
from .navigation import get_navigation

def show_home_page(content_frame):
    """Example home page using the navigation system."""
    nav = get_navigation()
    
    # Add page title
    tk.Label(content_frame, text="Welcome to SARIMA",
             font=("Segoe UI", 24, "bold"),
             bg="white").pack(pady=(20, 40))
    
    # Add some content
    button_frame = tk.Frame(content_frame, bg="white")
    button_frame.pack(pady=20)
    
    # Create navigation buttons using the unified style
    nav.create_button(button_frame, "Login", 
                     lambda: nav.navigate_to(show_login_page)).pack(pady=10)
    nav.create_button(button_frame, "Register", 
                     lambda: nav.navigate_to(show_register_page)).pack(pady=10)

def show_login_page(content_frame):
    """Example login page using the navigation system."""
    nav = get_navigation()
    
    tk.Label(content_frame, text="Login",
             font=("Segoe UI", 20, "bold"),
             bg="white").pack(pady=(20, 30))
    
    # Add back button to navigation area
    nav.add_navigation_button("Back", nav.go_back)

def show_register_page(content_frame):
    """Example registration page using the navigation system."""
    nav = get_navigation()
    
    tk.Label(content_frame, text="Register",
             font=("Segoe UI", 20, "bold"),
             bg="white").pack(pady=(20, 30))
    
    # Add back button to navigation area
    nav.add_navigation_button("Back", nav.go_back)