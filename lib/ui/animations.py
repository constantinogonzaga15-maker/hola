"""
Animation and transition effects for the SARIMA application.
"""

import tkinter as tk
from .theme import TRANSITIONS, COLORS
import math
import time

class AnimationManager:
    """Manages smooth animations and transitions."""
    
    @staticmethod
    def fade_in(widget, duration=TRANSITIONS['duration']['standard']):
        """Fade in a widget gradually."""
        widget.update()
        
        # Create overlay canvas
        overlay = tk.Canvas(
            widget.master,
            width=widget.winfo_width(),
            height=widget.winfo_height(),
            highlightthickness=0,
            bg=COLORS['background']['paper']
        )
        overlay.place(x=widget.winfo_x(), y=widget.winfo_y())
        
        start_time = time.time()
        
        def update_alpha():
            elapsed = (time.time() - start_time) * 1000
            if elapsed < duration:
                # Calculate alpha using easeOut function
                progress = elapsed / duration
                alpha = int(255 * (1 - math.pow(1 - progress, 2)))
                overlay.configure(bg=f'#{alpha:02x}ffffff')
                widget.after(16, update_alpha)
            else:
                overlay.destroy()
        
        update_alpha()
    
    @staticmethod
    def slide_in(widget, direction="right", duration=TRANSITIONS['duration']['standard']):
        """Slide in a widget from the specified direction."""
        widget.update()
        
        # Store original position
        original_x = widget.winfo_x()
        original_y = widget.winfo_y()
        
        # Set initial position based on direction
        if direction == "right":
            widget.place(x=original_x + widget.winfo_width(), y=original_y)
        elif direction == "left":
            widget.place(x=original_x - widget.winfo_width(), y=original_y)
        elif direction == "down":
            widget.place(x=original_x, y=original_y + widget.winfo_height())
        elif direction == "up":
            widget.place(x=original_x, y=original_y - widget.winfo_height())
        
        start_time = time.time()
        
        def update_position():
            elapsed = (time.time() - start_time) * 1000
            if elapsed < duration:
                # Calculate position using easeOut function
                progress = elapsed / duration
                t = 1 - math.pow(1 - progress, 2)
                
                if direction in ["left", "right"]:
                    current_x = original_x + (widget.winfo_width() * (1 - t) * 
                                           (1 if direction == "right" else -1))
                    widget.place(x=current_x, y=original_y)
                else:
                    current_y = original_y + (widget.winfo_height() * (1 - t) *
                                           (1 if direction == "down" else -1))
                    widget.place(x=original_x, y=current_y)
                
                widget.after(16, update_position)
            else:
                widget.place(x=original_x, y=original_y)
        
        update_position()
    
    @staticmethod
    def zoom_in(widget, duration=TRANSITIONS['duration']['standard']):
        """Zoom in a widget from the center."""
        widget.update()
        
        # Create temporary canvas for scaling effect
        temp = tk.Canvas(
            widget.master,
            width=widget.winfo_width(),
            height=widget.winfo_height(),
            highlightthickness=0,
            bg=widget.cget('bg')
        )
        temp.place(
            x=widget.winfo_x(),
            y=widget.winfo_y()
        )
        
        # Hide original widget temporarily
        widget.place_forget()
        
        start_time = time.time()
        
        def update_scale():
            elapsed = (time.time() - start_time) * 1000
            if elapsed < duration:
                # Calculate scale using easeOut function
                progress = elapsed / duration
                scale = math.pow(progress, 2)
                
                temp.delete("all")
                temp.configure(
                    width=widget.winfo_width() * scale,
                    height=widget.winfo_height() * scale
                )
                
                # Adjust position to keep centered
                temp.place(
                    x=widget.winfo_x() + (widget.winfo_width() * (1 - scale) / 2),
                    y=widget.winfo_y() + (widget.winfo_height() * (1 - scale) / 2)
                )
                
                widget.after(16, update_scale)
            else:
                temp.destroy()
                widget.place(x=widget.winfo_x(), y=widget.winfo_y())
        
        update_scale()

class PageTransitionManager:
    """Manages transitions between pages."""
    
    @staticmethod
    def transition_to(old_frame, new_frame, effect="fade"):
        """Transition from one frame to another with the specified effect."""
        if effect == "fade":
            # Fade out old frame
            overlay = tk.Canvas(
                old_frame.master,
                width=old_frame.winfo_width(),
                height=old_frame.winfo_height(),
                highlightthickness=0,
                bg=old_frame.cget('bg')
            )
            overlay.place(x=old_frame.winfo_x(), y=old_frame.winfo_y())
            
            duration = TRANSITIONS['duration']['standard']
            start_time = time.time()
            
            def fade_out():
                elapsed = (time.time() - start_time) * 1000
                if elapsed < duration:
                    progress = elapsed / duration
                    alpha = int(255 * progress)
                    overlay.configure(bg=f'#{alpha:02x}ffffff')
                    old_frame.after(16, fade_out)
                else:
                    old_frame.pack_forget()
                    overlay.destroy()
                    new_frame.pack(fill=tk.BOTH, expand=True)
                    AnimationManager.fade_in(new_frame)
            
            fade_out()
        
        elif effect == "slide":
            # Position new frame
            new_frame.place(
                x=old_frame.winfo_width(),
                y=old_frame.winfo_y()
            )
            
            duration = TRANSITIONS['duration']['standard']
            start_time = time.time()
            
            def slide():
                elapsed = (time.time() - start_time) * 1000
                if elapsed < duration:
                    progress = elapsed / duration
                    t = 1 - math.pow(1 - progress, 2)
                    
                    old_frame.place(
                        x=-old_frame.winfo_width() * t,
                        y=old_frame.winfo_y()
                    )
                    new_frame.place(
                        x=old_frame.winfo_width() * (1 - t),
                        y=new_frame.winfo_y()
                    )
                    
                    old_frame.after(16, slide)
                else:
                    old_frame.place_forget()
                    new_frame.pack(fill=tk.BOTH, expand=True)
            
            slide()
        
        else:  # Simple replace
            old_frame.pack_forget()
            new_frame.pack(fill=tk.BOTH, expand=True)