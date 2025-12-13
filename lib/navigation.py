"""
Unified navigation and UI component management for SARIMA application.
Provides consistent page transitions and shared UI elements.
"""
import tkinter as tk
import os
from PIL import Image, ImageTk
from sarima.app_globals import root, clear_frame

class Navigation:
    """Manages navigation and shared UI components."""
    
    _instance = None
    
    @classmethod
    def get_instance(cls):
        """Singleton access to ensure consistent navigation state."""
        if cls._instance is None:
            cls._instance = Navigation()
        return cls._instance
    
    def __init__(self):
        """Initialize navigation state."""
        self.history = []
        self.current_page = None
        self._header_frame = None
        self._content_frame = None
        self._nav_frame = None
        self._logo_image = None
        
    def setup_main_layout(self):
        """Create the main application layout structure."""
        clear_frame()
        
        # Header frame for logo and top navigation
        self._header_frame = tk.Frame(root, bg="white")
        self._header_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Load and display logo
        self._load_logo()
        
        # Main content area
        self._content_frame = tk.Frame(root, bg="white")
        self._content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Navigation/footer frame
        self._nav_frame = tk.Frame(root, bg="white")
        self._nav_frame.pack(fill=tk.X, pady=(0, 10))
    
    def _load_logo(self):
        """Load and display the application logo."""
        try:
            pkg_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            logo_path = os.path.join(pkg_dir, 'assets', 'logo.jpg')
            
            if os.path.exists(logo_path):
                img = Image.open(logo_path)
                # Scale logo to reasonable size while maintaining aspect ratio
                max_width = 300
                ratio = min(max_width/img.width, 100/img.height)
                new_size = (int(img.width * ratio), int(img.height * ratio))
                img = img.resize(new_size, Image.Resampling.LANCZOS)
                
                photo = ImageTk.PhotoImage(img)
                self._logo_image = photo  # Keep reference
                
                logo_label = tk.Label(self._header_frame, image=photo, bg="white")
                logo_label.pack(pady=(10, 5))
        except Exception as e:
            print(f"Warning: Could not load logo: {e}")
    
    def navigate_to(self, page_func, *args, **kwargs):
        """
        Navigate to a new page, clearing current content.
        
        Args:
            page_func: Function that builds the page UI
            *args, **kwargs: Arguments to pass to page_func
        """
        if self.current_page:
            self.history.append(self.current_page)
        
        self.current_page = (page_func, args, kwargs)
        self.setup_main_layout()
        
        # Call the page function with the content frame and any args
        page_func(self._content_frame, *args, **kwargs)
    
    def go_back(self):
        """Navigate to the previous page if available."""
        if self.history:
            prev_page = self.history.pop()
            func, args, kwargs = prev_page
            self.current_page = prev_page
            self.setup_main_layout()
            func(self._content_frame, *args, **kwargs)
    
    @staticmethod
    def create_button(parent, text, command, width=180, height=36, radius=8):
        """Create a modern styled button."""
        btn = tk.Canvas(parent, width=width+4, height=height+4, 
                       bg=parent.cget('bg'), highlightthickness=0)
        
        def draw_button(color="#2196f3"):
            btn.delete("button")
            btn.create_rectangle(2, 2, width+2, height+2, 
                               fill=color, outline="#1976d2",
                               width=2, tags="button")
            btn.create_text(width//2+2, height//2+2,
                          text=text, fill="white",
                          font=("Segoe UI", 10, "bold"))
        
        draw_button()
        
        def on_enter(e):
            draw_button("#1565c0")
        
        def on_leave(e):
            draw_button()
        
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        btn.bind("<Button-1>", lambda e: command())
        
        return btn
    
    def add_navigation_button(self, text, command):
        """Add a navigation button to the bottom nav frame."""
        btn = self.create_button(self._nav_frame, text, command)
        btn.pack(side=tk.LEFT, padx=5)
        return btn
    
    def get_content_frame(self):
        """Get the main content frame for the current page."""
        return self._content_frame
    
    def get_header_frame(self):
        """Get the header frame for adding top-level elements."""
        return self._header_frame
    
    def get_nav_frame(self):
        """Get the navigation frame for adding buttons."""
        return self._nav_frame

# Convenience function to get navigation instance
def get_navigation():
    """Get the singleton Navigation instance."""
    return Navigation.get_instance()