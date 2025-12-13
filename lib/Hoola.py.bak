import tkinter as tk
from tkinter import messagebox
from tkinter import PhotoImage
import os

# Import UI components and validation functions
from .ui_components import square_entry, modern_button
from .ui_config import FONT_CONFIG, COLOR_CONFIG, BUTTON_CONFIG
from .validation import validate_email, validate_phone, validate_age, validate_password, hash_password

# Optional PIL imports for enhanced image support
try:
    from PIL import Image, ImageTk
except ImportError:
    Image = None
    ImageTk = None

# Application state
class AppState:
    """Global application state container."""
    def __init__(self):
        self.commodities = []
        self.ADMIN_PASSWORD = "commodity123"
        self.ADMIN_PASSWORD_HASH = hash_password(self.ADMIN_PASSWORD)
        
# Initialize global state
app_state = AppState()

def show_admin_account_confirmation():
    clear_frame()
    tk.Label(root, text="Admin Account Confirmation", font=("Segoe UI", 22, "bold"), fg="black", bg="white").pack(pady=40)
    tk.Label(root, text="Please fill up the following fields to confirm your admin account:", font=("Segoe UI", 13), fg="black", bg="white").pack(pady=10)
    form = tk.Frame(root, bg="#F4F8F7")
    form.pack(pady=10)
    # Email field
    tk.Label(form, text="Email:", font=("Segoe UI", 11), bg="#E6EAE8").grid(row=0, column=0, sticky="e", padx=6, pady=4)
    email_entry = tk.Entry(form, font=("Segoe UI", 11), width=28)
    email_entry.grid(row=0, column=1, padx=6, pady=4)
    # Admin Password field
    tk.Label(form, text="Admin Password:", font=("Segoe UI", 11), bg="#E9EFED").grid(row=1, column=0, sticky="e", padx=6, pady=4)
    password_entry = tk.Entry(form, font=("Segoe UI", 11), show="*", width=28)
    password_entry.grid(row=1, column=1, padx=6, pady=4)

    def confirm_admin():
        import hashlib
        entered_password = password_entry.get()
        email = email_entry.get()
        
        # Use proper password hashing
        hashed_password = hashlib.sha256(entered_password.encode()).hexdigest()
        
        # In a real application, these would be stored in a secure database
        ADMIN_PASSWORD_HASH = hashlib.sha256("commodity123".encode()).hexdigest()
        
        if not validate_email(email):
            messagebox.showerror("Error", "Please enter a valid email address.")
            return
            
        if hashed_password == ADMIN_PASSWORD_HASH:
            show_admin()
        else:
            messagebox.showerror("Error", "Incorrect admin password.")

    confirm_btn = tk.Button(root, text="Confirm", command=confirm_admin, bg="#1976d2", fg="white", font=("Segoe UI", 11, "bold"))
    confirm_btn.pack(pady=20)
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

# Global state
commodities = []
ADMIN_PASSWORD = "commodity123"

def hash_password(password):
    """Create secure hash of password."""
    import hashlib
    return hashlib.sha256(password.encode()).hexdigest()

ADMIN_PASSWORD_HASH = hash_password(ADMIN_PASSWORD)
    class HolaaApp:
    """Main application class for HOLAA application."""
    
    def __init__(self):
        """Initialize application state and UI."""
        self.root = tk.Tk()
        self.root.title("HOLAA Application")
        self.root.geometry("800x600")
        self.root.configure(bg="white")
        
        # Application state
        self.commodities = []
        self.ADMIN_PASSWORD = "commodity123"
        self.ADMIN_PASSWORD_HASH = hash_password(self.ADMIN_PASSWORD)
        
    def run(self):
        """Start the application main loop."""
        self.show_get_started()
        self.root.mainloop()
        
    def clear_frame(self):
        """Clear all widgets from the root window."""
        for widget in self.root.winfo_children():
            widget.destroy()

# Reusing square_entry from ui_components module

class HolaaApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("HOLAA Application")
        self.root.geometry("800x600")
        self.root.configure(bg="white")
        self.commodities = []
        self.show_get_started()
        
    def clear_frame(self):
        """Clear all widgets from the root window."""
        for widget in self.root.winfo_children():
            widget.destroy()
            
    def show_home(self):
        """Display the home screen."""
        # Menu icon (three horizontal lines) at top right
        def open_menu(event=None):
        menu_win = tk.Toplevel(root)
        menu_win.title("Menu")
        menu_win.geometry("200x120")
        menu_win.configure(bg="#F1F5F4")
        tk.Label(menu_win, text="Menu", font=("Segoe UI", 14, "bold"), bg="#EFF4F2").pack(pady=8)
        def open_settings():
            messagebox.showinfo("Settings", "Settings page (to be implemented)")
        tk.Button(menu_win, text="Settings", command=open_settings, bg="#1976d2", fg="white", font=("Segoe UI", 11, "bold"), width=18).pack(pady=6)
        tk.Button(menu_win, text="Close", command=menu_win.destroy, bg="#cccccc", font=("Segoe UI", 10), width=18).pack(pady=2)

    menu_btn = tk.Canvas(root, width=40, height=40, highlightthickness=0, bg=root['bg'])
    menu_btn.place(x=350, y=10)
    for i in range(3):
        menu_btn.create_rectangle(10, 10 + i*8, 30, 16 + i*8, fill="#111", outline="")
    menu_btn.bind("<Button-1>", open_menu)
    def show_account():
        username = getattr(root, 'registered_username', None)
        if username:
            messagebox.showinfo("Account Info", f"Username: {username}")
        else:
            messagebox.showinfo("Account Info", "No account registered.")
    account_btn = tk.Canvas(root, width=40, height=40, highlightthickness=0, bg=root['bg'])
    account_btn.place(x=10, y=10)
    account_btn.create_oval(5, 5, 35, 35, fill="#F0F4F2", outline="")
    account_btn.create_text(20, 20, text="A", font=("Arial", 16, "bold"), fill="white")
    account_btn.bind("<Button-1>", lambda e: show_account())

    clear_frame()
    tk.Label(root, text="Search for Commodities", font=("Segoe UI", 32, "bold"), fg="black", bg="white").pack(pady=20)

    search_frame = tk.Frame(root)
    search_frame.pack(pady=10)
    tk.Label(search_frame, text="Search:").pack(side=tk.LEFT)
    search_entry = tk.Entry(search_frame, width=40, font=("Segoe UI", 12))
    search_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
    table_frame = tk.Frame(root)
    table_frame.pack(pady=20)
    def render_table(data):
        for widget in table_frame.winfo_children():
            widget.destroy()
        tk.Label(table_frame, text="Name of Commodities", font=("Arial", 12)).grid(row=0, column=0, padx=10)
        tk.Label(table_frame, text="Brand Names", font=("Arial", 12)).grid(row=0, column=1, padx=10)
        tk.Label(table_frame, text="Size/weight", font=("Arial", 12)).grid(row=0, column=2, padx=10)
        tk.Label(table_frame, text="Price", font=("Arial", 12)).grid(row=0, column=3, padx=10)
        for i, c in enumerate(data):
            tk.Label(table_frame, text=c["name"]).grid(row=i+1, column=0, padx=10)
            tk.Label(table_frame, text=c["brand"]).grid(row=i+1, column=1, padx=10)
            tk.Label(table_frame, text=c["size"]).grid(row=i+1, column=2, padx=10)
            tk.Label(table_frame, text=c["price"]).grid(row=i+1, column=3, padx=10)

    def search_action():
        query = search_entry.get().lower()
        results = [c for c in commodities if query in c["name"].lower() or query in c["brand"].lower()]
        render_table(results)

    # Add Go button to search_frame
    modern_button(search_frame, "Go", search_action, w=180, h=36, r=8)

    # Add home page buttons
    button_frame = tk.Frame(root, bg="#F8FCFB")
    button_frame.pack(pady=10)
    if hasattr(root, 'registered_role') and root.registered_role == "Admin":
        def admin_page_entry():
            if not hasattr(root, 'admin_registered') or not root.admin_registered:
                show_admin_signup()
            else:
                show_admin()
        modern_button(button_frame, "Admin Page", admin_page_entry, w=180, h=36, r=8)
    def confirm_logout():
        if messagebox.askyesno("Logout", "Are you sure you want to log out?"):
            show_get_started()
    modern_button(button_frame, "Logout", confirm_logout, w=180, h=36, r=8)

    # Add a Back button at the bottom of the page, centered
    back_frame = tk.Frame(root, bg="#F6F9F8")
    back_frame.pack(pady=10)
    modern_button(back_frame, "Back", show_get_started, w=180, h=36, r=8)
# Using modern_button from ui_components module

    modern_button(search_frame, "Go", search_action, w=180, h=36, r=8)

    table_frame = tk.Frame(root)
    table_frame.pack(pady=20)
    def render_table(data):
        for widget in table_frame.winfo_children():
            widget.destroy()
        tk.Label(table_frame, text="Name of Commodities", font=("Arial", 12)).grid(row=0, column=0, padx=10)
        tk.Label(table_frame, text="Brand Names", font=("Arial", 12)).grid(row=0, column=1, padx=10)
        tk.Label(table_frame, text="Size/weight", font=("Arial", 12)).grid(row=0, column=2, padx=10)
        tk.Label(table_frame, text="Price", font=("Arial", 12)).grid(row=0, column=3, padx=10)
        for i, c in enumerate(data):
            tk.Label(table_frame, text=c["name"]).grid(row=i+1, column=0, padx=10)
            tk.Label(table_frame, text=c["brand"]).grid(row=i+1, column=1, padx=10)
            tk.Label(table_frame, text=c["size"]).grid(row=i+1, column=2, padx=10)
            tk.Label(table_frame, text=c["price"]).grid(row=i+1, column=3, padx=10)
    # Back button removed as requested

    def admin_page_entry():
        if not hasattr(root, 'admin_registered') or not root.admin_registered:
            show_admin_signup()
        else:
            show_admin()
    button_frame = tk.Frame(root, bg="#F8FCFB")
    button_frame.pack(pady=10)
    # Maximize all home page buttons
    if hasattr(root, 'registered_role') and root.registered_role == "Admin":
        modern_button(button_frame, "Admin Page", admin_page_entry, w=180, h=36, r=8)
    def confirm_logout():
        if messagebox.askyesno("Logout", "Are you sure you want to log out?"):
            show_get_started()
    modern_button(button_frame, "Logout", confirm_logout, w=180, h=36, r=8)

    # Add a Back button at the bottom of the page, centered
    back_frame = tk.Frame(root, bg="#F6F9F8")
    back_frame.pack(pady=10)
    modern_button(back_frame, "Back", show_get_started, w=180, h=36, r=8)
def show_admin_signup():
    clear_frame()
    root.configure(bg="#F5F9F7")
    tk.Label(root, text="Admin Sign Up", font=("Times New Roman", 16, "bold")).pack(pady=20)
    tk.Label(root, text="Admin Name:").pack()
    name_entry = tk.Entry(root)
    name_entry.pack()
    tk.Label(root, text="Username:").pack()
    username_entry = tk.Entry(root)
    username_entry.pack()
    tk.Label(root, text="Password:").pack()
    password_entry = tk.Entry(root, show="*")
    password_entry.pack()
    tk.Label(root, text="Confirm Password:").pack()
    confirm_entry = tk.Entry(root, show="*")
    confirm_entry.pack()
    def register_admin():
        if not name_entry.get():
            messagebox.showerror("Error", "Please enter your name.")
        elif not username_entry.get():
            messagebox.showerror("Error", "Please enter a username.")
        elif not password_entry.get():
            messagebox.showerror("Error", "Please enter a password.")
        elif password_entry.get() != confirm_entry.get():
            messagebox.showerror("Error", "Passwords do not match.")
        else:
            root.admin_registered = True
            root.admin_name = name_entry.get()
            root.admin_username = username_entry.get()
            root.admin_password = password_entry.get()
            messagebox.showinfo("Success", "Admin registration successful!")
            show_admin()
    tk.Button(root, text="Sign Up", command=register_admin, bg="#F0F4F2").pack(pady=10)
    tk.Button(root, text="Back", command=show_home, bg="#ECF2F0").pack(pady=5)
    def confirm_logout():
        if messagebox.askyesno("Logout", "Are you sure you want to log out?"):
            show_get_started()
    tk.Button(root, text="Logout", command=confirm_logout, bg="#ECEEEE").pack(pady=10)

