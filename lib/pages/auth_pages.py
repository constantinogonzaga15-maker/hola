"""
Modern login and authentication pages with enhanced UI.
"""

import tkinter as tk
import time
from lib.modern_navigation import get_nav
from lib.ui.widgets import ModernInput, ModernButton, ModernCard, ModernLabel
from lib.ui.theme import COLORS, SPACING, TYPOGRAPHY
from lib.ui.animations import AnimationManager
from lib.sarima_pages import show_dashboard
from lib.db import verify_user, create_user
import re

__all__ = ['show_login', 'show_register']

def create_auth_card(content_frame, title):
    """Create a centered authentication card with consistent styling."""
    # Container for centering
    container = tk.Frame(content_frame, bg=COLORS['background']['default'])
    container.pack(fill=tk.BOTH, expand=True)
    
    # Center the card
    container.grid_rowconfigure(0, weight=1)
    container.grid_columnconfigure(0, weight=1)
    
    # Create card with drop shadow
    card = ModernCard(
        container,
        title=title,
        padding=(SPACING['xl'], SPACING['lg'])
    )
    card.grid(row=0, column=0)
    
    return card.content

def show_login_page(content_frame):
    """Enhanced login page with modern UI components."""
    nav = get_nav()
    
    # Create centered login card
    form_frame = create_auth_card(content_frame, "Login")
    
    # Welcome message
    ModernLabel(
        form_frame,
        text="Welcome back! Please log in to continue.",
        variant="body1",
        color="text.secondary"
    ).pack(pady=(0, SPACING['xl']))
    
    # Username input
    username_input = ModernInput(form_frame, "Username", width=30)
    username_input.pack(pady=SPACING['md'])
    
    # Password input
    password_input = ModernInput(form_frame, "Password", width=30, show="*")
    password_input.pack(pady=SPACING['md'])
    
    # Error message placeholder
    error_label = ModernLabel(form_frame, "", fg=COLORS['error']['main'])
    error_label.pack(pady=SPACING['sm'])
    
    def validate_login():
        username = username_input.get().strip()
        password = password_input.get().strip()
        
        if not username or not password:
            error_label.configure(text="Please enter both username and password")
            return False
            
        return True
    
    def login_action():
        if not validate_login():
            return
            
        try:
            # Check rate limiting
            from lib.security.security_config import security_config
            username = username_input.get().strip()
            password = password_input.get().strip()
            
            is_limited, retry_after = security_config.check_login_rate_limit(username)
            if is_limited:
                error_label.configure(
                    text=f"Too many attempts. Please try again in {retry_after} seconds."
                )
                return
            
            # Validate password policy
            is_valid, msg = security_config.check_password_policy(password)
            if not is_valid:
                error_label.configure(text=msg)
                return
            
            # Attempt login
            user_data = verify_user(username, password)
            
            if user_data:
                nav.set_session(
                    username=user_data['username'],
                    role=user_data['role'],
                    start_time=time.time()
                )
                nav.show_success("Login successful!")
                nav.navigate_to(show_dashboard)
            else:
                error_label.configure(text="Invalid username or password")
        except Exception as e:
            error_label.configure(text=f"Login error: {str(e)}")
    
    # Login button
    button_frame = tk.Frame(form_frame, bg=COLORS['background']['paper'])
    button_frame.pack(pady=SPACING['lg'])
    
    login_btn = ModernButton(
        button_frame,
        "Login",
        login_action,
        variant="primary",
        width=200
    )
    login_btn.pack()
    
    # Divider
    divider_frame = tk.Frame(form_frame, bg=COLORS['background']['paper'])
    divider_frame.pack(fill=tk.X, pady=SPACING['lg'])
    
    tk.Frame(
        divider_frame,
        height=1,
        bg=COLORS['divider']
    ).pack(fill=tk.X, pady=SPACING['sm'])
    
    ModernLabel(
        divider_frame,
        "Don't have an account?",
        variant="body2",
        color="text.secondary"
    ).pack(pady=SPACING['sm'])
    
    # Register button
    ModernButton(
        form_frame,
        "Create Account",
        lambda: nav.navigate_to(show_register),
        variant="secondary",
        width=200
    ).pack()
    
    # Animate entrance
    AnimationManager.fade_in(form_frame)

def show_register(content_frame):
    """Enhanced registration page with modern UI."""
    nav = get_nav()
    
    # Create centered registration card
    form_frame = create_auth_card(content_frame, "Create Account")
    
    # Welcome message
    ModernLabel(
        form_frame,
        text="Join us! Create your account to get started.",
        variant="body1",
        color="text.secondary"
    ).pack(pady=(0, SPACING['xl']))
    
    # Input fields
    username_input = ModernInput(form_frame, "Username", width=30)
    username_input.pack(pady=SPACING['md'])
    
    email_input = ModernInput(form_frame, "Email", width=30)
    email_input.pack(pady=SPACING['md'])
    
    password_input = ModernInput(form_frame, "Password", width=30, show="*")
    password_input.pack(pady=SPACING['md'])
    
    confirm_input = ModernInput(form_frame, "Confirm Password", width=30, show="*")
    confirm_input.pack(pady=SPACING['md'])
    
    # Error message placeholder
    error_label = ModernLabel(form_frame, "", fg=COLORS['error']['main'])
    error_label.pack(pady=SPACING['sm'])
    
    def validate_registration():
        username = username_input.get().strip()
        email = email_input.get().strip()
        password = password_input.get()
        confirm = confirm_input.get()
        
        if not all([username, email, password, confirm]):
            error_label.configure(text="Please fill in all fields")
            return False
            
        if password != confirm:
            error_label.configure(text="Passwords do not match")
            return False
            
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            error_label.configure(text="Please enter a valid email address")
            return False
            
        return True
    
    def register_action():
        if not validate_registration():
            return
            
        try:
            from db import create_user
            if create_user(
                username_input.get().strip(),
                email_input.get().strip(),
                password_input.get()
            ):
                nav.show_success("Registration successful! Please login.")
                nav.navigate_to(show_login_page)
            else:
                error_label.configure(text="Registration failed. Username may be taken.")
        except Exception as e:
            error_label.configure(text=f"Registration error: {str(e)}")
    
    # Register button
    button_frame = tk.Frame(form_frame, bg=COLORS['background']['paper'])
    button_frame.pack(pady=SPACING['lg'])
    
    ModernButton(
        button_frame,
        "Create Account",
        register_action,
        variant="primary",
        width=200
    ).pack()
    
    # Back to login
    ModernButton(
        form_frame,
        "Back to Login",
        lambda: nav.navigate_to(show_login_page),
        variant="secondary",
        width=200
    ).pack(pady=SPACING['md'])
    
    # Animate entrance
    AnimationManager.fade_in(form_frame)