"""
HOLAA Application - Main UI Module
Handles user interface and interactions for the HOLAA system.
"""
import os
import re
import hashlib
import tkinter as tk
from tkinter import messagebox, PhotoImage

try:
    from PIL import Image, ImageTk
except ImportError:
    Image = None
    ImageTk = None

class HolaaApp:
    def __init__(self):
        """Initialize the HOLAA application."""
        self.root = tk.Tk()
        self.root.title("HOLAA Application")
        self.root.geometry("800x600")
        self.root.configure(bg="white")
        
        # Initialize state
        self.commodities = []
        self.ADMIN_PASSWORD = "commodity123"
        self.ADMIN_PASSWORD_HASH = self.hash_password(self.ADMIN_PASSWORD)
        
        # User state
        self.registered_name = None
        self.registered_username = None
        self.registered_role = None
        self.registered_phone = None
        self.registered_email = None
        self.registered_age = None
        self.registered_gender = None
        self.registered_address = None
        self.admin_registered = False
        
        # Start app
        self.show_get_started()
        
    def run(self):
        """Start the application main loop."""
        self.root.mainloop()
        
    def clear_frame(self):
        """Clear all widgets from the root window."""
        for widget in self.root.winfo_children():
            widget.destroy()
            
    @staticmethod
    def hash_password(password):
        """Create secure hash of password."""
        return hashlib.sha256(password.encode()).hexdigest()
    
    @staticmethod
    def validate_email(email):
        """Validate email format."""
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return bool(re.match(pattern, email))

    @staticmethod
    def validate_phone(phone):
        """Validate phone number format."""
        pattern = r'^\+?1?\d{9,15}$'
        return bool(re.match(pattern, phone))

    @staticmethod
    def validate_age(age):
        """Validate age is between 1-150."""
        try:
            age_num = int(age)
            return 0 < age_num < 150
        except ValueError:
            return False
            
    def square_entry(self, parent, show=None, is_password=False, entry_width=250):
        """Create a modern-looking entry widget with optional password toggle."""
        bg = parent.cget('bg') if isinstance(parent, tk.Widget) else 'white'
        frame = tk.Frame(parent, bg=bg, width=340, height=36)
        frame.pack_propagate(False)
        
        # Layout constants
        canvas_w, canvas_h = 340, 36
        pad = 2
        entry_x = 12
        entry_y = 6
        entry_height = 24
        eye_size = 24
        padding_inside = 6

        # Border canvas
        outer = tk.Canvas(frame, width=canvas_w, height=canvas_h, bg=bg, highlightthickness=0)
        outer.create_rectangle(pad, pad, canvas_w - pad - 2, canvas_h - pad - 2,
                           outline="#060606", width=1, fill=bg)
        outer.pack(fill="both", expand=False)

        # Entry widget
        entry = tk.Entry(frame, bd=0, relief="flat", font=("Segoe UI", 12),
                     show="" if show is None else show,
                     bg=bg, fg="black", highlightthickness=0)
        entry.place(x=entry_x, y=entry_y, width=entry_width, height=entry_height)

        # Password eye toggle
        if is_password:
            eye_canvas = tk.Canvas(frame, width=eye_size, height=eye_size, bg=bg, highlightthickness=0)
            shown = [False]  # Use list for nested function access

            def draw_eye(opened=True):
                eye_canvas.delete("all")
                w, h = eye_size, eye_size
                left = w * 0.12
                top = h * 0.30
                right = w * 0.88
                bottom = h * 0.70
                eye_canvas.create_oval(left, top, right, bottom, outline="#111111", 
                                    width=max(1, int(w * 0.08)), fill=bg)
                if opened:
                    cx = (left + right) / 2
                    cy = (top + bottom) / 2
                    r = max(1, w * 0.16)
                    eye_canvas.create_oval(cx - r, cy - r, cx + r, cy + r, fill="#111111", outline="")
                    eye_canvas.create_oval(cx + r*0.35, cy - r*0.25, cx + r*0.55, cy - r*0.05, 
                                        fill="white", outline="")
                else:
                    eye_canvas.create_line(w * 0.15, h * 0.75, w * 0.85, h * 0.25, 
                                        fill="#030303", width=max(1, int(w * 0.08)))

            def toggle_pw(_=None):
                shown[0] = not shown[0]
                entry.config(show="" if shown[0] else "*")
                draw_eye(shown[0])

            draw_eye(False)
            eye_canvas.bind("<Button-1>", toggle_pw)
            entry.config(show="*")

            # Position eye icon
            eye_x = entry_x + entry_width - eye_size - padding_inside
            eye_y = (canvas_h - eye_size) // 2
            eye_canvas.place(x=eye_x, y=eye_y)

        return frame, entry
            
    def modern_button(self, parent, text, command, w=180, h=36, r=8):
        """Create a modern styled button."""
        btn_canvas = tk.Canvas(parent, width=w+3, height=h+8, bg="#F1F4F3", highlightthickness=0)
        # Rectangle shadow
        btn_canvas.create_rectangle(3, h+2, w+1, h+8, fill="#e3f2fd", outline="", width=0)
        # Rectangle button (default)
        rect_id = btn_canvas.create_rectangle(2, 2, w, h+2, fill="#2196f3", outline="#1976d2", width=2)
        # Text
        btn_canvas.create_text(w//2+1, h//2+4, text=text, font=("Segoe UI", 13, "bold"), 
                             fill="white", anchor="center")
        
        def on_enter(e):
            btn_canvas.itemconfig(rect_id, fill="#1565c0")  # darker blue
            
        def on_leave(e):
            btn_canvas.itemconfig(rect_id, fill="#2196f3")  # default blue
            
        btn_canvas.bind("<Enter>", on_enter)
        btn_canvas.bind("<Leave>", on_leave)
        btn_canvas.bind("<Button-1>", lambda e: command())
        
        btn_canvas.pack(pady=4)
        return btn_canvas

def main():
    app = HolaaApp()
    app.run()

if __name__ == "__main__":
    main()