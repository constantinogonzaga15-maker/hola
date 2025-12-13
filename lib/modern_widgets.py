import tkinter as tk

def create_modern_entry(parent, show=None, is_password=False, entry_width=30):
    """Create a modern entry field with optional password toggle.

    Returns (container_frame, entry_widget).
    """
    bg = parent.cget('bg') if hasattr(parent, 'cget') else 'white'
    container = tk.Frame(parent, bg=bg)

    entry = tk.Entry(
        container,
        font=("Segoe UI", 11),
        bd=1,
        relief="solid",
        width=entry_width,
        bg="white",
        fg="#333333"
    )

    if is_password:
        entry.config(show="*")

        # Password toggle button
        toggle_frame = tk.Frame(container, bg=bg)
        toggle_frame.pack(side=tk.RIGHT, padx=(0, 5))

        def toggle_password():
            if entry.cget('show') == '*':
                entry.config(show='')
                toggle_btn.config(text='👁️')
            else:
                entry.config(show='*')
                toggle_btn.config(text='👁')

        toggle_btn = tk.Button(
            toggle_frame,
            text='👁',
            bd=0,
            font=("Segoe UI", 11),
            bg=bg,
            activebackground="#f0f0f0",
            command=toggle_password
        )
        toggle_btn.pack(fill=tk.BOTH)

    entry.pack(side=tk.LEFT, padx=5, pady=5, fill=tk.X, expand=True)

    def on_focus_in(event):
        entry.config(highlightthickness=2, highlightcolor="#2196f3")

    def on_focus_out(event):
        entry.config(highlightthickness=0)

    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)

    return container, entry


def modern_entry(parent, show_password=False, placeholder=None, width=30):
    """Compatibility helper used in tests and other UI modules."""
    container, entry = create_modern_entry(parent, is_password=show_password, entry_width=width)
    if placeholder:
        entry.insert(0, placeholder)
    return container, entry


def create_entry_field(parent, label_text, is_password=False, width=30):
    """Create a labeled entry field with modern styling."""
    frame = tk.Frame(parent, bg="white")
    tk.Label(frame, text=label_text, font=("Segoe UI", 11),
             bg="white", width=15, anchor="e").pack(side=tk.LEFT, padx=5)

    entry_frame, entry = create_modern_entry(frame, is_password=is_password, entry_width=width)
    entry_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)

    return frame, entry