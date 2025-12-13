"""
Additional modern UI components for enhanced user experience.
"""

import tkinter as tk
from .theme import COLORS, TYPOGRAPHY, SPACING, TRANSITIONS
import time
import math

class ModernTooltip:
    """Modern tooltip with smooth animation."""
    def __init__(self, widget, text):
        self.widget = widget
        self.text = text
        self.tooltip = None
        self.alpha = 0
        
        self.widget.bind("<Enter>", self.show)
        self.widget.bind("<Leave>", self.hide)
    
    def show(self, event=None):
        x, y, _, _ = self.widget.bbox("insert")
        x += self.widget.winfo_rootx() + 25
        y += self.widget.winfo_rooty() + 25
        
        self.tooltip = tk.Toplevel(self.widget)
        self.tooltip.wm_overrideredirect(True)
        self.tooltip.wm_geometry(f"+{x}+{y}")
        
        label = tk.Label(
            self.tooltip,
            text=self.text,
            font=TYPOGRAPHY['caption'],
            justify=tk.LEFT,
            background=COLORS['grey'][800],
            foreground=COLORS['background']['paper'],
            relief=tk.SOLID,
            borderwidth=1,
            padx=SPACING['sm'],
            pady=SPACING['xs']
        )
        label.pack()
        
        self.fade_in()
    
    def fade_in(self):
        if not self.tooltip:
            return
        
        self.alpha = min(1.0, self.alpha + 0.1)
        self.tooltip.attributes('-alpha', self.alpha)
        
        if self.alpha < 1.0:
            self.widget.after(20, self.fade_in)
    
    def fade_out(self):
        if not self.tooltip:
            return
        
        self.alpha = max(0.0, self.alpha - 0.1)
        self.tooltip.attributes('-alpha', self.alpha)
        
        if self.alpha > 0:
            self.widget.after(20, self.fade_out)
        else:
            self.tooltip.destroy()
            self.tooltip = None
    
    def hide(self, event=None):
        if self.tooltip:
            self.fade_out()

class ModernProgressBar(tk.Canvas):
    """Modern progress bar with smooth animation."""
    def __init__(self, parent, width=200, height=4, **kwargs):
        super().__init__(
            parent,
            width=width,
            height=height,
            highlightthickness=0,
            bg=COLORS['grey'][200],
            **kwargs
        )
        
        self.width = width
        self.height = height
        self.value = 0
        self.target_value = 0
        
        self.bar = self.create_rectangle(
            0, 0, 0, height,
            fill=COLORS['primary']['main'],
            width=0
        )
    
    def set_value(self, value):
        """Set progress value with animation."""
        self.target_value = max(0, min(100, value))
        self._animate()
    
    def _animate(self):
        if abs(self.value - self.target_value) > 0.01:
            self.value += (self.target_value - self.value) * 0.2
            self.coords(
                self.bar,
                0, 0,
                self.width * (self.value / 100),
                self.height
            )
            self.after(16, self._animate)

class ModernTabs(tk.Frame):
    """Modern tabbed interface."""
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS['background']['paper'])
        
        self.tabs = {}
        self.current_tab = None
        
        self.tab_bar = tk.Frame(self, bg=COLORS['background']['paper'])
        self.tab_bar.pack(fill=tk.X)
        
        self.content = tk.Frame(self, bg=COLORS['background']['paper'])
        self.content.pack(fill=tk.BOTH, expand=True)
        
        # Bottom border
        self.border = tk.Frame(
            self.tab_bar,
            height=2,
            bg=COLORS['border']
        )
        self.border.pack(fill=tk.X, side=tk.BOTTOM)
    
    def add_tab(self, title, content):
        """Add a new tab."""
        tab_button = tk.Frame(
            self.tab_bar,
            bg=COLORS['background']['paper'],
            cursor="hand2"
        )
        tab_button.pack(side=tk.LEFT, padx=SPACING['sm'])
        
        label = tk.Label(
            tab_button,
            text=title,
            font=TYPOGRAPHY['body1'],
            bg=COLORS['background']['paper'],
            fg=COLORS['text']['secondary'],
            cursor="hand2"
        )
        label.pack(pady=SPACING['sm'])
        
        indicator = tk.Frame(
            tab_button,
            height=2,
            bg=COLORS['primary']['main']
        )
        indicator.pack(fill=tk.X)
        indicator.pack_forget()
        
        self.tabs[title] = {
            'button': tab_button,
            'label': label,
            'indicator': indicator,
            'content': content
        }
        
        def select_tab(event=None):
            self.show_tab(title)
        
        tab_button.bind("<Button-1>", select_tab)
        label.bind("<Button-1>", select_tab)
        
        if not self.current_tab:
            self.show_tab(title)
    
    def show_tab(self, title):
        """Switch to specified tab."""
        if title == self.current_tab:
            return
        
        # Hide current tab
        if self.current_tab:
            current = self.tabs[self.current_tab]
            current['label'].configure(
                fg=COLORS['text']['secondary'],
                font=TYPOGRAPHY['body1']
            )
            current['indicator'].pack_forget()
            current['content'].pack_forget()
        
        # Show new tab
        tab = self.tabs[title]
        tab['label'].configure(
            fg=COLORS['primary']['main'],
            font=TYPOGRAPHY['button']
        )
        tab['indicator'].pack(fill=tk.X)
        tab['content'].pack(fill=tk.BOTH, expand=True)
        
        self.current_tab = title

