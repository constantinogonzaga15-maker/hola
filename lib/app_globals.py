"""
Application global variables and utilities.
"""
import tkinter as tk
from typing import Optional

root: Optional[tk.Tk] = None
commodities = []

def clear_frame():
    """Clear all widgets from the root window."""
    if root:
        for widget in root.winfo_children():
            widget.destroy()

def initialize():
    """Initialize the application globals."""
    global root
    if root is None:
        root = tk.Tk()
        root.title("SARIMA Analysis")
        root.geometry("800x600")
        root.configure(bg="#f0f2f5")