def show_admin():
    clear_frame()
    root.configure(bg="#F0F3F2")
    tk.Label(root, text="Admin Page", font=("Segoe UI", 32, "bold"), fg="black", bg="#F1F4F3").pack(pady=20)
    table_frame = tk.Frame(root)
    table_frame.pack(pady=10)
    tk.Label(table_frame, text="Name of Commodities", font=("Arial", 12)).grid(row=0, column=0, padx=10)
    tk.Label(table_frame, text="Brand Names", font=("Arial", 12)).grid(row=0, column=1, padx=10)
    tk.Label(table_frame, text="Size/weight", font=("Arial", 12)).grid(row=0, column=2, padx=10)
    tk.Label(table_frame, text="Price", font=("Arial", 12)).grid(row=0, column=3, padx=10)
    name_entry = tk.Entry(table_frame)
    name_entry.grid(row=1, column=0, padx=10)
    brand_entry = tk.Entry(table_frame)
    brand_entry.grid(row=1, column=1, padx=10)
    size_entry = tk.Entry(table_frame)
    size_entry.grid(row=1, column=2, padx=10)
    price_entry = tk.Entry(table_frame)
    price_entry.grid(row=1, column=3, padx=10)

    # Frame for displaying saved data like a table
    data_frame = tk.Frame(root)
    data_frame.pack(pady=10)

    def render_data_table():
        for widget in data_frame.winfo_children():
            widget.destroy()
        if not commodities:
            return
        # Table headers
        headers = ["Name", "Brand", "Size/weight", "Price", ""]
        for col, h in enumerate(headers):
            tk.Label(data_frame, text=h, font=("Arial", 11, "bold"), borderwidth=1, relief="solid", width=16 if col < 4 else 4, bg="#e6f2ff").grid(row=0, column=col, sticky="nsew")
        # Table rows
        for row, c in enumerate(commodities):
            tk.Label(data_frame, text=c["name"], font=("Arial", 11), borderwidth=1, relief="solid", width=16).grid(row=row+1, column=0, sticky="nsew")
            tk.Label(data_frame, text=c["brand"], font=("Arial", 11), borderwidth=1, relief="solid", width=16).grid(row=row+1, column=1, sticky="nsew")
            tk.Label(data_frame, text=c["size"], font=("Arial", 11), borderwidth=1, relief="solid", width=16).grid(row=row+1, column=2, sticky="nsew")
            tk.Label(data_frame, text=c["price"], font=("Arial", 11), borderwidth=1, relief="solid", width=16).grid(row=row+1, column=3, sticky="nsew")
            # Three-dot button
            dot_btn = tk.Canvas(data_frame, width=24, height=24, bg="#e6f2ff", highlightthickness=0)
            # Draw three dots
            for i in range(3):
                dot_btn.create_oval(8, 6+i*6, 16, 14+i*6, fill="#888", outline="")
            dot_btn.grid(row=row+1, column=4, sticky="nsew", padx=2)
            def make_menu(idx):
                def show_menu(event):
                    menu = tk.Menu(data_frame, tearoff=0)
                    def edit_row():
                        # Pop up a simple edit dialog for each field
                        edit_win = tk.Toplevel(root)
                        edit_win.title("Edit Commodity")
                        edit_win.geometry("300x250")
                        tk.Label(edit_win, text="Edit Commodity", font=("Arial", 13, "bold")).pack(pady=8)
                        fields = ["name", "brand", "size", "price"]
                        entries = {}
                        for f in fields:
                            tk.Label(edit_win, text=f.capitalize()+":").pack()
                            e = tk.Entry(edit_win)
                            e.insert(0, commodities[idx][f])
                            e.pack()
                            entries[f] = e
                        def save_edits():
                            for f in fields:
                                commodities[idx][f] = entries[f].get()
                            render_data_table()
                            edit_win.destroy()
                        tk.Button(edit_win, text="Save", command=save_edits, bg="#FDFFFE").pack(pady=8)
                        tk.Button(edit_win, text="Cancel", command=edit_win.destroy).pack()
                    def remove_row():
                        if messagebox.askyesno("Remove", "Remove this commodity?"):
                            commodities.pop(idx)
                            render_data_table()
                    menu.add_command(label="Edit", command=edit_row)
                    menu.add_command(label="Remove", command=remove_row)
                    menu.tk_popup(event.x_root, event.y_root)
                return show_menu
            dot_btn.bind("<Button-1>", make_menu(row))

    def save_commodity():
        commodities.append({
            "name": name_entry.get(),
            "brand": brand_entry.get(),
            "size": size_entry.get(),
            "price": price_entry.get()
        })
        name_entry.delete(0, tk.END)
        brand_entry.delete(0, tk.END)
        size_entry.delete(0, tk.END)
        price_entry.delete(0, tk.END)
        render_data_table()

    render_data_table()
    def modern_button(parent, text, command, pady=8):
        w, h = 140, 26
        btn_canvas = tk.Canvas(parent, width=w+3, height=h+8, bg="#F5F7F6", highlightthickness=0)
        # Rectangle button
        rect_id = btn_canvas.create_rectangle(2, 2, w, h+2, fill="#2196f3", outline="#1976d2", width=2)
        # Text
        text_id = btn_canvas.create_text(w//2+1, h//2+4, text=text, font=("Segoe UI", 10, "bold"), fill="white", anchor="center")
        def on_enter(e):
            btn_canvas.itemconfig(rect_id, fill="#1565c0")  # darker blue
        def on_leave(e):
            btn_canvas.itemconfig(rect_id, fill="#2196f3")  # default blue
        btn_canvas.bind("<Enter>", on_enter)
        btn_canvas.bind("<Leave>", on_leave)
        btn_canvas.bind("<Button-1>", lambda e: command())
        btn_canvas.pack(pady=pady)
        return btn_canvas

    modern_button(root, "Save Commodity", save_commodity, pady=10)
    modern_button(root, "Back to Home", show_home, pady=5)



def show_get_started():
    clear_frame()
    root.configure(bg="white")
    # Load logo from assets/ if present. Prefer JPG via Pillow, else PNG/GIF via PhotoImage
    assets_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
    logo_widget = None
    # Try jpg first (Pillow required)
    for name in ("logo.jpg", "mylogo.jpg"):
        path = os.path.join(assets_dir, name)
        if os.path.exists(path) and Image and ImageTk:
            try:
                img = Image.open(path)
                # Optional: downscale if too large
                img.thumbnail((240, 240), Image.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                logo_widget = tk.Label(root, image=photo, bg="white")
                logo_widget.image = photo
            except Exception:
                logo_widget = None
            break
    # Fallback to PNG/GIF via PhotoImage
    if not logo_widget:
        for name in ("logo.png", "logo.gif", "mylogo.png"):
            path = os.path.join(assets_dir, name)
            if os.path.exists(path):
                try:
                    photo = PhotoImage(file=path)
                    logo_widget = tk.Label(root, image=photo, bg="white")
                    logo_widget.image = photo
                except Exception:
                    logo_widget = None
                break
    if logo_widget:
        logo_widget.pack(pady=(12, 6))

    welcome_frame = tk.Frame(root, bg="white")
    welcome_frame.place(relx=0.5, rely=0.32, anchor="center")
    tk.Label(welcome_frame, text="HOLAA", font=("Times New Roman", 40, "bold"), bg="white", fg="#ff8800", anchor="center").grid(row=0, column=0, pady=(0, 0))
    tk.Label(welcome_frame, text="Welcome to HOLAA!", font=("Montserrat", 18, "bold"), bg="white", anchor="center", justify="center").grid(row=1, column=0)
    button_frame = tk.Frame(root, bg="white")
    button_frame.place(relx=0.5, rely=0.55, anchor="center")

    def create_rectangle_button(parent, text, command, row):
        w, h = 200, 48
        canvas = tk.Canvas(parent, width=w, height=h, bg="white", highlightthickness=0)
        def draw_button(outline_color, fill_color, text_color):
            canvas.delete("all")
            canvas.create_rectangle(2, 2, w-2, h-2, outline=outline_color, width=2, fill=fill_color)
            canvas.create_text(w//2, h//2, text=text, font=("Segoe UI", 14, "bold"), fill=text_color, anchor="center")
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

    create_rectangle_button(button_frame, "Login", show_login, 0)
    tk.Label(button_frame, text="Or", font=("Arial", 8), bg="white").grid(row=1, column=0, pady=5)
    create_rectangle_button(button_frame, "Register", show_register, 2)

def show_login():
    clear_frame()
    tk.Label(root, text="Log in Your Account", font=("Segoe UI", 28, "bold"), bg="white", fg="black").pack(pady=20, anchor="center")
    form_frame = tk.Frame(root, bg="white")
    form_frame.pack(pady=2)
    form_frame.place(relx=0.5, rely=0.5, anchor="center")
    def square_entry(parent, show=None, is_password=False, entry_width=250):
        # use parent's background so the input blends with surrounding UI
        bg = parent.cget('bg') if isinstance(parent, tk.Widget) else 'white'
    frame = tk.Frame(parent, bg=bg, width=340, height=36)
    frame.pack_propagate(False)

    # decorative background / outline canvas (the input bar)
    canvas_w, canvas_h = 340, 36
    outer = tk.Canvas(frame, width=canvas_w, height=canvas_h, bg=bg, highlightthickness=0)
    # thin outline: width = 1
    pad = 2
    outer.create_rectangle(pad, pad, canvas_w - pad - 2, canvas_h - pad - 2,
                           outline="#060606", width=1, fill=bg)
    outer.pack(fill="both", expand=False)

    # entry widget placed inside the bar (leave room for the eye icon when needed)
    entry_x = 12
    entry_y = 6
    entry_height = 24
    entry = tk.Entry(frame, bd=0, relief="flat", font=("Segoe UI", 12),
                     show=show if (show is not None and not is_password) else "",
                     bg=bg, fg="black", highlightthickness=0)
    entry.place(x=entry_x, y=entry_y, width=entry_width, height=entry_height)

    # optional redraw hooks for hover/focus (currently no-op; kept for compatibility)
    def redraw(_=None):
        pass

    entry.bind("<Enter>", redraw)
    entry.bind("<Leave>", redraw)
    entry.bind("<FocusIn>", redraw)
    entry.bind("<FocusOut>", redraw)

    # password eye icon: compute size from available height so it fits exactly
    if is_password:
        rect_top, rect_bottom = pad, canvas_h - pad - 2
        rect_height = rect_bottom - rect_top  # inner height of the drawn rect
        # eye size scales with rect height; clamp to a reasonable range
        eye_size = max(14, min(28, int(rect_height * 0.78)))
        eye_canvas = tk.Canvas(frame, width=eye_size, height=eye_size, bg=bg, highlightthickness=0)

        def draw_eye(opened=True):
            eye_canvas.delete("all")
            w = eye_size
            h = eye_size
            # scaled outer eye bounds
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
                # tiny highlight
                eye_canvas.create_oval(cx + r*0.35, cy - r*0.25, cx + r*0.55, cy - r*0.05, fill="white", outline="")
            else:
                eye_canvas.create_line(w * 0.15, h * 0.75, w * 0.85, h * 0.25, fill="#030303", width=max(1, int(w * 0.08)))

        # start masked
        shown = [False]
        entry.config(show="*")

        def toggle_pw(_=None):
            shown[0] = not shown[0]
            entry.config(show="" if shown[0] else "*")
            draw_eye(shown[0])

        draw_eye(shown[0])
        eye_canvas.bind("<Button-1>", toggle_pw)

        # place the eye inside the right end of the input field and vertically center it
        padding_inside = 6
        eye_x = entry_x + entry_width - eye_size - padding_inside
        eye_y = (canvas_h - eye_size) // 2
        eye_canvas.place(x=eye_x, y=eye_y)

    return frame, entry

    label_font = ("Segoe UI", 11)
    for label, frame_entry in [
        ("Name:", lambda: square_entry(form_frame)),
        ("Username:", lambda: square_entry(form_frame)),
        ("Password:", lambda: square_entry(form_frame, show="*", is_password=True)),
    ]:
        tk.Label(form_frame, text=label, font=label_font, anchor="center", width=16, justify="center", bg="white", fg="black").pack(anchor="center")
        f, e = frame_entry()
        f.pack(pady=2, anchor="center")
        if label == "Name:":
            name_frame, name_entry = f, e
        elif label == "Username:":
            user_frame, username_entry = f, e
        elif label == "Password:":
            pass_frame, password_entry = f, e
    tk.Label(form_frame, text="Role (Admin/Client)", font=label_font, anchor="center", width=16, justify="center", bg="white").pack(anchor="center")
    role_var = tk.StringVar(value="Client")
    role_menu = tk.OptionMenu(form_frame, role_var, "Admin", "Client")
    role_menu.config(font=("Segoe UI", 9))
    role_menu.pack(pady=2, anchor="center")
    def login_action():
        if not name_entry.get():
            messagebox.showerror("Error", "Please enter your name.")
        elif not username_entry.get():
            messagebox.showerror("Error", "Please enter your username.")
        elif not password_entry.get():
            messagebox.showerror("Error", "Please enter your password.")
        elif role_var.get() == "Admin":
            # Route to admin account confirmation page for admin login
            show_admin_account_confirmation()
        else:
            messagebox.showinfo("Login", f"Login successful!\nName: {name_entry.get()}")
            show_home()
    def modern_button(parent, text, command):
        w, h, r = 100, 22, 7
        btn_canvas = tk.Canvas(parent, width=w+3, height=h+6, bg="#F1F4F3", highlightthickness=0)
        # Soft shadow
        btn_canvas.create_rectangle(3, h+2, w+1, h+6, fill="#b0c4d6", outline="", width=0)
        # Gradient (blue accent)
        grad1 = "#2196f3"  # blue accent
        grad2 = "#6ec6ff"  # lighter blue
        for i in range(w):
            ratio = i / w
            r1 = int(int(grad1[1:3],16)*(1-ratio) + int(grad2[1:3],16)*ratio)
            g1 = int(int(grad1[3:5],16)*(1-ratio) + int(grad2[3:5],16)*ratio)
            b1 = int(int(grad1[5:7],16)*(1-ratio) + int(grad2[5:7],16)*ratio)
            color = f'#{r1:02x}{g1:02x}{b1:02x}'
            btn_canvas.create_line(1+i, 2+r, 1+i, h+2-r, fill=color, width=1)
        # Rounded corners outline
        btn_canvas.create_arc(1, 2, 1+2*r, 2+2*r, start=90, extent=90, outline="#1976d2", width=1, style=tk.ARC)
        btn_canvas.create_arc(w+1-2*r, 2, w+1, 2+2*r, start=0, extent=90, outline="#1976d2", width=1, style=tk.ARC)
        btn_canvas.create_arc(1, h+2-2*r, 1+2*r, h+2, start=180, extent=90, outline="#1976d2", width=1, style=tk.ARC)
        btn_canvas.create_arc(w+1-2*r, h+2-2*r, w+1, h+2, start=270, extent=90, outline="#1976d2", width=1, style=tk.ARC)
        btn_canvas.create_line(1+r, 2, w+1-r, 2, fill="#1976d2", width=1)
        btn_canvas.create_line(1+r, h+2, w+1-r, h+2, fill="#1976d2", width=1)
        btn_canvas.create_line(1, 2+r, 1, h+2-r, fill="#1976d2", width=1)
        btn_canvas.create_line(w+1, 2+r, w+1, h+2-r, fill="#1976d2", width=1)
        # Text
        btn_canvas.create_text(w//2+1, h//2+2, text=text, font=("Segoe UI", 8, "bold"), fill="white", anchor="center")
        btn_canvas.bind("<Button-1>", lambda e: command())
        btn_canvas.pack(pady=1)
        return btn_canvas

    btn_frame = tk.Frame(form_frame, bg="#F1F7F5")
    btn_frame.pack(pady=8, anchor="w")
    def big_modern_button(parent, text, command):
        w, h = 320, 36
        btn_canvas = tk.Canvas(parent, width=w+3, height=h+8, bg="white", highlightthickness=0)
        # Rectangle shadow
        btn_canvas.create_rectangle(3, h+2, w+1, h+8, fill="#e3f2fd", outline="", width=0)  # light blue shadow
        # Rectangle button (default)
        rect_id = btn_canvas.create_rectangle(2, 2, w, h+2, fill="#2196f3", outline="#1976d2", width=2)
        # Text
        text_id = btn_canvas.create_text(w//2+1, h//2+4, text=text, font=("Segoe UI", 13, "bold"), fill="white", anchor="center")
        def on_enter(e):
            btn_canvas.itemconfig(rect_id, fill="#1565c0")  # darker blue
        def on_leave(e):
            btn_canvas.itemconfig(rect_id, fill="#2196f3")  # default blue
        btn_canvas.bind("<Enter>", on_enter)
        btn_canvas.bind("<Leave>", on_leave)
        btn_canvas.bind("<Button-1>", lambda e: command())
        btn_canvas.pack(pady=4, anchor="w")
        return btn_canvas

    big_modern_button(btn_frame, "Login", login_action)
    big_modern_button(btn_frame, "Back", show_get_started)

def square_entry(parent, show=None, is_password=False, entry_width=250):
    """Create a modern-looking entry widget with optional password toggle.
    
    Args:
        parent: Parent widget
        show: Character to show instead of actual input (for password fields)
        is_password: Whether this is a password field (enables eye toggle)
        entry_width: Width of the entry field in pixels
    """
    # Parent widget background for consistent UI
    bg = parent.cget('bg') if isinstance(parent, tk.Widget) else 'white'
    
    # Main frame to hold everything
    frame = tk.Frame(parent, bg=bg, width=340, height=36)
    frame.pack_propagate(False)
    
    # Constants for layout
    canvas_w, canvas_h = 340, 36
    pad = 2
    entry_x = 12
    entry_y = 6
    entry_height = 24
    eye_size = 24
    padding_inside = 6

    # Create canvas for border/background
    outer = tk.Canvas(frame, width=canvas_w, height=canvas_h, bg=bg, highlightthickness=0)
    outer.create_rectangle(pad, pad, canvas_w - pad - 2, canvas_h - pad - 2,
                       outline="#060606", width=1, fill=bg)
    outer.pack(fill="both", expand=False)

    # Create the entry widget
    entry = tk.Entry(frame, bd=0, relief="flat", font=("Segoe UI", 12),
                 show="" if show is None else show,
                 bg=bg, fg="black", highlightthickness=0)
    entry.place(x=entry_x, y=entry_y, width=entry_width, height=entry_height)

    # Bind events for hover/focus effects
    def redraw(_=None):
        pass  # Placeholder for future styling
    entry.bind("<Enter>", redraw)
    entry.bind("<Leave>", redraw)
    entry.bind("<FocusIn>", redraw)
    entry.bind("<FocusOut>", redraw)

    # Add password visibility toggle if this is a password field
    if is_password:
        rect_top, rect_bottom = pad, canvas_h - pad - 2
        shown = [False]  # Use list to allow modification in nested function

        # Create eye icon canvas
        eye_canvas = tk.Canvas(frame, width=eye_size, height=eye_size, bg=bg, highlightthickness=0)

        def draw_eye(opened=True):
            eye_canvas.delete("all")
            w = eye_size
            h = eye_size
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

        draw_eye(False)  # Initial state: password hidden
        eye_canvas.bind("<Button-1>", toggle_pw)
        entry.config(show="*")  # Initial state: password hidden

        # Position the eye icon
        eye_x = entry_x + entry_width - eye_size - padding_inside
        eye_y = (canvas_h - eye_size) // 2
        eye_canvas.place(x=eye_x, y=eye_y)

    return frame, entry

def show_register():
    # Back button will be placed under Confirm button
    clear_frame()
    root.configure(bg="white")
    tk.Label(root, text="Register Your Account", font=("Segoe UI", 28, "bold"), bg="white", fg="black").pack(pady=10, anchor="center")
    form_frame = tk.Frame(root, bg="#F3F5F4")
    form_frame.pack(pady=(40,2))
    form_frame.place(relx=0.5, rely=0.5, anchor="center")
        # use parent's background so the input blends with surrounding UI
        bg = parent.cget('bg') if isinstance(parent, tk.Widget) else 'white'
        frame = tk.Frame(parent, bg=bg, width=340, height=36)
        frame.pack_propagate(False)

        # decorative background / outline canvas (the input bar)
        canvas_w, canvas_h = 340, 36
        pad = 2
        entry_x = 12
        entry_y = 6
        entry_height = 24
        eye_size = 24
        padding_inside = 6

        # Create canvas for border/background
        outer = tk.Canvas(frame, width=canvas_w, height=canvas_h, bg=bg, highlightthickness=0)
        outer.create_rectangle(pad, pad, canvas_w - pad - 2, canvas_h - pad - 2,
                           outline="#060606", width=1, fill=bg)
        outer.pack(fill="both", expand=False)

        # Create the entry widget
        entry = tk.Entry(frame, bd=0, relief="flat", font=("Segoe UI", 12),
                     show="" if show is None else show,
                     bg=bg, fg="black", highlightthickness=0)
        entry.place(x=entry_x, y=entry_y, width=entry_width, height=entry_height)

        # Bind events for hover/focus effects
        def redraw(_=None):
            pass  # Placeholder for future styling
        entry.bind("<Enter>", redraw)
        entry.bind("<Leave>", redraw)
        entry.bind("<FocusIn>", redraw)
        entry.bind("<FocusOut>", redraw)

        # Add password visibility toggle if this is a password field
        if is_password:
            rect_top, rect_bottom = pad, canvas_h - pad - 2
            shown = [False]  # Use list to allow modification in nested function

            # Create eye icon canvas
            eye_canvas = tk.Canvas(frame, width=eye_size, height=eye_size, bg=bg, highlightthickness=0)

            def draw_eye(opened=True):
                eye_canvas.delete("all")
                w = eye_size
                h = eye_size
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

            draw_eye(False)  # Initial state: password hidden
            eye_canvas.bind("<Button-1>", toggle_pw)
            entry.config(show="*")  # Initial state: password hidden

            # Position the eye icon
            eye_x = entry_x + entry_width - eye_size - padding_inside
            eye_y = (canvas_h - eye_size) // 2
            eye_canvas.place(x=eye_x, y=eye_y)

        return frame, entry
    outer = tk.Canvas(frame, width=canvas_w, height=canvas_h, bg=bg, highlightthickness=0)
    # thin outline: width = 1
    pad = 2
    outer.create_rectangle(pad, pad, canvas_w - pad - 2, canvas_h - pad - 2,
                           outline="#060606", width=1, fill=bg)
    outer.pack(fill="both", expand=False)

    # entry widget placed inside the bar (leave room for the eye icon when needed)
    entry_x = 12
    entry_y = 6
    entry_height = 24
    entry = tk.Entry(frame, bd=0, relief="flat", font=("Segoe UI", 12),
                     show=show if (show is not None and not is_password) else "",
                     bg=bg, fg="black", highlightthickness=0)
    entry.place(x=entry_x, y=entry_y, width=entry_width, height=entry_height)

    # optional redraw hooks for hover/focus (currently no-op; kept for compatibility)
    def redraw(_=None):
        pass

    entry.bind("<Enter>", redraw)
    entry.bind("<Leave>", redraw)
    entry.bind("<FocusIn>", redraw)
    entry.bind("<FocusOut>", redraw)

    # password eye icon: compute size from available height so it fits exactly
    if is_password:
        rect_top, rect_bottom = pad, canvas_h - pad - 2
        rect_height = rect_bottom - rect_top  # inner height of the drawn rect
        # eye size scales with rect height; clamp to a reasonable range
        eye_size = max(14, min(28, int(rect_height * 0.78)))
        eye_canvas = tk.Canvas(frame, width=eye_size, height=eye_size, bg=bg, highlightthickness=0)

        def draw_eye(opened=True):
            eye_canvas.delete("all")
            w = eye_size
            h = eye_size
            # scaled outer eye bounds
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
                # tiny highlight
                eye_canvas.create_oval(cx + r*0.35, cy - r*0.25, cx + r*0.55, cy - r*0.05, fill="white", outline="")
            else:
                eye_canvas.create_line(w * 0.15, h * 0.75, w * 0.85, h * 0.25, fill="#030303", width=max(1, int(w * 0.08)))

        # start masked
        shown = [False]
        entry.config(show="*")

        def toggle_pw(_=None):
            shown[0] = not shown[0]
            entry.config(show="" if shown[0] else "*")
            draw_eye(shown[0])

        draw_eye(shown[0])
        eye_canvas.bind("<Button-1>", toggle_pw)

        # place the eye inside the right end of the input field and vertically center it
        padding_inside = 6
        eye_x = entry_x + entry_width - eye_size - padding_inside
        eye_y = (canvas_h - eye_size) // 2
        eye_canvas.place(x=eye_x, y=eye_y)

    return frame, entry

    label_font = ("Segoe UI", 10)
    for label, frame_entry in [
            ("Name:", lambda: square_entry(form_frame)),
            ("Username:", lambda: square_entry(form_frame)),
            ("Phone Number:", lambda: square_entry(form_frame)),
            ("Email:", lambda: square_entry(form_frame)),
            ("Age:", lambda: square_entry(form_frame)),
            ("Address:", lambda: square_entry(form_frame)),
        ]:
        tk.Label(form_frame, text=label, font=label_font, anchor="center", width=16, justify="center", bg="white", fg="black").pack(anchor="center")
        f, e = frame_entry()
        f.pack(pady=2, anchor="center")
        if label == "Name:":
            name_frame, name_entry = f, e
        elif label == "Username:":
            user_frame, username_entry = f, e
        elif label == "Phone Number:":
            phone_frame, phone_entry = f, e
        elif label == "Email:":
            email_frame, email_entry = f, e
        elif label == "Age:":
            age_frame, age_entry = f, e
        elif label == "Address":
            address_frame, address_entry = f, e
    # Horizontal Gender and Role selection
    select_frame = tk.Frame(form_frame, bg="#F4F6F5")
    select_frame.pack(pady=2)
    # Gender
    tk.Label(select_frame, text="Gender:", font=label_font, bg="#F8FBFA").pack(side=tk.LEFT, padx=(0,6))
    gender_var = tk.StringVar(value="Select")
    gender_menu = tk.OptionMenu(select_frame, gender_var, "Male", "Female", "Other")
    gender_menu.config(font=("Segoe UI", 9))
    gender_menu.pack(side=tk.LEFT, padx=(0,16))
    # Role
    tk.Label(select_frame, text="Role (Admin/Client)", font=label_font, bg="#F5F9F7").pack(side=tk.LEFT, padx=(0,6))
    role_var = tk.StringVar(value="Client")
    role_menu = tk.OptionMenu(select_frame, role_var, "Admin", "Client")
    role_menu.config(font=("Segoe UI", 9))
    role_menu.pack(side=tk.LEFT)
    tk.Label(form_frame, text="Password:", font=label_font, anchor="center", width=16, justify="center", bg="#7FB8A4").pack(anchor="center")
    pass_frame, password_entry = square_entry(form_frame, show="*", is_password=True)
    pass_frame.pack(pady=2, anchor="center")
    tk.Label(form_frame, text="Confirm Password:", font=label_font, anchor="center", width=16, justify="center", bg="#7FB8A4").pack(anchor="center")
    conf_frame, confirm_entry = square_entry(form_frame, show="*", is_password=True)
    conf_frame.pack(pady=2, anchor="center")
    def register_action():
        # Enhanced validation for all fields
        if not all([
            name_entry.get(), username_entry.get(), phone_entry.get(), email_entry.get(),
            age_entry.get(), gender_var.get(), address_entry.get(), password_entry.get(), confirm_entry.get()
        ]):
            messagebox.showerror("Error", "Please fill in all fields.")
            return
            
        # Validate email
        if not validate_email(email_entry.get()):
            messagebox.showerror("Error", "Please enter a valid email address.")
            return
            
        # Validate phone
        if not validate_phone(phone_entry.get()):
            messagebox.showerror("Error", "Please enter a valid phone number.")
            return
            
        # Validate age
        if not validate_age(age_entry.get()):
            messagebox.showerror("Error", "Please enter a valid age (1-150).")
            return
            
        # Validate password strength
        password = password_entry.get()
        if len(password) < 8:
            messagebox.showerror("Error", "Password must be at least 8 characters long.")
            return
        if not any(c.isupper() for c in password):
            messagebox.showerror("Error", "Password must contain at least one uppercase letter.")
            return
        if not any(c.islower() for c in password):
            messagebox.showerror("Error", "Password must contain at least one lowercase letter.")
            return
        if not any(c.isdigit() for c in password):
            messagebox.showerror("Error", "Password must contain at least one number.")
            return
            
        # Store user data
        root.registered_name = name_entry.get()
        root.registered_username = username_entry.get()
        root.registered_phone = phone_entry.get()
        root.registered_email = email_entry.get()
        root.registered_age = age_entry.get()
        root.registered_gender = gender_var.get()
        root.registered_address = address_entry.get()
        root.registered_role = role_var.get()
        root.registered_password = hash_password(password)

        # Show success message with user details
        success_message = f"Registration successful!\n\nDetails:\n"
        success_message += f"Name: {root.registered_name}\n"
        success_message += f"Username: {root.registered_username}\n"
        success_message += f"Email: {root.registered_email}\n"
        success_message += f"Phone: {root.registered_phone}\n"
        success_message += f"Age: {root.registered_age}\n"
        success_message += f"Gender: {root.registered_gender}\n"
        success_message += f"Role: {root.registered_role}\n"
        success_message += f"Address: {root.registered_address}"

        messagebox.showinfo("Registration Successful", success_message)

        # Route based on role
        if role_var.get() == "Admin":
            root.admin_registered = True
            root.admin_name = name_entry.get()
            root.admin_username = username_entry.get()
            root.admin_password = hash_password(password)
            show_admin_account_confirmation()
        else:
            show_home()
        if password_entry.get() != confirm_entry.get():
            messagebox.showerror("Error", "Passwords do not match.")
            return
        root.registered_name = name_entry.get()
        root.registered_username = username_entry.get()
        root.registered_phone = phone_entry.get()
        root.registered_email = email_entry.get()
        root.registered_age = age_entry.get()
        root.registered_gender = gender_var.get()
        root.registered_address = address_entry.get()
        root.registered_role = role_var.get()
        messagebox.showinfo("Register", f"Registration successful!\nName: {name_entry.get()}\nPhone: {phone_entry.get()}\nEmail: {email_entry.get()}\nAge: {age_entry.get()}\nGender: {gender_var.get()}\nRole: {role_var.get()}\nAddress: {address_entry.get()}")
        if role_var.get() == "Admin":
            root.admin_registered = True
            root.admin_name = name_entry.get()
            root.admin_username = username_entry.get()
            root.admin_password = password_entry.get()
            show_admin_account_confirmation()
        else:
            show_home()
    def modern_button(parent, text, command, row, col=0):
        w, h, r = 100, 22, 7
        btn_canvas = tk.Canvas(parent, width=w+3, height=h+6, bg="#F3F5F4", highlightthickness=0)
        # Soft shadow
        btn_canvas.create_rectangle(3, h+2, w+1, h+6, fill="#b0c4d6", outline="", width=0)
        # Gradient (blue accent)
        grad1 = "#2196f3"  # blue accent
        grad2 = "#6ec6ff"  # lighter blue
        for i in range(w):
            ratio = i / w
            r1 = int(int(grad1[1:3],16)*(1-ratio) + int(grad2[1:3],16)*ratio)
            g1 = int(int(grad1[3:5],16)*(1-ratio) + int(grad2[3:5],16)*ratio)
            b1 = int(int(grad1[5:7],16)*(1-ratio) + int(grad2[5:7],16)*ratio)
            color = f'#{r1:02x}{g1:02x}{b1:02x}'
            btn_canvas.create_line(1+i, 2+r, 1+i, h+2-r, fill=color, width=1)
        # Rounded corners outline
        btn_canvas.create_arc(1, 2, 1+2*r, 2+2*r, start=90, extent=90, outline="#1976d2", width=1, style=tk.ARC)
        btn_canvas.create_arc(w+1-2*r, 2, w+1, 2+2*r, start=0, extent=90, outline="#1976d2", width=1, style=tk.ARC)
        btn_canvas.create_arc(1, h+2-2*r, 1+2*r, h+2, start=180, extent=90, outline="#1976d2", width=1, style=tk.ARC)
        btn_canvas.create_arc(w+1-2*r, h+2-2*r, w+1, h+2, start=270, extent=90, outline="#1976d2", width=1, style=tk.ARC)
        btn_canvas.create_line(1+r, 2, w+1-r, 2, fill="#1976d2", width=1)
        btn_canvas.create_line(1+r, h+2, w+1-r, h+2, fill="#1976d2", width=1)
        btn_canvas.create_line(1, 2+r, 1, h+2-r, fill="#1976d2", width=1)
        btn_canvas.create_line(w+1, 2+r, w+1, h+2-r, fill="#1976d2", width=1)
        # Text
        btn_canvas.create_text(w//2+1, h//2+2, text=text, font=("Segoe UI", 8, "bold"), fill="white", anchor="center")
        btn_canvas.bind("<Button-1>", lambda e: command())
        btn_canvas.pack(pady=1)
        return btn_canvas

    btn_frame = tk.Frame(form_frame, bg="#F4F9F7")
    btn_frame.pack(pady=8, anchor="center")
    def big_modern_button(parent, text, command):
        w, h = 320, 36
        btn_canvas = tk.Canvas(parent, width=w+3, height=h+8, bg="white", highlightthickness=0)
        # Rectangle shadow
        btn_canvas.create_rectangle(3, h+2, w+1, h+8, fill="#e3f2fd", outline="", width=0)  # light blue shadow
        # Rectangle button (default)
        rect_id = btn_canvas.create_rectangle(2, 2, w, h+2, fill="#2196f3", outline="#1976d2", width=2)
        # Text
        text_id = btn_canvas.create_text(w//2+1, h//2+4, text=text, font=("Segoe UI", 13, "bold"), fill="white", anchor="center")
        def on_enter(e):
            btn_canvas.itemconfig(rect_id, fill="#1565c0")  # darker blue
        def on_leave(e):
            btn_canvas.itemconfig(rect_id, fill="#2196f3")  # default blue
        btn_canvas.bind("<Enter>", on_enter)
        btn_canvas.bind("<Leave>", on_leave)
        btn_canvas.bind("<Button-1>", lambda e: command())
        btn_canvas.pack(pady=4, anchor="center")
        return btn_canvas

    # Confirm button (big, visible, working)
    big_modern_button(btn_frame, "Confirm", register_action)
    big_modern_button(btn_frame, "Back", show_get_started)

# Using validation functions from validation module

def main():
    """Initialize and run the HOLAA application."""
class HolaaApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("HOLAA Application")
        self.root.geometry("800x600")
        self.root.configure(bg="white")
        self.commodities = []
        self.show_get_started()
        
    def run(self):
        """Start the application main loop."""
        self.root.mainloop()

if __name__ == "__main__":
    app = HolaaApp()
    app.run()if __name__ == '__main__':
    main()