class ModernRadioGroup(tk.Frame):
    """Modern radio button group."""
    def __init__(self, parent, options, command=None):
        super().__init__(parent, bg=COLORS['background']['paper'])
        
        self.var = tk.StringVar()
        self.command = command
        self.buttons = []
        
        for value, text in options:
            button = self._create_radio(text, value)
            button.pack(anchor=tk.W, pady=2)
            self.buttons.append(button)
    
    def _create_radio(self, text, value):
        frame = tk.Frame(self, bg=COLORS['background']['paper'])
        
        def on_click():
            self.var.set(value)
            if self.command:
                self.command(value)
        
        radio = tk.Canvas(
            frame,
            width=20,
            height=20,
            bg=COLORS['background']['paper'],
            highlightthickness=0,
            cursor="hand2"
        )
        radio.pack(side=tk.LEFT)
        
        # Outer circle
        radio.create_oval(
            2, 2, 18, 18,
            outline=COLORS['primary']['main'],
            width=2
        )
        
        # Inner dot (hidden initially)
        dot = radio.create_oval(
            6, 6, 14, 14,
            fill=COLORS['primary']['main'],
            state=tk.HIDDEN
        )
        
        label = tk.Label(
            frame,
            text=text,
            font=TYPOGRAPHY['body1'],
            bg=COLORS['background']['paper'],
            fg=COLORS['text']['primary'],
            cursor="hand2"
        )
        label.pack(side=tk.LEFT, padx=SPACING['sm'])
        
        def update_state(*args):
            if self.var.get() == value:
                radio.itemconfigure(dot, state=tk.NORMAL)
            else:
                radio.itemconfigure(dot, state=tk.HIDDEN)
        
        self.var.trace('w', update_state)
        frame.bind("<Button-1>", lambda e: on_click())
        radio.bind("<Button-1>", lambda e: on_click())
        label.bind("<Button-1>", lambda e: on_click())
        
        return frame
    
    def get(self):
        return self.var.get()
    
    def set(self, value):
        self.var.set(value)

class ModernCheckbox(tk.Frame):
    """Modern checkbox with animation."""
    def __init__(self, parent, text, command=None):
        super().__init__(parent, bg=COLORS['background']['paper'])
        
        self.checked = tk.BooleanVar()
        self.command = command
        
        self.checkbox = tk.Canvas(
            self,
            width=20,
            height=20,
            bg=COLORS['background']['paper'],
            highlightthickness=0,
            cursor="hand2"
        )
        self.checkbox.pack(side=tk.LEFT)
        
        # Box
        self.box = self.checkbox.create_rectangle(
            2, 2, 18, 18,
            outline=COLORS['primary']['main'],
            width=2
        )
        
        # Checkmark (hidden initially)
        self.check = self.checkbox.create_line(
            5, 10, 9, 14, 15, 6,
            fill=COLORS['primary']['main'],
            width=2,
            state=tk.HIDDEN
        )
        
        self.label = tk.Label(
            self,
            text=text,
            font=TYPOGRAPHY['body1'],
            bg=COLORS['background']['paper'],
            fg=COLORS['text']['primary'],
            cursor="hand2"
        )
        self.label.pack(side=tk.LEFT, padx=SPACING['sm'])
        
        def toggle(event=None):
            self.checked.set(not self.checked.get())
            if self.command:
                self.command()
        
        self.checkbox.bind("<Button-1>", toggle)
        self.label.bind("<Button-1>", toggle)
        
        def update_state(*args):
            if self.checked.get():
                self.checkbox.itemconfigure(self.check, state=tk.NORMAL)
            else:
                self.checkbox.itemconfigure(self.check, state=tk.HIDDEN)
        
        self.checked.trace('w', update_state)
    
    def get(self):
        return self.checked.get()
    
    def set(self, value):
        self.checked.set(value)