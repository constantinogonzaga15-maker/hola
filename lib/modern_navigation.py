"""
Enhanced navigation system with modern UI components while maintaining backward compatibility.
"""

from .sarima_navigation import SarimaNavigation as BaseNavigation
from .ui.widgets import ModernButton, ModernLabel, ModernCard
from .ui.theme import COLORS, TYPOGRAPHY, SPACING
from .ui.animations import AnimationManager, PageTransitionManager
import tkinter as tk
from PIL import Image, ImageTk
import os
import app_globals

class ModernSarimaNavigation(BaseNavigation):
    """
    Enhanced navigation system that uses modern UI components.
    Inherits from base navigation to maintain compatibility.
    """
    
    def setup_main_layout(self):
        """Enhanced main layout with modern styling."""
        app_globals.clear_frame()
        app_globals.root.configure(bg=COLORS['background']['default'])
        
        # Header with gradient effect
        header_height = 140
        header_canvas = tk.Canvas(
            app_globals.root,
            height=header_height,
            highlightthickness=0
        )
        header_canvas.pack(fill=tk.X)
        
        # Create gradient background
        for i in range(header_height):
            # Gradient from primary dark to primary light
            r = int(21 + (33 - 21) * i / header_height)
            g = int(118 + (150 - 118) * i / header_height)
            b = int(210 + (243 - 210) * i / header_height)
            color = f'#{r:02x}{g:02x}{b:02x}'
            header_canvas.create_line(
                0, i, 
                app_globals.root.winfo_width(), i,
                fill=color, 
                width=1
            )
        
        # Header frame
        self._header_frame = tk.Frame(header_canvas, bg='')
        self._header_frame.pack(fill=tk.X, pady=(10, 0))
        
        # Load logo with enhanced styling
        self._load_logo()
        
        # Modern status display
        status_frame = tk.Frame(self._header_frame, bg='')
        status_frame.pack(anchor="e", padx=20, pady=5)
        
        # User avatar circle
        self._user_canvas = tk.Canvas(
            status_frame,
            width=32,
            height=32,
            highlightthickness=0,
            bg=''
        )
        self._user_canvas.pack(side=tk.LEFT, padx=(0, 10))
        
        # Status label with modern styling
        self._status_label = ModernLabel(
            status_frame,
            text="",
            variant="body1",
            fg=COLORS['background']['paper']
        )
        self._status_label.pack(side=tk.LEFT)
        
        # Content card
        content_card = ModernCard(app_globals.root)
        content_card.pack(fill=tk.BOTH, expand=True,
                         padx=SPACING['lg'],
                         pady=SPACING['md'])
        
        # Main content area
        self._content_frame = content_card.content
        
        # Navigation bar
        nav_container = tk.Frame(
            app_globals.root,
            bg=COLORS['background']['paper']
        )
        nav_container.pack(fill=tk.X, side=tk.BOTTOM)
        
        # Top border for nav
        tk.Frame(
            nav_container,
            height=1,
            bg=COLORS['border']
        ).pack(fill=tk.X)
        
        self._nav_frame = tk.Frame(
            nav_container,
            bg=COLORS['background']['paper']
        )
        self._nav_frame.pack(fill=tk.X, pady=10, padx=20)
        
        self._update_status_display()
    
    def create_button(self, parent, text, command, **kwargs):
        """Create a modern styled button."""
        return ModernButton(parent, text, command, **kwargs)
    
    def show_error(self, message, duration=5000):
        """Show error message with modern styling."""
        if self._content_frame:
            frame = tk.Frame(
                self._content_frame,
                bg=COLORS['error']['light'],
                padx=SPACING['md'],
                pady=SPACING['sm']
            )
            frame.pack(pady=SPACING['sm'], fill=tk.X)
            
            error_text = ModernLabel(
                frame,
                text=message,
                fg=COLORS['error']['main'],
                bg=COLORS['error']['light']
            )
            error_text.pack(side=tk.LEFT)
            
            def dismiss():
                AnimationManager.fade_in(frame)
                frame.after(300, frame.destroy)
            
            dismiss_btn = tk.Label(
                frame,
                text="✕",
                fg=COLORS['error']['main'],
                bg=COLORS['error']['light'],
                cursor="hand2"
            )
            dismiss_btn.pack(side=tk.RIGHT)
            dismiss_btn.bind("<Button-1>", lambda e: dismiss())
            
            if duration:
                frame.after(duration, dismiss)
    
    def show_success(self, message, duration=3000):
        """Show success message with modern styling."""
        if self._content_frame:
            frame = tk.Frame(
                self._content_frame,
                bg=COLORS['success']['light'],
                padx=SPACING['md'],
                pady=SPACING['sm']
            )
            frame.pack(pady=SPACING['sm'], fill=tk.X)
            
            success_text = ModernLabel(
                frame,
                text=message,
                fg=COLORS['success']['main'],
                bg=COLORS['success']['light']
            )
            success_text.pack()
            
            if duration:
                frame.after(duration, lambda: AnimationManager.fade_in(frame))
                frame.after(duration + 300, frame.destroy)
    
    def navigate_to(self, page_func, *args, **kwargs):
        """Navigate with transition animation."""
        if self.current_page:
            self.history.append(self.current_page)
        
        old_content = self._content_frame
        self.current_page = (page_func, args, kwargs)
        self.setup_main_layout()
        
        # Call page function
        page_func(self._content_frame, *args, **kwargs)
        
        # Animate transition if old content exists
        if old_content:
            PageTransitionManager.transition_to(
                old_content,
                self._content_frame,
                effect="fade"
            )
    
    def _update_status_display(self):
        """Update status with user avatar."""
        if self._status_label:
            if self.is_logged_in and self.current_user:
                # Draw user avatar
                self._user_canvas.delete("all")
                
                # Circle background
                self._user_canvas.create_oval(
                    2, 2, 30, 30,
                    fill=COLORS['primary']['light'],
                    outline=COLORS['primary']['main'],
                    width=2
                )
                
                # User initials
                initials = self.current_user[0].upper()
                self._user_canvas.create_text(
                    16, 16,
                    text=initials,
                    fill=COLORS['primary']['contrast'],
                    font=TYPOGRAPHY['button']
                )
                
                # Status text
                status_text = f"Logged in as: {self.current_user}"
                if self.user_role:
                    status_text += f" ({self.user_role})"
                self._status_label.configure(text=status_text)
            else:
                self._user_canvas.delete("all")
                self._status_label.configure(text="Not logged in")

def get_nav():
    """Get the modern navigation instance."""
    if not ModernSarimaNavigation._instance:
        ModernSarimaNavigation._instance = ModernSarimaNavigation()
    return ModernSarimaNavigation._instance