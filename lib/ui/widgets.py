"""
Modern UI components for the SARIMA application.
"""

import tkinter as tk
from tkinter import ttk
import math
from .theme import COLORS, TYPOGRAPHY, SPACING, SHADOWS, SHAPE

class ModernLabel(tk.Label):
    """Enhanced label with modern styling."""
    def __init__(self, parent, text="", variant="body1", color="text.primary", **kwargs):
        font = TYPOGRAPHY.get(variant, TYPOGRAPHY['body1'])
        if isinstance(color, str) and '.' in color:
            category, shade = color.split('.')
            color = COLORS[category][shade]
        
        super().__init__(
            parent,
            text=text,
            font=font,
            fg=color,
            **kwargs
        )

class ModernInput(tk.Frame):
    """Modern input field with floating label."""
    def __init__(self, parent, label, width=200, show=None, **kwargs):
        super().__init__(parent, bg=COLORS['background']['paper'])
        
        # Container for input and floating label
        self.field_frame = tk.Frame(
            self,
            bg=COLORS['background']['paper'],
            height=50
        )
        self.field_frame.pack(fill=tk.X, pady=SPACING['sm'])
        self.field_frame.pack_propagate(False)
        
        # Entry widget
        self.entry = tk.Entry(
            self.field_frame,
            width=width,
            font=TYPOGRAPHY['body1'],
            bd=0,
            bg=COLORS['grey'][50],
            show=show,
            **kwargs
        )
        self.entry.pack(fill=tk.X, pady=(15, 5))
        
        # Floating label
        self.label = ModernLabel(
            self.field_frame,
            text=label,
            variant="body2",
            color="text.secondary"
        )
        self.label.place(x=2, y=2)
        
        # Bottom lines
        self.line_default = tk.Frame(
            self.field_frame,
            height=1,
            bg=COLORS['divider']
        )
        self.line_default.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.line_active = tk.Frame(
            self.field_frame,
            height=2,
            bg=COLORS['primary']['main']
        )
        self.line_active.pack(fill=tk.X, side=tk.BOTTOM)
        self.line_active.pack_forget()
        
        # Bind events
        self.entry.bind("<FocusIn>", self._on_focus_in)
        self.entry.bind("<FocusOut>", self._on_focus_out)
    
    def _on_focus_in(self, event):
        self.label.configure(
            fg=COLORS['primary']['main'],
            font=TYPOGRAPHY['caption']
        )
        self.label.place(x=2, y=0)
        self.line_default.pack_forget()
        self.line_active.pack(fill=tk.X, side=tk.BOTTOM)
    
    def _on_focus_out(self, event):
        if not self.entry.get():
            self.label.configure(
                fg=COLORS['text']['secondary'],
                font=TYPOGRAPHY['body2']
            )
            self.label.place(x=2, y=2)
        self.line_active.pack_forget()
        self.line_default.pack(fill=tk.X, side=tk.BOTTOM)
    
    def get(self):
        return self.entry.get()
    
    def set(self, value):
        self.entry.delete(0, tk.END)
        self.entry.insert(0, value)

class ModernButton(tk.Canvas):
    """Modern button with hover effects and states."""
    def __init__(self, parent, text, command, width=180, height=36,
                 variant="primary", state="normal"):
        super().__init__(
            parent,
            width=width+4,
            height=height+4,
            bg=parent.cget('bg'),
            highlightthickness=0
        )
        
        self.text = text
        self.command = command
        self.state = state
        self.variant = variant
        
        # Get colors based on variant
        self.colors = COLORS.get(variant, COLORS['primary'])
        
        self.draw_button()
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Button-1>", self._on_click)
    
    def draw_button(self, color_key='main'):
        self.delete("button", "shadow")
        
        # Draw shadow if enabled
        if self.state == "normal":
            shadow = SHADOWS['sm']
            x_offset, y_offset = shadow['offset']
            self.create_rectangle(
                4 + x_offset, 4 + y_offset,
                self.winfo_width() - 2,
                self.winfo_height() - 2,
                fill=shadow['color'],
                outline="",
                tags="shadow"
            )
        
        # Main button shape
        color = self.colors[color_key] if self.state == "normal" else COLORS['grey'][300]
        self.create_rounded_rectangle(
            2, 2,
            self.winfo_width() - 2,
            self.winfo_height() - 2,
            radius=SHAPE['borderRadius']['md'],
            fill=color,
            outline=self.colors['dark'] if self.state == "normal" else COLORS['grey'][400],
            width=2,
            tags="button"
        )
        
        # Button text
        text_color = (self.colors['contrast'] if self.state == "normal"
                     else COLORS['text']['disabled'])
        self.create_text(
            self.winfo_width()//2,
            self.winfo_height()//2,
            text=self.text,
            fill=text_color,
            font=TYPOGRAPHY['button']
        )
    
    def create_rounded_rectangle(self, x1, y1, x2, y2, radius, **kwargs):
        points = [
            x1 + radius, y1,
            x2 - radius, y1,
            x2, y1,
            x2, y1 + radius,
            x2, y2 - radius,
            x2, y2,
            x2 - radius, y2,
            x1 + radius, y2,
            x1, y2,
            x1, y2 - radius,
            x1, y1 + radius,
            x1, y1
        ]
        return self.create_polygon(points, smooth=True, **kwargs)
    
    def _on_enter(self, event):
        if self.state == "normal":
            self.draw_button('dark')
    
    def _on_leave(self, event):
        if self.state == "normal":
            self.draw_button('main')
    
    def _on_click(self, event):
        if self.state == "normal":
            self.draw_button('dark')
            self.command()
            self.after(100, lambda: self.draw_button('main'))
    
    def enable(self):
        self.state = "normal"
        self.draw_button()
    
    def disable(self):
        self.state = "disabled"
        self.draw_button()

