import tkinter as tk
from tkinter import messagebox
from sarima.app_globals import root, clear_frame

def show_get_started():
    clear_frame()
    root.configure(bg="white")
    # Try to load an image for the logo from the package assets directory.
    # Prefer Pillow (PIL) when available for JPG/PNG support; fall back to
    # tkinter.PhotoImage for PNG/GIF if Pillow is not installed.
    try:
        from PIL import Image, ImageTk
    except Exception:
        Image = None
        ImageTk = None
    import os

    pkg_dir = os.path.dirname(os.path.abspath(__file__))            # sarima package dir
    assets_dir = os.path.join(pkg_dir, 'assets')
    candidates = ['logo.png', 'logo.jpg', 'logo.gif', 'mylogo.png', 'mylogo.jpg']
    logo_widget = None
    for name in candidates:
        img_path = os.path.join(assets_dir, name)
        if not os.path.exists(img_path):
            continue
        try:
            if Image and ImageTk:
                img = Image.open(img_path)
                # maximize logo width for the get-started page while keeping aspect ratio
                max_w = 300
                w, h = img.size
                if w > max_w:
                    new_h = int(h * (max_w / w))
                    img = img.resize((max_w, new_h), Image.LANCZOS)
                photo = ImageTk.PhotoImage(img)
            else:
                # tkinter.PhotoImage supports PNG/GIF; JPG may not work without Pillow
                photo = tk.PhotoImage(file=img_path)

            # keep a reference so it's not garbage-collected
            root.logo_img = photo
            # remember chosen logo path for later small-badge rendering
            chosen_logo_path = img_path
            # place larger logo at top center inside a canvas so we can overlay text
            header_frame = tk.Frame(root, bg=root.cget('bg'))
            # create a canvas sized to the image so we can draw text over it
            canvas = tk.Canvas(header_frame, width=photo.width(), height=photo.height(), bg=root.cget('bg'), highlightthickness=0)
            canvas.create_image(0, 0, anchor='nw', image=photo)
            # overlay welcome text near the top of the logo (slightly inset)
            overlay_text = "Welcome to HOLAA!"
            # position text at horizontal center, y = ~12% from top of image (adjustable)
            try:
                text_y = int(photo.height() * 0.12)
            except Exception:
                text_y = 24
            # overlay text in a blue accent color for visibility and brand
            canvas.create_text(photo.width()//2, text_y, text=overlay_text, font=("Montserrat", 18, "bold"), fill="#1976d2")
            canvas.pack()
            header_frame.pack(pady=(12, 6), anchor='n')
            logo_widget = header_frame
            break
        except Exception:
            # try next candidate
            logo_widget = None

    if not logo_widget:
        # fallback: text label when no usable image is found
        # keep it small now that the logo normally occupies header space
        tk.Label(root, text="My App", font=("Segoe UI", 16, "bold"), bg=root.cget('bg')).pack(pady=(18,8))
    # Small supplemental welcome text below the header (kept for accessibility)
    welcome_frame = tk.Frame(root, bg="white")
    welcome_frame.place(relx=0.5, rely=0.82, anchor="center")
    tk.Label(welcome_frame, text="", font=("Montserrat", 14, "bold"), bg="white", anchor="center", justify="center").grid(row=0, column=0)
    button_frame = tk.Frame(root, bg="white")
    button_frame.place(relx=0.5, rely=0.55, anchor="center")

    # Place a circular badge with the logo above the Login button (small)
    try:
        badge_size = 120
        badge_y = 0.47
        badge_frame = tk.Frame(root, bg="white")
        badge_frame.place(relx=0.5, rely=badge_y, anchor="center")
        badge_canvas = tk.Canvas(badge_frame, width=badge_size, height=badge_size, bg="white", highlightthickness=0)
        # soft border oval
        badge_canvas.create_oval(4, 4, badge_size-4, badge_size-4, fill="white", outline="#e6e9ee", width=2)
        # try to render a smaller version of the chosen logo inside the oval
        try:
            if 'chosen_logo_path' in locals():
                if Image and ImageTk:
                    badge_img = Image.open(chosen_logo_path)
                    # fit the logo into the oval with padding
                    max_badge = int(badge_size * 0.65)
                    w, h = badge_img.size
                    if w > max_badge or h > max_badge:
                        badge_img.thumbnail((max_badge, max_badge), Image.LANCZOS)
                    badge_photo = ImageTk.PhotoImage(badge_img)
                    root.logo_img_small = badge_photo
                    badge_canvas.create_image(badge_size//2, badge_size//2, image=badge_photo)
                else:
                    # fallback: use the main photo if present (may be large but canvas will clip)
                    if getattr(root, 'logo_img', None):
                        badge_canvas.create_image(badge_size//2, badge_size//2, image=root.logo_img)
        except Exception:
            # if anything fails, ignore and keep the oval empty
            pass
        badge_canvas.pack()
    except Exception:
        pass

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

    # These imports are local to avoid circular imports at module load time
    from sarima.SARIMA_pages import show_login, show_register

    create_rectangle_button(button_frame, "Login", show_login, 0)
    tk.Label(button_frame, text="Or", font=("Arial", 8), bg="white").grid(row=1, column=0, pady=5)
    create_rectangle_button(button_frame, "Register", show_register, 2)
