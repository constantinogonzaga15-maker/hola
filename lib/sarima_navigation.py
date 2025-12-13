"""
Enhanced navigation and UI management for SARIMA application.
Provides consistent page transitions, session management, and role-based navigation.
"""
import tkinter as tk
import os
import time
from datetime import datetime, timedelta
from functools import wraps
from PIL import Image, ImageTk
from tkinter import messagebox
import app_globals

class SarimaNavigation:
    """Manages navigation, session state, and shared UI components."""
    
    _instance = None
    SESSION_TIMEOUT = 30  # Session timeout in minutes
    
    @classmethod
    def get_instance(cls):
        """Singleton access to ensure consistent navigation state."""
        if cls._instance is None:
            cls._instance = SarimaNavigation()
        return cls._instance
    
    def __init__(self):
        """Initialize navigation and session state."""
        self.history = []
        self.current_page = None
        self._header_frame = None
        self._content_frame = None
        self._nav_frame = None
        self._logo_image = None
        self._status_label = None
        self._loading_label = None
        
        # Enhanced session state
        self.is_logged_in = False
        self.current_user = None
        self.user_role = None
        self.last_activity = None
        self.session_id = None
        
        # Analysis state
        self.analysis_params = {}
        self.analysis_results = None
        self.analysis_history = []
        
        # Rate limiting
        self.login_attempts = {}
        self.max_attempts = 5
        self.attempt_window = 15  # minutes
        
    def setup_main_layout(self):
        """Create the main application layout with header, content, and navigation."""
        app_globals.clear_frame()
        
        # Set main window properties
        app_globals.root.configure(bg="#f0f2f5")
        app_globals.root.update()  # Ensure geometry is updated
        
        # Create gradient header effect
        header_height = 140
        header_canvas = tk.Canvas(app_globals.root, 
                                height=header_height, 
                                highlightthickness=0)
        header_canvas.pack(fill=tk.X)
        
        # Draw gradient background
        for i in range(header_height):
            # Gradient from #1976d2 to #2196f3
            r = int(25 + (33 - 25) * i / header_height)
            g = int(118 + (150 - 118) * i / header_height)
            b = int(210 + (243 - 210) * i / header_height)
            color = f'#{r:02x}{g:02x}{b:02x}'
            header_canvas.create_line(0, i, app_globals.root.winfo_width(), i, 
                                   fill=color, width=1)
        
        # Header frame with transparent effect
        self._header_frame = tk.Frame(header_canvas, bg='')
        self._header_frame.pack(fill=tk.X, pady=(10, 0))
        
        # Load and display logo with enhanced styling
        self._load_logo()
        
        # Modern status bar with icon
        status_frame = tk.Frame(self._header_frame, bg='')
        status_frame.pack(anchor="e", padx=20, pady=5)
        
        # User icon (circle with initials if logged in)
        self._user_canvas = tk.Canvas(status_frame, 
                                    width=32, height=32,
                                    highlightthickness=0,
                                    bg='')
        self._user_canvas.pack(side=tk.LEFT, padx=(0, 10))
        
        # Status label with enhanced styling
        self._status_label = tk.Label(status_frame, 
                                    text="", 
                                    font=("Segoe UI", 10),
                                    bg='',
                                    fg="white")
        self._status_label.pack(side=tk.LEFT)
        self._update_status_display()
        
        # Main content card
        content_card = tk.Frame(app_globals.root, 
                              bg="white",
                              highlightthickness=1,
                              highlightbackground="#e0e0e0")
        content_card.pack(fill=tk.BOTH, expand=True, 
                         padx=20, pady=20)
        
        # Add subtle shadow effect
        shadow_canvas = tk.Canvas(content_card, 
                                height=4, 
                                highlightthickness=0,
                                bg="white")
        shadow_canvas.pack(fill=tk.X)
        for i in range(4):
            alpha = int(20 * (4-i) / 4)  # Fade from 20 to 0
            shadow_canvas.create_line(0, i, content_card.winfo_reqwidth(), i,
                                   fill=f'#{alpha:02x}000000',
                                   width=1)
        
        # Main content area with padding
        self._content_frame = tk.Frame(content_card, bg="white")
        self._content_frame.pack(fill=tk.BOTH, expand=True,
                               padx=20, pady=20)
        
        # Modern navigation bar
        nav_container = tk.Frame(app_globals.root, bg="#ffffff")
        nav_container.pack(fill=tk.X, side=tk.BOTTOM)
        
        # Top border for nav
        tk.Frame(nav_container, height=1, bg="#e0e0e0").pack(fill=tk.X)
        
        self._nav_frame = tk.Frame(nav_container, bg="#ffffff")
        self._nav_frame.pack(fill=tk.X, pady=10, padx=20)
    
    def _load_logo(self):
        """Load and display the application logo with welcome text overlay."""
        try:
            pkg_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            logo_path = os.path.join(pkg_dir, 'assets', 'logo.jpg')
            
            if os.path.exists(logo_path):
                img = Image.open(logo_path)
                # Scale logo for header
                max_height = 120  # Reasonable header height
                ratio = min(400/img.width, max_height/img.height)
                new_size = (int(img.width * ratio), int(img.height * ratio))
                img = img.resize(new_size, Image.Resampling.LANCZOS)
                
                photo = ImageTk.PhotoImage(img)
                self._logo_image = photo  # Keep reference
                
                # Create canvas for logo and text overlay
                canvas = tk.Canvas(self._header_frame,
                                 width=photo.width(),
                                 height=photo.height(),
                                 bg="white",
                                 highlightthickness=0)
                
                # Draw logo
                canvas.create_image(0, 0, image=photo, anchor="nw")
                
                # Add welcome text overlay
                welcome_y = int(photo.height() * 0.2)  # Position text at 20% from top
                canvas.create_text(photo.width()/2, welcome_y,
                                 text="Welcome to SARIMA",
                                 font=("Segoe UI", 24, "bold"),
                                 fill="#1976d2")
                
                canvas.pack(pady=(10, 5))
        except Exception as e:
            print(f"Warning: Could not load logo: {e}")
            # Fallback text header
            tk.Label(self._header_frame,
                    text="SARIMA Application",
                    font=("Segoe UI", 24, "bold"),
                    bg="white").pack(pady=20)
    
    def _update_status_display(self):
        """Update the session status display in header."""
        if self._status_label:
            if self.is_logged_in and self.current_user:
                status = f"Logged in as: {self.current_user}"
                if self.user_role:
                    status += f" ({self.user_role})"
                self._status_label.config(text=status)
            else:
                self._status_label.config(text="Not logged in")
    
    def set_session(self, username=None, role=None):
        """Update session state and display."""
        self.is_logged_in = bool(username)
        self.current_user = username
        self.user_role = role
        self._update_status_display()
    
    def clear_session(self):
        """Clear session state on logout."""
        self.is_logged_in = False
        self.current_user = None
        self.user_role = None
        self._update_status_display()
    
    def navigate_to(self, page_func, *args, **kwargs):
        """Navigate to a new page, managing history and layout."""
        if self.current_page:
            self.history.append(self.current_page)
        
        self.current_page = (page_func, args, kwargs)
        self.setup_main_layout()
        
        # Call the page function with the content frame and any args
        page_func(self._content_frame, *args, **kwargs)
    
    def go_back(self):
        """Navigate to previous page if available."""
        if self.history:
            prev_page = self.history.pop()
            func, args, kwargs = prev_page
            self.current_page = prev_page
            self.setup_main_layout()
            func(self._content_frame, *args, **kwargs)
    
    def create_button(self, parent, text, command, width=180, height=36, 
                     radius=8, color="#2196f3", hover_color="#1565c0"):
        """Create a modern styled button with consistent look."""
        btn = tk.Canvas(parent, width=width+4, height=height+4,
                       bg=parent.cget('bg'), highlightthickness=0)
        
        def draw_button(fill_color):
            btn.delete("button")
            # Main button rectangle
            btn.create_rectangle(2, 2, width+2, height+2,
                               fill=fill_color,
                               outline="#1976d2" if fill_color == color else hover_color,
                               width=2,
                               tags="button")
            # Button text
            btn.create_text(width//2+2, height//2+2,
                          text=text,
                          fill="white",
                          font=("Segoe UI", 10, "bold"))
        
        draw_button(color)
        
        def on_enter(e):
            draw_button(hover_color)
        
        def on_leave(e):
            draw_button(color)
        
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        btn.bind("<Button-1>", lambda e: command())
        
        return btn
    
    def add_nav_button(self, text, command, side=tk.LEFT):
        """Add a navigation button to the bottom frame."""
        btn = self.create_button(self._nav_frame, text, command)
        btn.pack(side=side, padx=5)
        return btn
    
    def show_error(self, message):
        """Display an error message in the current page."""
        if self._content_frame:
            error_label = tk.Label(self._content_frame,
                                 text=message,
                                 fg="red",
                                 bg="white",
                                 font=("Segoe UI", 10))
            error_label.pack(pady=10)
    
    def get_content_frame(self):
        """Get the main content frame for the current page."""
        return self._content_frame
    
    def get_header_frame(self):
        """Get the header frame for adding top-level elements."""
        return self._header_frame
    
    def get_nav_frame(self):
        """Get the navigation frame for adding buttons."""
        return self._nav_frame

def get_nav():
    """Convenience function to get navigation instance."""
    return SarimaNavigation.get_instance()