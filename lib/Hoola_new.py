"""
HOLAA Application - Main UI Module
"""
import os
import tkinter as tk
from tkinter import messagebox, PhotoImage

try:
    from PIL import Image, ImageTk
except ImportError:
    Image = None
    ImageTk = None

class HolaaApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("HOLAA Application")
        self.root.geometry("800x600")
        self.root.configure(bg="white")
        
        # Initialize state
        self.commodities = []
        self.ADMIN_PASSWORD = "commodity123"
        self.ADMIN_PASSWORD_HASH = self.hash_password(self.ADMIN_PASSWORD)
        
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
        import hashlib
        return hashlib.sha256(password.encode()).hexdigest()
            
    def validate_email(self, email):
        """Validate email format."""
        import re
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return re.match(pattern, email) is not None

    def validate_phone(self, phone):
        """Validate phone number format."""
        import re
        pattern = r'^\+?1?\d{9,15}$'
        return re.match(pattern, phone) is not None

    def validate_age(self, age):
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
                eye_canvas.create_oval(left, top, right, bottom, outline="#111111", width=max(1, int(w * 0.08)), fill=bg)
                if opened:
                    cx = (left + right) / 2
                    cy = (top + bottom) / 2
                    r = max(1, w * 0.16)
                    eye_canvas.create_oval(cx - r, cy - r, cx + r, cy + r, fill="#111111", outline="")
                    eye_canvas.create_oval(cx + r*0.35, cy - r*0.25, cx + r*0.55, cy - r*0.05, fill="white", outline="")
                else:
                    eye_canvas.create_line(w * 0.15, h * 0.75, w * 0.85, h * 0.25, fill="#030303", width=max(1, int(w * 0.08)))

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
        text_id = btn_canvas.create_text(w//2+1, h//2+4, text=text, font=("Segoe UI", 13, "bold"), 
                                       fill="white", anchor="center")
        
        def on_enter(e):
            btn_canvas.itemconfig(rect_id, fill="#1565c0")  # darker blue
            
        def on_leave(e):
            btn_canvas.itemconfig(rect_id, fill="#2196f3")  # default blue
            
        btn_canvas.bind("<Enter>", on_enter)
        btn_canvas.bind("<Leave>", on_leave)
        btn_canvas.bind("<Button-1>", lambda e: command())
        
        return btn_canvas

    def show_get_started(self):
        """Display the initial welcome screen."""
        self.clear_frame()
        self.root.configure(bg="white")
        
        # Try to load logo if present
        assets_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
        logo_widget = None
        
        # Try jpg first (Pillow required)
        for name in ("logo.jpg", "mylogo.jpg"):
            path = os.path.join(assets_dir, name)
            if os.path.exists(path) and Image and ImageTk:
                try:
                    img = Image.open(path)
                    img.thumbnail((240, 240), Image.LANCZOS)
                    photo = ImageTk.PhotoImage(img)
                    logo_widget = tk.Label(self.root, image=photo, bg="white")
                    logo_widget.image = photo
                except Exception:
                    logo_widget = None
                break
                
        # Fallback to PNG/GIF
        if not logo_widget:
            for name in ("logo.png", "logo.gif", "mylogo.png"):
                path = os.path.join(assets_dir, name)
                if os.path.exists(path):
                    try:
                        photo = PhotoImage(file=path)
                        logo_widget = tk.Label(self.root, image=photo, bg="white")
                        logo_widget.image = photo
                    except Exception:
                        logo_widget = None
                    break
                    
        if logo_widget:
            logo_widget.pack(pady=(12, 6))

        # Welcome text
        welcome_frame = tk.Frame(self.root, bg="white")
        welcome_frame.place(relx=0.5, rely=0.32, anchor="center")
        
        tk.Label(welcome_frame, text="HOLAA", font=("Times New Roman", 40, "bold"),
                bg="white", fg="#ff8800", anchor="center").grid(row=0, column=0, pady=(0, 0))
                
        tk.Label(welcome_frame, text="Welcome to HOLAA!", font=("Montserrat", 18, "bold"),
                bg="white", anchor="center", justify="center").grid(row=1, column=0)

        # Buttons
        button_frame = tk.Frame(self.root, bg="white")
        button_frame.place(relx=0.5, rely=0.55, anchor="center")
        
        def create_rectangle_button(parent, text, command, row):
            w, h = 200, 48
            canvas = tk.Canvas(parent, width=w, height=h, bg="white", highlightthickness=0)
            
            def draw_button(outline_color, fill_color, text_color):
                canvas.delete("all")
                canvas.create_rectangle(2, 2, w-2, h-2, outline=outline_color, 
                                     width=2, fill=fill_color)
                canvas.create_text(w//2, h//2, text=text, font=("Segoe UI", 14, "bold"),
                                 fill=text_color, anchor="center")
                                 
            draw_button("black", "white", "black")
            
            def on_enter(e):
                draw_button("#1976d2", "#e3f2fd", "#1976d2")
                
            def on_leave(e):
                draw_button("black", "white", "black")
                
            canvas.bind("<Enter>", on_enter)
            canvas.bind("<Leave>", on_leave)
            canvas.bind("<Button-1>", lambda e: command())
            canvas.grid(row=row, column=0, pady=8)
            return canvas

        create_rectangle_button(button_frame, "Login", self.show_login, 0)
        tk.Label(button_frame, text="Or", font=("Arial", 8), bg="white").grid(row=1, column=0, pady=5)
        create_rectangle_button(button_frame, "Register", self.show_register, 2)

def main():
    app = HolaaApp()
    app.run()

if __name__ == "__main__":
    main()