import tkinter as tk

# Shared application state and utilities
# Initialize the root window
root = tk.Tk()
root.title("SARIMA")
root.geometry("400x600")

# keep commodities list for backwards compatibility (optional cache)
commodities = []

# Development helper flag. Set SARIMA_DEV_MODE=1 in your environment for dev-only UI shortcuts.
import os
dev_mode = os.environ.get('SARIMA_DEV_MODE', '0') == '1'

# Initialize database (creates sarima.db and tables) when the app_globals module is imported
try:
    from . import db as db_module
    db_module.init_db()
except Exception:
    # If DB init fails for any reason, continue without crashing; app will run in-memory
    db_module = None

def clear_frame():
    """Destroy all widgets in the main root window."""
    global root
    for widget in root.winfo_children():
        widget.destroy()


# Professional styled button: adds consistent font, colors and hover/focus effects
# This monkey-patches `tk.Button` so existing code calling `tk.Button(...)` keeps
# its original API while receiving a modern look. It does not change command callbacks
# or widget behavior.
try:
    _OriginalButton = tk.Button

    class StyledButton(_OriginalButton):
        def __init__(self, master=None, cnf=None, **kw):
            # Defaults for professional look
            defaults = {
                'bg': '#1976d2',
                'fg': 'white',
                'activebackground': '#1565c0',
                'activeforeground': 'white',
                'relief': 'flat',
                'bd': 0,
                'font': ('Segoe UI', 10, 'bold'),
                'cursor': 'hand2',
                'padx': 8,
                'pady': 4,
            }
            # Do not override explicit values passed by callers
            for k, v in defaults.items():
                kw.setdefault(k, v)

            # Create the underlying button
            super().__init__(master, cnf or {}, **kw)

            # Hover effect: slightly darker background on enter
            try:
                self._normal_bg = self.cget('bg')
                self._hover_bg = kw.get('activebackground', '#1565c0')
                self.bind('<Enter>', lambda e: self.configure(bg=self._hover_bg))
                self.bind('<Leave>', lambda e: self.configure(bg=self._normal_bg))
            except Exception:
                pass

            # Focus ring - subtle border when focused
            def on_focus_in(e):
                try:
                    self.configure(highlightthickness=1, highlightbackground='#90caf9')
                except Exception:
                    pass

            def on_focus_out(e):
                try:
                    self.configure(highlightthickness=0)
                except Exception:
                    pass

            self.bind('<FocusIn>', on_focus_in)
            self.bind('<FocusOut>', on_focus_out)

    # Replace tk.Button with StyledButton for the rest of the app
    tk.Button = StyledButton
except Exception:
    # If anything goes wrong, fall back silently to original Button
    try:
        tk.Button = _OriginalButton
    except Exception:
        pass
