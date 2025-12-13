"""
Dashboard page implementation.
"""
import tkinter as tk
from ..app_globals import root, clear_frame
from ..ui.theme import COLORS, TYPOGRAPHY, SPACING
from ..navigation import get_nav

def show_dashboard(user_data):
    """Show the main dashboard."""
    clear_frame()
    nav = get_nav()
    
    # Header
    header = tk.Frame(root, bg=COLORS['primary']['main'])
    header.pack(fill=tk.X, pady=0)
    
    title = tk.Label(
        header,
        text="Dashboard",
        font=TYPOGRAPHY['h4'],
        fg=COLORS['background']['paper'],
        bg=COLORS['primary']['main']
    )
    title.pack(pady=SPACING['md'])
    
    # Content
    content = tk.Frame(root, bg=COLORS['background']['paper'])
    content.pack(fill=tk.BOTH, expand=True, padx=SPACING['lg'], pady=SPACING['md'])
    
    welcome = tk.Label(
        content,
        text=f"Welcome back, {user_data['name']}!",
        font=TYPOGRAPHY['h5'],
        fg=COLORS['text']['primary'],
        bg=COLORS['background']['paper']
    )
    welcome.pack(pady=SPACING['lg'])
    
    # Action buttons
    actions = tk.Frame(content, bg=COLORS['background']['paper'])
    actions.pack(pady=SPACING['md'])
    
    def create_action_button(text, command):
        btn = tk.Button(
            actions,
            text=text,
            font=TYPOGRAPHY['button'],
            fg=COLORS['background']['paper'],
            bg=COLORS['primary']['main'],
            activebackground=COLORS['primary']['dark'],
            activeforeground=COLORS['background']['paper'],
            cursor="hand2",
            command=command,
            width=20
        )
        btn.pack(pady=SPACING['sm'])
        return btn
    
    return {
        'create_action_button': create_action_button
    }