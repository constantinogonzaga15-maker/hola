import tkinter as tk
from .ui_config import FONT_CONFIG, COLOR_CONFIG, BUTTON_CONFIG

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



    return frame, entry

def modern_button(parent, text, command, w=180, h=36, r=8, pady=5):
    """Create a modern-looking button with hover effects and shadow.
    
    Args:
        parent: Parent widget
        text: Button text 
        command: Callback function
        w: Width in pixels (default 180)
        h: Height in pixels (default 36)
        r: Corner radius in pixels (default 8)
        pady: Vertical padding when packed (default 5)
    
    Returns:
        Canvas widget containing the styled button
    """
    # Create canvas with room for shadow
    btn_canvas = tk.Canvas(parent, width=w+3, height=h+8, bg=parent.cget('bg'), 
                          highlightthickness=0)
    
    # Add shadow effect
    shadow_color = "#b0c4d6"
    btn_canvas.create_rectangle(3, h+2, w+1, h+6, fill=shadow_color, outline="")

    # Create main button rectangle with outline
    rect_id = btn_canvas.create_rectangle(2, 2, w, h+2, fill="#2196f3", 
                                        outline="#1976d2", width=2)

    # Add text centered in button
    text_id = btn_canvas.create_text(w//2+1, h//2+2, text=text,
                                   font=("Segoe UI", 12, "bold"), 
                                   fill="white", anchor="center")

    # Hover effects                               
    def on_enter(e):
        btn_canvas.itemconfig(rect_id, fill="#1565c0")  # darker blue
        
    def on_leave(e):
        btn_canvas.itemconfig(rect_id, fill="#2196f3")  # default blue
    
    # Bind hover and click events    
    btn_canvas.bind("<Enter>", on_enter)
    btn_canvas.bind("<Leave>", on_leave)
    btn_canvas.bind("<Button-1>", lambda e: command())
    
    # Pack with specified padding
    btn_canvas.pack(pady=pady)
    
    return btn_canvas