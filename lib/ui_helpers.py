"""
UI helper functions for consistent page navigation and window management.
"""
import tkinter as tk
from sarima.app_globals import root, clear_frame

def show_page(page_func):
    """
    Clear the current window and show a new page.
    Args:
        page_func: Function that builds the new page UI
    """
    clear_frame()
    page_func()

def create_child_window(title="Dialog"):
    """
    Create a child window (Toplevel) properly parented to the main window.
    Args:
        title: Window title
    Returns:
        tk.Toplevel: New child window
    """
    window = tk.Toplevel(root)
    window.title(title)
    window.transient(root)  # Make it float on top of main window
    return window

def modern_button(parent, text, command, w=100, h=22, r=7):
    """Create a modern looking canvas button with consistent styling."""
    btn_canvas = tk.Canvas(parent, width=w+3, height=h+6, 
                          bg=parent.cget('bg'), highlightthickness=0)
    # Rectangle button
    rect_id = btn_canvas.create_rectangle(2, 2, w, h+2, 
                                        fill="#2196f3", outline="#1976d2", width=2)
    # Text
    text_id = btn_canvas.create_text(w//2+1, h//2+2, text=text, 
                                   font=("Segoe UI", 10, "bold"), 
                                   fill="white", anchor="center")
    def on_enter(e):
        btn_canvas.itemconfig(rect_id, fill="#1565c0")  # darker blue
    def on_leave(e):
        btn_canvas.itemconfig(rect_id, fill="#2196f3")  # default blue
    btn_canvas.bind("<Enter>", on_enter)
    btn_canvas.bind("<Leave>", on_leave)
    btn_canvas.bind("<Button-1>", lambda e: command())
    btn_canvas.pack(side=tk.LEFT, padx=2)
    return btn_canvas