class ModernCard(tk.Frame):
    """Modern card container with shadow effect."""
    def __init__(self, parent, title=None, padding=(SPACING['lg'], SPACING['md'])):
        super().__init__(parent, bg=COLORS['background']['paper'])
        
        # Main card with border
        self.card = tk.Frame(
            self,
            bg=COLORS['background']['paper'],
            highlightthickness=1,
            highlightbackground=COLORS['border']
        )
        self.card.pack(fill=tk.BOTH, expand=True)
        
        # Shadow effect
        self.shadow = tk.Canvas(
            self,
            height=5,
            highlightthickness=0,
            bg=COLORS['background']['paper']
        )
        self.shadow.pack(fill=tk.X)
        
        shadow = SHADOWS['md']
        for i in range(5):
            alpha = int(int(shadow['color'][-2:], 16) * (5-i) / 5)
            self.shadow.create_line(
                0, i,
                self.card.winfo_reqwidth(), i,
                fill=f'#{alpha:02x}000000',
                width=1
            )
        
        # Title if provided
        if title:
            self.title = ModernLabel(
                self.card,
                text=title,
                variant="h4"
            )
            self.title.pack(padx=padding[0], pady=(padding[1], 5))
            
            # Separator
            tk.Frame(
                self.card,
                height=1,
                bg=COLORS['divider']
            ).pack(fill=tk.X, padx=padding[0])
        
        # Content frame
        self.content = tk.Frame(self.card, bg=COLORS['background']['paper'])
        self.content.pack(
            fill=tk.BOTH,
            expand=True,
            padx=padding[0],
            pady=padding[1]
        )

class ModernDropdown(ttk.Combobox):
    """Modern styled dropdown selector."""
    def __init__(self, parent, values, width=200):
        # Configure style
        style = ttk.Style()
        style.configure(
            "Modern.TCombobox",
            background=COLORS['background']['paper'],
            fieldbackground=COLORS['grey'][50],
            arrowcolor=COLORS['text']['secondary']
        )
        
        super().__init__(
            parent,
            values=values,
            width=width,
            style="Modern.TCombobox"
        )

class ModernScrollFrame(tk.Frame):
    """Modern scrollable frame with custom scrollbar."""
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        # Create canvas and scrollbar
        self.canvas = tk.Canvas(
            self,
            bg=COLORS['background']['paper'],
            highlightthickness=0
        )
        self.scrollbar = ttk.Scrollbar(
            self,
            orient="vertical",
            command=self.canvas.yview
        )
        
        # Create frame for content
        self.scrolled_frame = tk.Frame(
            self.canvas,
            bg=COLORS['background']['paper']
        )
        
        # Configure canvas
        self.scrolled_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )
        
        self.canvas.create_window(
            (0, 0),
            window=self.scrolled_frame,
            anchor="nw",
            width=self.canvas.winfo_reqwidth()
        )
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        # Layout
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind mouse wheel
        self.bind_mouse_wheel()
    
    def bind_mouse_wheel(self):
        def _on_mousewheel(event):
            self.canvas.yview_scroll(
                int(-1 * (event.delta / 120)),
                "units"
            )
        
        self.canvas.bind_all("<MouseWheel>", _on_mousewheel)
    
    def unbind_mouse_wheel(self):
        self.canvas.unbind_all("<MouseWheel>")