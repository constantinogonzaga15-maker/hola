import tkinter as tk
from tkinter import messagebox
import re
import importlib
import traceback
import tkinter.ttk as ttk
from tkinter import filedialog
import csv
import threading

# Try to import shared globals; if unavailable, provide sensible fallbacks so this module can run standalone.
try:
    from app_globals import root, commodities, clear_frame
except ImportError:
    # Fallback definitions when app_globals cannot be resolved during development or testing.
    root = tk.Tk()
    root.title("SARIMA")
    # sensible default size so UI functions that rely on geometry don't error out
    try:
        root.geometry("400x600")
    except Exception:
        pass
    commodities = []
    def clear_frame():
        """remove all children from the root window"""
        try:
            for widget in root.winfo_children():
                widget.destroy()
        except Exception as e:
            print(f"Error clearing frame: {e}")

def get_show_get_started():
    """Import and return the show_get_started function from get_started module."""
    try:
        import get_started
        return get_started.show_get_started
    except (ImportError, AttributeError) as e:
        print(f"Could not import show_get_started: {e}")
        traceback.print_exc()
        return None

def schedule_navigation(target):
    """Schedule UI navigation after a short delay to ensure proper cleanup."""
    print(f"DEBUG: Scheduling navigation to {target.__name__ if callable(target) else target}")
    if callable(target):
        root.after(100, target)
    else:
        print(f"Warning: Invalid navigation target {target}")

def navigate_to_start():
    """Helper to navigate back to start page."""
    show_fn = get_show_get_started()
    if show_fn:
        print("DEBUG: Navigating to start page")
        schedule_navigation(show_fn)
    else:
        print("ERROR: Could not navigate to start page")

# Utility functions used across pages
def modern_button(parent, text, command, w=100, h=22, r=7):
    """Create a modern looking canvas button with consistent styling."""
    btn_canvas = tk.Canvas(parent, width=w+3, height=h+6, bg=parent.cget('bg'), highlightthickness=0)
    # Rectangle button with rounded corners
    rect_id = btn_canvas.create_rectangle(2, 2, w, h+2, fill="#2196f3", outline="#1976d2", width=2)
    # Text
    text_id = btn_canvas.create_text(w//2+1, h//2+2, text=text, font=("Segoe UI", 10, "bold"), fill="white", anchor="center")
    def on_enter(e):
        btn_canvas.itemconfig(rect_id, fill="#1565c0")  # darker blue
    def on_leave(e):
        btn_canvas.itemconfig(rect_id, fill="#2196f3")  # default blue
    btn_canvas.bind("<Enter>", on_enter)
    btn_canvas.bind("<Leave>", on_leave)
    bind_canvas_click(btn_canvas, command)
    btn_canvas.pack(side=tk.LEFT, padx=2)
    return btn_canvas

def top_left_back(target=None, text="Back"):
    """Place a small back button at the top-left of the root.

    If target is None, this will import and call `show_get_started`.
    """
    if target is None:
        try:
            from get_started import show_get_started
            target = show_get_started
        except Exception:
            # If import fails, do nothing
            return None
    # Remove any previous helper back buttons to avoid duplicates
    try:
        for child in list(root.winfo_children()):
            if getattr(child, "_is_top_left_back", False):
                child.destroy()
    except Exception:
        pass

    # Create a rounded, icon-only canvas button with a vector chevron
    w, h = 36, 36
    canvas = tk.Canvas(root, width=w, height=h, bg=root.cget('bg'), highlightthickness=0)
    # background rounded look (simple rectangle with light border)
    rect = canvas.create_rectangle(2, 2, w-2, h-2, fill="#F5F8F6", outline="#F5F8F6", width=1)

    # Draw a left chevron using two lines for crispness
    x1 = w * 0.62
    y1 = h * 0.25
    x2 = w * 0.38
    y2 = h * 0.5
    x3 = w * 0.62
    y3 = h * 0.75
    chevron1 = canvas.create_line(x1, y1, x2, y2, fill="#333333", width=3, capstyle=tk.ROUND, joinstyle=tk.ROUND)
    chevron2 = canvas.create_line(x2, y2, x3, y3, fill="#333333", width=3, capstyle=tk.ROUND, joinstyle=tk.ROUND)

    def on_enter(e):
        canvas.itemconfig(rect, fill="#F5F8F6")
    def on_leave(e):
        canvas.itemconfig(rect, fill="#F5F8F6")
    def on_click(e=None):
        try:
            target()
        except Exception:
            pass

    canvas.bind("<Enter>", on_enter)
    canvas.bind("<Leave>", on_leave)
    canvas.bind("<Button-1>", on_click)
    # mark the widget so we can find/destroy it later
    canvas._is_top_left_back = True
    canvas.place(x=10, y=10)
    return canvas


def bind_canvas_click(widget, command):
    """Utility to bind canvas-like widgets to a command reliably.

    Binds both Button-1 and ButtonRelease-1 and sets a hand cursor.
    """
    try:
        # Use press/release semantics but guard to avoid double-calls.
        # Some platforms or widget compositions deliver both press and release
        # events; we set a temporary flag on the widget to ensure the
        # command runs only once per click.
        def _on_press(e):
            # Press should register the click so users who press and release
            # outside the widget still have the action executed. We guard
            # against double-calls by tracking an "invoked" flag per click.
            try:
                widget._cop_pressed = True
                if not getattr(widget, '_cop_invoked', False):
                    widget._cop_invoked = True
                    try:
                        command()
                    except Exception:
                        # swallow to avoid breaking UI
                        pass
                # visual feedback: briefly change bg if possible
                try:
                    if not hasattr(widget, '_cop_prev_bg'):
                        widget._cop_prev_bg = widget.cget('bg')
                    widget.config(bg="#e8f0ff")
                except Exception:
                    pass
            except Exception:
                pass
        def _on_release(e):
            try:
                if getattr(widget, '_cop_pressed', False):
                    widget._cop_pressed = False
                # reset invoked flag so next click can invoke again
                if getattr(widget, '_cop_invoked', False):
                    try:
                        widget._cop_invoked = False
                    except Exception:
                        try:
                            del widget._cop_invoked
                        except Exception:
                            pass
                # restore background if we changed it
                try:
                    if hasattr(widget, '_cop_prev_bg'):
                        widget.config(bg=widget._cop_prev_bg)
                        try:
                            del widget._cop_prev_bg
                        except Exception:
                            pass
                except Exception:
                    pass
            except Exception:
                pass

        widget.bind("<Button-1>", _on_press)
        widget.bind("<ButtonRelease-1>", _on_release)
        # friendly cursor for clickable canvases
        try:
            widget.config(cursor="hand2")
        except Exception:
            pass
    except Exception:
        # best-effort; ignore failures
        pass


def show_admin_account_confirmation():
    """Show the admin account confirmation page with password verification."""
    clear_frame()
    top_left_back()
    root.configure(bg="white")  # Set consistent background

    # Header
    tk.Label(root, text="Admin Account Confirmation", 
            font=("Segoe UI", 22, "bold"), fg="black", bg="white").pack(pady=40)
    tk.Label(root, text="Please fill up the following fields to confirm your admin account:", 
            font=("Segoe UI", 13), fg="black", bg="white").pack(pady=10)
    
    # Form container
    form = tk.Frame(root, bg="#F5F8F6")
    form.pack(pady=10)

    # Email field
    tk.Label(form, text="Email:", font=("Segoe UI", 11), 
            bg="#F5F8F6").grid(row=0, column=0, sticky="e", padx=6, pady=4)
    email_entry = tk.Entry(form, font=("Segoe UI", 11), width=28)
    email_entry.grid(row=0, column=1, padx=6, pady=4)

    # Admin Password field
    tk.Label(form, text="Admin Password:", font=("Segoe UI", 11), 
            bg="#F5F8F6").grid(row=1, column=0, sticky="e", padx=6, pady=4)
    password_entry = tk.Entry(form, font=("Segoe UI", 11), show="*", width=28)
    password_entry.grid(row=1, column=1, padx=6, pady=4)

    # Error label for validation feedback
    error_label = tk.Label(form, text="", fg="red", bg="#F5F8F6", font=("Segoe UI", 9))
    error_label.grid(row=2, column=0, columnspan=2, pady=(4,0))

    def confirm_admin():
        """Handle admin account confirmation."""
        print("DEBUG: confirm_admin starting")
        email = email_entry.get().strip()
        entered_password = password_entry.get()
        
        # Validate fields
        if not email:
            error_label.config(text="Please enter your email")
            return
        if not entered_password:
            error_label.config(text="Please enter the admin password")
            return

        print(f"DEBUG: admin password entered: {bool(entered_password)}")
        error_label.config(text="")  # Clear any previous error

        # Verify admin password (replace with secure verification later)
        if entered_password == "commodity123":
            try:
                root.registered_role = "Admin"
                root.registered_username = email
                print("DEBUG: admin credentials set")
                print(f"DEBUG: admin email: {email}")
                schedule_navigation(show_admin)
            except Exception as e:
                print(f"DEBUG: error setting admin: {str(e)}")
                error_label.config(text="Error saving admin credentials")
        else:
            print("DEBUG: incorrect admin password")
            error_label.config(text="Incorrect admin password")

    # Modern styled confirm button
    button_frame = tk.Frame(root, bg="white")
    button_frame.pack(pady=20)
    modern_button(button_frame, "Confirm", confirm_admin, w=180, h=36, r=8)


def show_home():
    # Menu icon (three horizontal lines) at top right
    def open_menu(event=None):
        menu_win = tk.Toplevel(root)
        menu_win.title("Menu")
        menu_win.geometry("200x120")
        menu_win.configure(bg="#F5F8F6")
        tk.Label(menu_win, text="Menu", font=("Segoe UI", 14, "bold"), bg="#F5F8F6").pack(pady=8)
        def open_settings():
            messagebox.showinfo("Settings", "Settings page (to be implemented)")
        tk.Button(menu_win, text="Settings", command=open_settings, bg="#1976d2", fg="white", font=("Segoe UI", 11, "bold"), width=18).pack(pady=6)
        tk.Button(menu_win, text="Close", command=menu_win.destroy, bg="#F5F8F6", font=("Segoe UI", 10), width=18).pack(pady=2)

    menu_btn = tk.Canvas(root, width=40, height=40, highlightthickness=0, bg=root['bg'])
    menu_btn.place(x=350, y=10)
    for i in range(3):
        menu_btn.create_rectangle(10, 10 + i*8, 30, 16 + i*8, fill="#111", outline="")
    menu_btn.bind("<Button-1>", open_menu)
    def show_account_center():
        """Open Account Center window with profile info and options."""
        acc_win = tk.Toplevel(root)
        acc_win.title("Account Center")
        acc_win.geometry("380x320")
        acc_win.transient(root)
        acc_win.configure(bg="#F5F8F6")
        acc_win.resizable(False, False)

        # Header with accent color
        header_frame = tk.Frame(acc_win, bg="#1976d2", height=50)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        tk.Label(header_frame, text="Account Center", font=("Segoe UI", 16, "bold"), 
                 bg="#1976d2", fg="white").pack(pady=12)

        # Profile info frame with better styling
        info_frame = tk.Frame(acc_win, bg="white", relief="solid", borderwidth=1)
        info_frame.pack(padx=16, pady=12, fill=tk.BOTH, expand=True)

        username = getattr(root, 'registered_username', 'Not logged in')
        email = getattr(root, 'registered_email', 'N/A')
        role = getattr(root, 'registered_role', 'User')

        # Better profile display with color-coded role
        tk.Label(info_frame, text="Username", font=("Segoe UI", 9, "bold"), bg="white", fg="#666").pack(anchor="w", padx=12, pady=(12, 2))
        tk.Label(info_frame, text=username, font=("Segoe UI", 11, "bold"), bg="white", fg="#1976d2").pack(anchor="w", padx=12, pady=(0, 10))

        tk.Label(info_frame, text="Email", font=("Segoe UI", 9, "bold"), bg="white", fg="#666").pack(anchor="w", padx=12, pady=(0, 2))
        tk.Label(info_frame, text=email, font=("Segoe UI", 10), bg="white", fg="#333").pack(anchor="w", padx=12, pady=(0, 10))

        tk.Label(info_frame, text="Role", font=("Segoe UI", 9, "bold"), bg="white", fg="#666").pack(anchor="w", padx=12, pady=(0, 2))
        role_color = "#FF9800" if role == "Admin" else "#4CAF50"
        tk.Label(info_frame, text=role, font=("Segoe UI", 10, "bold"), bg="white", fg=role_color).pack(anchor="w", padx=12, pady=(0, 12))

        # Action buttons with better spacing
        btn_frame = tk.Frame(acc_win, bg="#F5F8F6")
        btn_frame.pack(pady=12, fill=tk.X, padx=16)

        def edit_profile():
            edit_win = tk.Toplevel(acc_win)
            edit_win.title("Account Settings")
            edit_win.geometry("420x500")
            edit_win.transient(root)
            edit_win.configure(bg="#F5F8F6")
            edit_win.resizable(False, False)
            
            # Header
            header = tk.Frame(edit_win, bg="#1976d2", height=50)
            header.pack(fill=tk.X)
            header.pack_propagate(False)
            tk.Label(header, text="Account Settings", font=("Segoe UI", 14, "bold"), 
                    bg="#1976d2", fg="white").pack(pady=12)

            # Content frame with scrolling
            content_frame = tk.Frame(edit_win, bg="#F5F8F6")
            content_frame.pack(fill=tk.BOTH, expand=True, padx=16, pady=12)

            # Email section with better visual hierarchy
            tk.Label(content_frame, text="Email Address", bg="#F5F8F6", font=("Segoe UI", 11, "bold"), fg="#1976d2").pack(anchor="w", pady=(8, 4))
            email_entry = tk.Entry(content_frame, width=40, font=("Segoe UI", 10), relief="solid", borderwidth=1)
            email_entry.insert(0, email)
            email_entry.pack(pady=(0, 12), fill=tk.X)

            # Separator
            tk.Frame(content_frame, bg="#DDD", height=1).pack(fill=tk.X, pady=8)

            # Password change section
            tk.Label(content_frame, text="Change Password", bg="#F5F8F6", font=("Segoe UI", 11, "bold"), fg="#1976d2").pack(anchor="w", pady=(8, 4))
            
            tk.Label(content_frame, text="Current Password", bg="#F5F8F6", font=("Segoe UI", 9), fg="#666").pack(anchor="w", pady=(4, 2))
            current_pw_entry = tk.Entry(content_frame, show="•", width=40, font=("Segoe UI", 10), relief="solid", borderwidth=1)
            current_pw_entry.pack(pady=(0, 8), fill=tk.X)

            tk.Label(content_frame, text="New Password", bg="#F5F8F6", font=("Segoe UI", 9), fg="#666").pack(anchor="w", pady=(4, 2))
            new_pw_entry = tk.Entry(content_frame, show="•", width=40, font=("Segoe UI", 10), relief="solid", borderwidth=1)
            new_pw_entry.pack(pady=(0, 8), fill=tk.X)

            tk.Label(content_frame, text="Confirm New Password", bg="#F5F8F6", font=("Segoe UI", 9), fg="#666").pack(anchor="w", pady=(4, 2))
            confirm_pw_entry = tk.Entry(content_frame, show="•", width=40, font=("Segoe UI", 10), relief="solid", borderwidth=1)
            confirm_pw_entry.pack(pady=(0, 12), fill=tk.X)

            # Status label with better styling
            status_label = tk.Label(content_frame, text="", bg="#F5F8F6", font=("Segoe UI", 9), justify=tk.LEFT)
            status_label.pack(pady=(8, 0), fill=tk.X)

            def save_changes():
                try:
                    from sarima import db
                    user_id = getattr(root, 'registered_user_id', None)
                    if not user_id:
                        status_label.config(text="❌ User ID not found.", fg="red")
                        return

                    updated_email = False
                    updated_password = False

                    # Update email if changed
                    new_email = email_entry.get().strip()
                    if new_email and new_email != email:
                        db.update_user_profile(user_id, email=new_email)
                        root.registered_email = new_email
                        updated_email = True

                    # Update password if provided
                    new_pw = new_pw_entry.get()
                    if new_pw:
                        if new_pw != confirm_pw_entry.get():
                            status_label.config(text="❌ New passwords do not match.", fg="red")
                            return
                        if len(new_pw) < 6:
                            status_label.config(text="❌ Password must be at least 6 characters.", fg="red")
                            return

                        # Verify current password
                        current_pw = current_pw_entry.get()
                        user_data = db.get_user_by_id(user_id)
                        if not user_data or not db.verify_password_token(user_data.get('password_hash'), current_pw):
                            status_label.config(text="❌ Current password is incorrect.", fg="red")
                            return

                        # Set new password
                        db.set_user_password(user_id, new_pw)
                        updated_password = True

                    if updated_email or updated_password:
                        msg_parts = []
                        if updated_email:
                            msg_parts.append("Email updated")
                        if updated_password:
                            msg_parts.append("Password updated")
                        status_label.config(text=f"✓ {' and '.join(msg_parts)}!", fg="green")
                        edit_win.after(2000, edit_win.destroy)
                    else:
                        status_label.config(text="No changes made.", fg="#666")
                except Exception as e:
                    status_label.config(text=f"❌ Error: {str(e)[:50]}", fg="red")

            # Action buttons with better styling
            button_frame = tk.Frame(content_frame, bg="#F5F8F6")
            button_frame.pack(pady=16, fill=tk.X)

            tk.Button(button_frame, text="Save Changes", command=save_changes, bg="#4CAF50", fg="white", 
                     font=("Segoe UI", 10, "bold"), width=15, relief="flat", cursor="hand2").pack(side=tk.LEFT, padx=4)
            tk.Button(button_frame, text="Close", command=edit_win.destroy, bg="#757575", fg="white", 
                     font=("Segoe UI", 10, "bold"), width=15, relief="flat", cursor="hand2").pack(side=tk.LEFT, padx=4)

        def logout():
            if messagebox.askyesno("Logout", "Are you sure you want to log out?"):
                acc_win.destroy()
                show_get_started = get_show_get_started()
                if show_get_started:
                    schedule_navigation(show_get_started)

        def show_admin_panel():
            """Show admin panel with user list and login history."""
            admin_win = tk.Toplevel(acc_win)
            admin_win.title("Admin Panel - User Management")
            admin_win.geometry("750x550")
            admin_win.transient(root)
            admin_win.configure(bg="#F5F8F6")
            admin_win.resizable(True, True)

            # Header with accent
            header_frame = tk.Frame(admin_win, bg="#FF9800", height=50)
            header_frame.pack(fill=tk.X)
            header_frame.pack_propagate(False)
            tk.Label(header_frame, text="User Management & Login History", font=("Segoe UI", 14, "bold"), 
                    bg="#FF9800", fg="white").pack(pady=12)

            # Create a frame with two columns: Users and Login History
            main_frame = tk.Frame(admin_win, bg="#F5F8F6")
            main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

            # Left column: Users list with better styling
            left_frame = tk.Frame(main_frame, bg="white", relief="solid", borderwidth=1)
            left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
            
            left_header = tk.Frame(left_frame, bg="#2196F3", height=40)
            left_header.pack(fill=tk.X)
            left_header.pack_propagate(False)
            tk.Label(left_header, text="Registered Users", font=("Segoe UI", 11, "bold"), 
                    bg="#2196F3", fg="white").pack(pady=8)

            # Treeview for users
            users_tree = tk.ttk.Treeview(left_frame, columns=("ID", "Username", "Email", "Role", "Created"), height=15, show="headings")
            users_tree.column("ID", width=30)
            users_tree.column("Username", width=100)
            users_tree.column("Email", width=120)
            users_tree.column("Role", width=60)
            users_tree.column("Created", width=100)
            
            users_tree.heading("ID", text="ID")
            users_tree.heading("Username", text="Username")
            users_tree.heading("Email", text="Email")
            users_tree.heading("Role", text="Role")
            users_tree.heading("Created", text="Created At")
            
            users_tree.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

            # Scrollbar for users tree
            users_scroll = tk.ttk.Scrollbar(left_frame, orient=tk.VERTICAL, command=users_tree.yview)
            users_scroll.pack(side=tk.RIGHT, fill=tk.Y)
            users_tree.config(yscroll=users_scroll.set)

            # Right column: Login history with better styling
            right_frame = tk.Frame(main_frame, bg="white", relief="solid", borderwidth=1)
            right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))

            right_header = tk.Frame(right_frame, bg="#2196F3", height=40)
            right_header.pack(fill=tk.X)
            right_header.pack_propagate(False)
            tk.Label(right_header, text="Login History", font=("Segoe UI", 11, "bold"), 
                    bg="#2196F3", fg="white").pack(pady=8)

            # Treeview for login history
            history_tree = tk.ttk.Treeview(right_frame, columns=("Username", "Login Time"), height=15, show="headings")
            history_tree.column("Username", width=150)
            history_tree.column("Login Time", width=200)
            
            history_tree.heading("Username", text="Username")
            history_tree.heading("Login Time", text="Login Time")
            
            history_tree.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

            # Scrollbar for history tree
            history_scroll = tk.ttk.Scrollbar(right_frame, orient=tk.VERTICAL, command=history_tree.yview)
            history_scroll.pack(side=tk.RIGHT, fill=tk.Y)
            history_tree.config(yscroll=history_scroll.set)

            def load_users():
                """Load all users into the tree."""
                try:
                    from sarima import db
                    users = db.list_users()
                    for item in users_tree.get_children():
                        users_tree.delete(item)
                    for u in users:
                        created_at = u.get('created_at', 'N/A')
                        if created_at and 'T' in str(created_at):
                            created_at = str(created_at).split('T')[0]  # Format to date only
                        users_tree.insert("", 0, values=(
                            u.get('id'),
                            u.get('username', ''),
                            u.get('email', ''),
                            u.get('role', ''),
                            created_at
                        ))
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to load users: {e}")

            def load_history():
                """Load login history into the tree."""
                try:
                    from sarima import db
                    history = db.get_login_history(limit=100)
                    for item in history_tree.get_children():
                        history_tree.delete(item)
                    for h in history:
                        login_time = h.get('login_time', 'N/A')
                        if login_time and 'T' in str(login_time):
                            login_time = str(login_time).replace('T', ' ')  # Format datetime
                        history_tree.insert("", 0, values=(
                            h.get('username', ''),
                            login_time
                        ))
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to load login history: {e}")

            def on_user_select(event):
                """When user is selected, show their login history."""
                selected = users_tree.selection()
                if selected:
                    item = selected[0]
                    values = users_tree.item(item, 'values')
                    user_id = values[0]
                    try:
                        from sarima import db
                        user_history = db.get_login_history(user_id=user_id, limit=50)
                        for item in history_tree.get_children():
                            history_tree.delete(item)
                        for h in user_history:
                            login_time = h.get('login_time', 'N/A')
                            if login_time and 'T' in str(login_time):
                                login_time = str(login_time).replace('T', ' ')
                            history_tree.insert("", 0, values=(
                                h.get('username', ''),
                                login_time
                            ))
                    except Exception as e:
                        messagebox.showerror("Error", f"Failed to load user history: {e}")

            users_tree.bind("<<TreeviewSelect>>", on_user_select)

            # Load initial data
            load_users()
            load_history()

            # Buttons
            btn_frame = tk.Frame(admin_win, bg="#F5F8F6")
            btn_frame.pack(pady=10)
            tk.Button(btn_frame, text="Refresh", command=lambda: (load_users(), load_history()), bg="#4CAF50", fg="white", width=15).pack(side=tk.LEFT, padx=4)
            tk.Button(btn_frame, text="Close", command=admin_win.destroy, bg="#9E9E9E", fg="white", width=15).pack(side=tk.LEFT, padx=4)

        tk.Button(btn_frame, text="Settings", command=edit_profile, bg="#2196F3", fg="white", 
                 font=("Segoe UI", 10, "bold"), width=16, relief="flat", cursor="hand2").pack(pady=6)
        
        # Show Admin Panel button only if user is Admin
        if role == "Admin":
            tk.Button(btn_frame, text="Admin Panel", command=show_admin_panel, bg="#FF9800", fg="white", 
                     font=("Segoe UI", 10, "bold"), width=16, relief="flat", cursor="hand2").pack(pady=6)
        
        tk.Button(btn_frame, text="Logout", command=logout, bg="#D32F2F", fg="white", 
                 font=("Segoe UI", 10, "bold"), width=16, relief="flat", cursor="hand2").pack(pady=6)
        tk.Button(btn_frame, text="Close", command=acc_win.destroy, bg="#757575", fg="white", 
                 font=("Segoe UI", 10, "bold"), width=16, relief="flat", cursor="hand2").pack(pady=6)

    # Developer-only shortcuts (do NOT bypass auth checks). Controlled by SARIMA_DEV_MODE env var.
    try:
        import app_globals as ag
        if getattr(ag, 'dev_mode', False):
            def open_dev_tools():
                win = tk.Toplevel(root)
                win.title('Dev Tools')
                win.geometry('300x180')
                tk.Label(win, text='Developer Shortcuts', font=("Segoe UI", 12, 'bold')).pack(pady=8)
                # Quick links — these only open the pages; permission guards remain in those pages
                btn_frame = tk.Frame(win)
                btn_frame.pack(pady=6)
                try:
                    from SARIMA_pages import show_login, show_admin_signup
                    tk.Button(btn_frame, text='Open Login', command=lambda: [win.destroy(), show_login()], width=20).pack(pady=4)
                    tk.Button(btn_frame, text='Admin Sign Up', command=lambda: [win.destroy(), show_admin_signup()], width=20).pack(pady=4)
                except Exception:
                    # Fallback: try loading by name if direct imports fail
                    try:
                        tk.Button(btn_frame, text='Open Login', command=lambda: [win.destroy(), schedule_navigation(get_show_login())], width=20).pack(pady=4)
                    except Exception:
                        pass
            dev_btn = tk.Button(root, text='Dev Tools', command=open_dev_tools, bg='#9C27B0', fg='white')
            dev_btn.place(x=300, y=10)
    except Exception:
        pass

    clear_frame()
    top_left_back()
    
    # Account Center button in top-right corner
    account_btn = tk.Canvas(root, width=40, height=40, highlightthickness=0, bg=root['bg'])
    account_btn.place(relx=0.98, rely=0.02, anchor="ne")
    account_btn.create_oval(5, 5, 35, 35, fill="#2196F3", outline="#1565C0", width=2)
    account_btn.create_text(20, 20, text="A", font=("Arial", 16, "bold"), fill="white")
    account_btn.bind("<Button-1>", lambda e: show_account_center())
    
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
        # Include Product Category in the search results table
        tk.Label(table_frame, text="Name of Commodities", font=("Arial", 12)).grid(row=0, column=0, padx=10)
        tk.Label(table_frame, text="Product Category", font=("Arial", 12)).grid(row=0, column=1, padx=10)
        tk.Label(table_frame, text="Brand Names", font=("Arial", 12)).grid(row=0, column=2, padx=10)
        tk.Label(table_frame, text="Size/weight", font=("Arial", 12)).grid(row=0, column=3, padx=10)
        tk.Label(table_frame, text="Price", font=("Arial", 12)).grid(row=0, column=4, padx=10)
        for i, c in enumerate(data):
            tk.Label(table_frame, text=c.get("name", "")).grid(row=i+1, column=0, padx=10)
            tk.Label(table_frame, text=c.get("category", "")).grid(row=i+1, column=1, padx=10)
            tk.Label(table_frame, text=c.get("brand", "")).grid(row=i+1, column=2, padx=10)
            tk.Label(table_frame, text=c.get("size", "")).grid(row=i+1, column=3, padx=10)
            tk.Label(table_frame, text=c.get("price", "")).grid(row=i+1, column=4, padx=10)

    def search_action():
        query = search_entry.get().lower()
        results = [
            c for c in commodities
            if query in c.get("name", "").lower()
            or query in c.get("brand", "").lower()
            or query in c.get("category", "").lower()
        ]
        render_table(results)

    # Add Go button to search_frame
    show_get_started = get_show_get_started()
    modern_button(search_frame, "Go", search_action, w=180, h=36, r=8)

    # Add home page buttons
    button_frame = tk.Frame(root, bg="#F5F8F6")
    button_frame.pack(pady=10)
    # Show Admin Page button only when a user is signed-in as Admin
    if getattr(root, 'registered_role', None) == "Admin" and getattr(root, 'registered_username', None):
        modern_button(button_frame, "Admin Page", show_admin, w=180, h=36, r=8)

    def confirm_logout():
        if messagebox.askyesno("Logout", "Are you sure you want to log out?"):
            show_get_started = get_show_get_started()
            if show_get_started:
                root.after(100, show_get_started)
    modern_button(button_frame, "Logout", confirm_logout, w=180, h=36, r=8)

    # Add a Back button at the bottom of the page, centered
    back_frame = tk.Frame(root, bg="#F5F8F6")
    back_frame.pack(pady=10)
    # Use local import to support both package and direct-run layouts
    show_get_started = get_show_get_started()
    if show_get_started:
        modern_button(back_frame, "Back", show_get_started, w=180, h=36, r=8)
    else:
        modern_button(back_frame, "Back", lambda: clear_frame(), w=180, h=36, r=8)


def modern_button(parent, text, command, w=100, h=22, r=7):
    """Create a modern looking canvas button with consistent styling."""
    btn_canvas = tk.Canvas(parent, width=w+3, height=h+6, bg=parent.cget('bg'), highlightthickness=0)
    # Rectangle button
    rect_id = btn_canvas.create_rectangle(2, 2, w, h+2, fill="#2196f3", outline="#1976d2", width=2)
    # Text
    text_id = btn_canvas.create_text(w//2+1, h//2+2, text=text, font=("Segoe UI", 10, "bold"), fill="white", anchor="center")
    def on_enter(e):
        btn_canvas.itemconfig(rect_id, fill="#1565c0")  # darker blue
    def on_leave(e):
        btn_canvas.itemconfig(rect_id, fill="#2196f3")  # default blue
    btn_canvas.bind("<Enter>", on_enter)
    btn_canvas.bind("<Leave>", on_leave)
    bind_canvas_click(btn_canvas, command)
    btn_canvas.pack(side=tk.LEFT, padx=2)
    return btn_canvas


def show_admin_signup():
    clear_frame()
    top_left_back()
    root.configure(bg="#F5F8F6")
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
    tk.Button(root, text="Sign Up", command=register_admin, bg="#F5F8F6").pack(pady=10)
    tk.Button(root, text="Back", command=show_home, bg="#F5F8F6").pack(pady=5)
    def confirm_logout():
        if messagebox.askyesno("Logout", "Are you sure you want to log out?"):
            show_get_started = get_show_get_started()
            if show_get_started:
                show_get_started()
    tk.Button(root, text="Logout", command=confirm_logout, bg="#F5F8F6").pack(pady=10)


def show_user_management():
    """Admin-only: list and manage user accounts (reset password, edit, delete)."""
    # Security guard
    if getattr(root, 'registered_role', None) != "Admin":
        messagebox.showerror("Access denied", "User management is available to Admin users only.")
        return

    clear_frame()
    top_left_back(show_admin)
    root.configure(bg="#F5F8F6")
    tk.Label(root, text="User Management", font=("Segoe UI", 20, "bold"), bg="#F5F8F6").pack(pady=12)

    from sarima import db
    users = db.list_users()

    frame = tk.Frame(root, bg="#F5F8F6")
    frame.pack(pady=8)

    headers = ["ID", "Name", "Username", "Email", "Role", "Actions"]
    for c, h in enumerate(headers):
        tk.Label(frame, text=h, font=("Arial", 10, "bold"), bg="#F5F8F6", borderwidth=1, relief="solid", width=12).grid(row=0, column=c, sticky="nsew")

    def refresh():
        for w in frame.winfo_children():
            w.destroy()
        usrlist = db.list_users()
        for c, h in enumerate(headers):
            tk.Label(frame, text=h, font=("Arial", 10, "bold"), bg="#F5F8F6", borderwidth=1, relief="solid", width=12).grid(row=0, column=c, sticky="nsew")
        for i, u in enumerate(usrlist):
            r = i+1
            tk.Label(frame, text=str(u.get("id")), bg="#F5F8F6", width=6).grid(row=r, column=0)
            tk.Label(frame, text=u.get("name", ""), bg="#F5F8F6", width=18).grid(row=r, column=1)
            tk.Label(frame, text=u.get("username", ""), bg="#F5F8F6", width=14).grid(row=r, column=2)
            tk.Label(frame, text=u.get("email", ""), bg="#F5F8F6", width=20).grid(row=r, column=3)
            tk.Label(frame, text=u.get("role", ""), bg="#F5F8F6", width=10).grid(row=r, column=4)
            action_frame = tk.Frame(frame, bg="#F5F8F6")
            action_frame.grid(row=r, column=5)

            def make_reset(user_id):
                def _reset():
                    win = tk.Toplevel(root)
                    win.title("Reset Password")
                    tk.Label(win, text="New password:").pack(pady=4)
                    p1 = tk.Entry(win, show="*")
                    p1.pack(pady=2)
                    tk.Label(win, text="Confirm password:").pack(pady=4)
                    p2 = tk.Entry(win, show="*")
                    p2.pack(pady=2)
                    def do_reset():
                        npw = p1.get()
                        if not npw:
                            messagebox.showerror("Error", "Password cannot be empty")
                            return
                        if npw != p2.get():
                            messagebox.showerror("Error", "Passwords do not match")
                            return
                        try:
                            db.set_user_password(user_id, npw)
                            messagebox.showinfo("OK", "Password reset")
                            win.destroy()
                        except Exception as e:
                            messagebox.showerror("Error", f"Failed to reset password: {e}")
                    tk.Button(win, text="Reset", command=do_reset).pack(pady=6)
                return _reset

            def make_edit(user):
                def _edit():
                    win = tk.Toplevel(root)
                    win.title("Edit User")
                    tk.Label(win, text="Name:").pack()
                    e_name = tk.Entry(win); e_name.insert(0, user.get("name", "")); e_name.pack()
                    tk.Label(win, text="Username:").pack()
                    e_user = tk.Entry(win); e_user.insert(0, user.get("username", "")); e_user.pack()
                    tk.Label(win, text="Email:").pack()
                    e_email = tk.Entry(win); e_email.insert(0, user.get("email", "")); e_email.pack()
                    tk.Label(win, text="Role:").pack()
                    role_var = tk.StringVar(value=user.get("role", "Client"))
                    role_menu = tk.OptionMenu(win, role_var, "Admin", "Client")
                    role_menu.pack()
                    def save():
                        try:
                            db.update_user_profile(user.get("id"), name=e_name.get().strip(), username=e_user.get().strip(), email=e_email.get().strip(), role=role_var.get())
                            messagebox.showinfo("OK", "User updated")
                            win.destroy(); refresh()
                        except Exception as e:
                            messagebox.showerror("Error", f"Failed to update user: {e}")
                    tk.Button(win, text="Save", command=save).pack(pady=6)
                return _edit

            def make_delete(user_id):
                def _del():
                    if messagebox.askyesno("Delete", "Delete this user?"):
                        try:
                            db.delete_user_by_id(user_id)
                            refresh()
                        except Exception as e:
                            messagebox.showerror("Error", f"Failed to delete user: {e}")
                return _del

            tk.Button(action_frame, text="Reset PW", command=make_reset(u.get("id")), bg="#F5F8F6").pack(side=tk.LEFT, padx=2)
            tk.Button(action_frame, text="Edit", command=make_edit(u), bg="#F5F8F6").pack(side=tk.LEFT, padx=2)
            # Prevent deleting the current signed-in admin
            if u.get("username") != getattr(root, 'registered_username', None):
                tk.Button(action_frame, text="Delete", command=make_delete(u.get("id")), bg="#F5F8F6").pack(side=tk.LEFT, padx=2)

    refresh()

    # Back button
    btnf = tk.Frame(root, bg="#F5F8F6")
    btnf.pack(pady=8)
    modern_button(btnf, "Back", show_admin, w=160, h=32)


def show_admin():
    clear_frame()
    top_left_back()
    root.configure(bg="#F5F8F6")
    tk.Label(root, text="Admin Page", font=("Segoe UI", 32, "bold"), fg="black", bg="#F5F8F6").pack(pady=20)
    table_frame = tk.Frame(root)
    table_frame.pack(pady=10)
    tk.Label(table_frame, text="Name of Commodities", font=("Arial", 12)).grid(row=0, column=0, padx=10)
    tk.Label(table_frame, text="Product Category", font=("Arial", 12)).grid(row=0, column=1, padx=10)
    tk.Label(table_frame, text="Brand Names", font=("Arial", 12)).grid(row=0, column=2, padx=10)
    tk.Label(table_frame, text="Size/weight", font=("Arial", 12)).grid(row=0, column=3, padx=10)
    tk.Label(table_frame, text="Price", font=("Arial", 12)).grid(row=0, column=4, padx=10)
    name_entry = tk.Entry(table_frame)
    name_entry.grid(row=1, column=0, padx=10)
    category_entry = tk.Entry(table_frame)
    category_entry.grid(row=1, column=1, padx=10)
    brand_entry = tk.Entry(table_frame)
    brand_entry.grid(row=1, column=2, padx=10)
    size_entry = tk.Entry(table_frame)
    size_entry.grid(row=1, column=3, padx=10)
    price_entry = tk.Entry(table_frame)
    price_entry.grid(row=1, column=4, padx=10)
    # Inline error label for commodity form validation
    save_error_label = tk.Label(table_frame, text="", fg="red", bg=table_frame.cget('bg'))
    save_error_label.grid(row=2, column=0, columnspan=6, pady=(6,4))

    # Frame for displaying saved data like a table
    data_frame = tk.Frame(root)
    data_frame.pack(pady=10)

    def render_data_table():
        from sarima import db
        for widget in data_frame.winfo_children():
            widget.destroy()
        rows = db.list_commodities()
        if not rows:
            return
        # Table headers (now include Product Category)
        headers = ["Name", "Category", "Brand", "Size/weight", "Price", ""]
        for col, h in enumerate(headers):
            tk.Label(data_frame, text=h, font=("Arial", 11, "bold"), borderwidth=1, relief="solid", width=16 if col < 5 else 4, bg="#F5F8F6").grid(row=0, column=col, sticky="nsew")
        # Table rows (use DB rows which include id)
        for row_idx, r in enumerate(rows):
            tk.Label(data_frame, text=r.get("name", ""), font=("Arial", 11), borderwidth=1, relief="solid", width=16).grid(row=row_idx+1, column=0, sticky="nsew")
            tk.Label(data_frame, text=r.get("category", ""), font=("Arial", 11), borderwidth=1, relief="solid", width=16).grid(row=row_idx+1, column=1, sticky="nsew")
            tk.Label(data_frame, text=r.get("brand", ""), font=("Arial", 11), borderwidth=1, relief="solid", width=16).grid(row=row_idx+1, column=2, sticky="nsew")
            tk.Label(data_frame, text=r.get("size", ""), font=("Arial", 11), borderwidth=1, relief="solid", width=16).grid(row=row_idx+1, column=3, sticky="nsew")
            tk.Label(data_frame, text=r.get("price", ""), font=("Arial", 11), borderwidth=1, relief="solid", width=16).grid(row=row_idx+1, column=4, sticky="nsew")
            # Three-dot button (moved to its own last column to avoid overlapping other columns)
            dot_btn = tk.Canvas(data_frame, width=20, height=20, bg="#F5F8F6", highlightthickness=0)
            cx = 10
            for i in range(3):
                y = 5 + i*5
                dot_btn.create_oval(cx-2, y-2, cx+2, y+2, fill="#666", outline="")
            dot_btn.grid(row=row_idx+1, column=5, sticky="nsew", padx=2)
            def make_menu(row_data):
                def show_menu(event):
                    menu = tk.Menu(data_frame, tearoff=0)
                    def edit_row():
                        edit_win = tk.Toplevel(root)
                        edit_win.title("Edit Commodity")
                        edit_win.geometry("300x300")
                        tk.Label(edit_win, text="Edit Commodity", font=("Arial", 13, "bold")).pack(pady=8)
                        fields = ["name", "category", "brand", "size", "price"]
                        entries = {}
                        for f in fields:
                            tk.Label(edit_win, text=f.capitalize()+":").pack()
                            e = tk.Entry(edit_win)
                            e.insert(0, row_data.get(f, ""))
                            e.pack()
                            entries[f] = e
                        def save_edits():
                            # validate price
                            try:
                                p = entries["price"].get().strip()
                                if p:
                                    float(p)
                            except Exception:
                                messagebox.showerror("Error", "Price must be a number.")
                                return
                            from sarima import db as _db
                            _db.update_commodity(row_data["id"], name=entries["name"].get(), category=entries["category"].get(), brand=entries["brand"].get(), size=entries["size"].get(), price=entries["price"].get())
                            render_data_table()
                            edit_win.destroy()
                        tk.Button(edit_win, text="Save", command=save_edits, bg="#F5F8F6").pack(pady=8)
                        tk.Button(edit_win, text="Cancel", command=edit_win.destroy).pack()
                    def remove_row():
                        if messagebox.askyesno("Remove", "Remove this commodity?"):
                            from sarima import db as _db
                            _db.delete_commodity(row_data["id"])
                            render_data_table()
                    menu.add_command(label="Edit", command=edit_row)
                    menu.add_command(label="Remove", command=remove_row)
                    menu.tk_popup(event.x_root, event.y_root)
                return show_menu
            dot_btn.bind("<Button-1>", make_menu(r))

    def save_commodity():
        # Inline validation
        save_error_label.config(text="")
        name = name_entry.get().strip()
        price = price_entry.get().strip()
        if not name:
            save_error_label.config(text="Name is required.")
            return
        if price:
            try:
                float(price)
            except Exception:
                save_error_label.config(text="Price must be a number.")
                return
        from sarima import db
        db.add_commodity(name, brand_entry.get().strip(), size_entry.get().strip(), price, category_entry.get().strip())
        name_entry.delete(0, tk.END)
        category_entry.delete(0, tk.END)
        brand_entry.delete(0, tk.END)
        size_entry.delete(0, tk.END)
        price_entry.delete(0, tk.END)
        render_data_table()

    render_data_table()
    def modern_button(parent, text, command, pady=8):
        w, h = 140, 26
        btn_canvas = tk.Canvas(parent, width=w+3, height=h+8, bg="#F5F8F6", highlightthickness=0)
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
        bind_canvas_click(btn_canvas, command)
        btn_canvas.pack(pady=pady)
        return btn_canvas

    modern_button(root, "Save Commodity", save_commodity, pady=10)
    modern_button(root, "Back to Home", show_home, pady=5)
    # Sarima Prediction page access (Admin-only)
    def open_prediction():
        # Guard: only Admins may open prediction
        if getattr(root, 'registered_role', None) != "Admin":
            messagebox.showerror("Access denied", "Sarima Prediction is available to Admin users only.")
            return
        show_sarima_prediction()
    modern_button(root, "Sarima Prediction", open_prediction, pady=8)


def show_login():
    clear_frame()
    top_left_back()
    root.configure(bg="white")  # Set root background to match form
    tk.Label(root, text="Log in Your Account", font=("Segoe UI", 28, "bold"), bg="white", fg="black").pack(pady=20, anchor="center")
    form_frame = tk.Frame(root, bg="white")
    form_frame.pack(pady=2)
    form_frame.place(relx=0.5, rely=0.5, anchor="center")
    # Inline error label for login validation
    login_error_label = tk.Label(form_frame, text="", fg="red", bg="white", font=("Segoe UI", 9))
    login_error_label.pack(pady=(4,0))
    def square_entry(parent, show=None, is_password=False):
        # Create a canvas-backed entry so the rectangle fills the available width
        bg = parent.cget('bg') if isinstance(parent, tk.Widget) else 'white'
        frame = tk.Frame(parent, bg=bg)
        canvas_w, canvas_h = 340, 36
        canvas = tk.Canvas(frame, width=canvas_w, height=canvas_h, bg=bg, highlightthickness=0)
        # Draw the full-width rectangle (the visual "box")
        rect = canvas.create_rectangle(2, 2, canvas_w-4, canvas_h-4, fill=bg, outline="#060606", width=1)

        # Entry widget will be placed inside the canvas so it visually sits within the box
        entry = tk.Entry(frame, bd=0, relief="flat", font=("Segoe UI", 12), show=show, bg=bg, fg="black")

        # Eye icon for password fields: create as a small canvas and place it inside the main canvas
        eye_canvas = None
        eye_w = 24
        if is_password:
            eye_canvas = tk.Canvas(frame, width=eye_w, height=20, bg=bg, highlightthickness=0)
            def draw_eye(opened=True):
                eye_canvas.delete("all")
                # outer eye
                eye_canvas.create_oval(1, 2, eye_w-2, 18, outline="#111", width=2, fill=bg)
                if opened:
                    eye_canvas.create_oval(eye_w//2-3, 7, eye_w//2+3, 13, fill="#111", outline="")
                else:
                    eye_canvas.create_line(3, 16, eye_w-3, 4, fill="#030303", width=2)
            show_pw = [show is None or show == ""]
            def toggle_pw(e=None):
                show_pw[0] = not show_pw[0]
                entry.config(show="" if show_pw[0] else "*")
                draw_eye(show_pw[0])
            draw_eye(show_pw[0])
            eye_canvas.bind("<Button-1>", toggle_pw)

        # Place entry and eye inside the canvas using create_window so they appear inside the box
        padding = 8
        eye_space = eye_w + 8 if is_password else 0
        entry_width = canvas_w - padding*2 - eye_space
        canvas.create_window(padding, canvas_h//2, anchor="w", window=entry, width=entry_width, height=22)
        if is_password and eye_canvas is not None:
            canvas.create_window(canvas_w - padding - eye_w, canvas_h//2, anchor="w", window=eye_canvas)

        # Bind focus/hover draw behavior to the canvas rectangle (keeps behavior tidy)
        def draw_focus(highlight=False):
            color = "#1976d2" if highlight else "#060606"
            canvas.itemconfig(rect, outline=color)

        entry.bind("<FocusIn>", lambda e: draw_focus(True))
        entry.bind("<FocusOut>", lambda e: draw_focus(False))
        entry.bind("<Enter>", lambda e: draw_focus(True))
        entry.bind("<Leave>", lambda e: draw_focus(False))

        canvas.pack()
        return frame, entry

    label_font = ("Segoe UI", 11)
    for label, frame_entry in [
        ("Name:", lambda: square_entry(form_frame)),
        ("Username:", lambda: square_entry(form_frame)),
        ("Email:", lambda: square_entry(form_frame)),
        ("Password:", lambda: square_entry(form_frame, show="*", is_password=True)),
    ]:
        tk.Label(form_frame, text=label, font=label_font, anchor="center", width=16, justify="center", bg="white", fg="black").pack(anchor="center")
        f, e = frame_entry()
        f.pack(pady=2, anchor="center")
        if label == "Name:":
            name_frame, name_entry = f, e
        elif label == "Username:":
            user_frame, username_entry = f, e
        elif label == "Email:":
            email_frame, email_entry = f, e
        elif label == "Password:":
            pass_frame, password_entry = f, e
    tk.Label(form_frame, text="Role (Admin/Client)", font=label_font, anchor="center", width=16, justify="center", bg="white").pack(anchor="center")
    role_var = tk.StringVar(value="Client")
    # Make a frame for the role menu to match button styling
    role_frame = tk.Frame(form_frame, bg="white")
    role_frame.pack(pady=2, anchor="center")
    role_menu = tk.OptionMenu(role_frame, role_var, "Admin", "Client")
    role_menu.config(font=("Segoe UI", 9), bg="white")
    role_menu.pack()

    # Modern style confirm button and login handler
    def login_action():
        """Handle login form submission and navigation."""
        # Detailed debug logging to trace execution
        print("DEBUG: login_action starting")
        print(f"DEBUG: username entered: {bool(username_entry.get())}")
        print(f"DEBUG: password entered: {bool(password_entry.get())}")

        try:
            # Validate form fields
            login_error_label.config(text="")
            if not username_entry.get():
                login_error_label.config(text="Please enter your username or email.")
                return
            if not password_entry.get():
                login_error_label.config(text="Please enter your password.")
                return

            # Get values before validation
            identifier = username_entry.get().strip()
            password = password_entry.get().strip()
            selected_role = role_var.get()

            # Verify against database
            from sarima import db
            print("DEBUG: Attempting DB verification")
            user_info = db.verify_user(identifier, password)
            print(f"DEBUG: DB verification result: {bool(user_info)}")

            if user_info:
                # Store user info in root for session management
                root.registered_name = user_info.get("name", "Unknown")
                root.registered_username = user_info.get("username", identifier)
                root.registered_role = user_info.get("role", selected_role)

                print("DEBUG: Successfully logged in")
                print(f"DEBUG: User: {root.registered_name}, Role: {root.registered_role}")

                # Ensure role matches DB value
                if root.registered_role.lower() != selected_role.lower():
                    print(f"DEBUG: Role mismatch - selected: {selected_role}, actual: {root.registered_role}")
                    login_error_label.config(text=f"Account is registered as {root.registered_role}, not {selected_role}")
                    return

                # Navigate to home page after short delay for UI updates
                schedule_navigation(show_home)
            else:
                login_error_label.config(text="Invalid username or password")

        except Exception as e:
            print(f"DEBUG: Login error: {str(e)}")
            login_error_label.config(text="Login failed - please try again")
            traceback.print_exc()

    button_frame = tk.Frame(form_frame, bg="white")
    button_frame.pack(pady=10, anchor="center")
    modern_button(button_frame, "Confirm", login_action, w=340, h=36, r=8)

    btn_frame = tk.Frame(form_frame, bg="#F5F8F6")
    btn_frame.pack(pady=8, anchor="w")
    # Use the top-level modern_button for a larger variant
    modern_button(btn_frame, "Login", login_action, w=320, h=36, r=8)
    # Allow pressing Enter to submit login for convenience/debugging
    try:
        root.unbind('<Return>')
    except Exception:
        pass
    try:
        root.bind('<Return>', lambda e: login_action())
    except Exception:
        pass
    show_get_started = get_show_get_started()
    if show_get_started:
        modern_button(btn_frame, "Back", show_get_started, w=140, h=32, r=7)
    else:
        modern_button(btn_frame, "Back", lambda: clear_frame(), w=140, h=32, r=7)


def show_sarima_prediction():
    """Admin-only Sarima Prediction page.

    This page allows an admin to add new commodities with historical price data,
    run SARIMA predictions, and update prices in the database.
    """
    # Security guard: only Admins
    if getattr(root, 'registered_role', None) != "Admin":
        messagebox.showerror("Access denied", "Sarima Prediction is available to Admin users only.")
        return

    clear_frame()
    top_left_back(show_admin)
    root.configure(bg="#F5F8F6")
    tk.Label(root, text="SARIMA Price Prediction", font=("Segoe UI", 24, "bold"), bg="#F5F8F6").pack(pady=12)
    tk.Label(root, text="Add a new commodity or select an existing one to predict future prices.", bg="#F5F8F6").pack()

    control_frame = tk.Frame(root, bg="#F5F8F6")
    control_frame.pack(pady=10)

    # Commodity details frame
    details_frame = tk.Frame(control_frame, bg="#F5F8F6")
    details_frame.grid(row=0, column=0, columnspan=2, pady=10)

    # Commodity selector or new commodity input
    tk.Label(details_frame, text="Commodity:", bg="#F5F8F6").grid(row=0, column=0, sticky="e", padx=6)
    from sarima import db
    commodities = db.list_commodities()
    commodity_names = [c.get('name') for c in commodities] if commodities else []
    
    # Add "New Commodity" option
    if commodity_names:
        commodity_names.insert(0, "-- New Commodity --")
    selected_var = tk.StringVar(value=commodity_names[0] if commodity_names else "")

    def on_commodity_selected(*args):
        if selected_var.get() == "-- New Commodity --":
            name_entry.config(state="normal")
            brand_entry.config(state="normal")
            category_entry.config(state="normal")
            name_entry.delete(0, tk.END)
            brand_entry.delete(0, tk.END)
            category_entry.delete(0, tk.END)
        else:
            # Fill in details of selected commodity
            commodity = next((c for c in commodities if c['name'] == selected_var.get()), None)
            if commodity:
                name_entry.config(state="disabled")
                brand_entry.config(state="normal")
                category_entry.config(state="normal")
                name_entry.delete(0, tk.END)
                name_entry.insert(0, commodity['name'])
                brand_entry.delete(0, tk.END)
                brand_entry.insert(0, commodity['brand'] or '')
                category_entry.delete(0, tk.END)
                category_entry.insert(0, commodity['category'] or '')
    
    commodity_menu = tk.OptionMenu(details_frame, selected_var, *commodity_names) if commodity_names else tk.Label(details_frame, text="No commodities", bg="#F5F8F6")
    commodity_menu.grid(row=0, column=1, sticky="w", padx=6)
    selected_var.trace('w', on_commodity_selected)

    # If a bulk import set a flag to auto-select a commodity, honor it here
    try:
        auto_name = getattr(root, '_auto_select_commodity_name', None)
        if auto_name and auto_name in commodity_names:
            # set the variable and trigger population of fields
            selected_var.set(auto_name)
            # remove the flag after consuming it
            try:
                delattr = getattr(root, '__dict__', None)
                if hasattr(root, '_auto_select_commodity_name'):
                    del root._auto_select_commodity_name
            except Exception:
                pass
    except Exception:
        pass

    # Commodity details entries
    tk.Label(details_frame, text="Name:", bg="#F5F8F6").grid(row=1, column=0, sticky="e", padx=6)
    name_entry = tk.Entry(details_frame, width=30)
    name_entry.grid(row=1, column=1, sticky="w", padx=6)

    tk.Label(details_frame, text="Brand:", bg="#F5F8F6").grid(row=2, column=0, sticky="e", padx=6)
    brand_entry = tk.Entry(details_frame, width=30)
    brand_entry.grid(row=2, column=1, sticky="w", padx=6)

    tk.Label(details_frame, text="Category:", bg="#F5F8F6").grid(row=3, column=0, sticky="e", padx=6)
    category_entry = tk.Entry(details_frame, width=30)
    category_entry.grid(row=3, column=1, sticky="w", padx=6)

    # Historical price data
    tk.Label(root, text="Historical Monthly Prices (most recent last, one price per line):", bg="#F5F8F6").pack(pady=(8,0))
    hist_text = tk.Text(root, width=72, height=8)
    hist_text.pack(pady=6)

    opts_frame = tk.Frame(root, bg="#F5F8F6")
    opts_frame.pack(pady=6)
    
    # SARIMA parameters
    tk.Label(opts_frame, text="Forecast Months:", bg="#F5F8F6").grid(row=0, column=0, padx=6)
    periods_entry = tk.Entry(opts_frame, width=6)
    periods_entry.insert(0, "12")
    periods_entry.grid(row=0, column=1, padx=6)

    # SARIMA model parameters
    params_frame = tk.Frame(opts_frame, bg="#F5F8F6")
    params_frame.grid(row=1, column=0, columnspan=4, pady=10)
    
    tk.Label(params_frame, text="SARIMA Parameters:", bg="#F5F8F6").grid(row=0, column=0, columnspan=6, pady=(0,5))
    
    tk.Label(params_frame, text="p:", bg="#F5F8F6").grid(row=1, column=0, padx=2)
    p_entry = tk.Entry(params_frame, width=3)
    p_entry.insert(0, "1")
    p_entry.grid(row=1, column=1, padx=2)
    
    tk.Label(params_frame, text="d:", bg="#F5F8F6").grid(row=1, column=2, padx=2)
    d_entry = tk.Entry(params_frame, width=3)
    d_entry.insert(0, "1")
    d_entry.grid(row=1, column=3, padx=2)
    
    tk.Label(params_frame, text="q:", bg="#F5F8F6").grid(row=1, column=4, padx=2)
    q_entry = tk.Entry(params_frame, width=3)
    q_entry.insert(0, "1")
    q_entry.grid(row=1, column=5, padx=2)
    
    tk.Label(params_frame, text="P:", bg="#F5F8F6").grid(row=2, column=0, padx=2)
    P_entry = tk.Entry(params_frame, width=3)
    P_entry.insert(0, "1")
    P_entry.grid(row=2, column=1, padx=2)
    
    tk.Label(params_frame, text="D:", bg="#F5F8F6").grid(row=2, column=2, padx=2)
    D_entry = tk.Entry(params_frame, width=3)
    D_entry.insert(0, "1")
    D_entry.grid(row=2, column=3, padx=2)
    
    tk.Label(params_frame, text="Q:", bg="#F5F8F6").grid(row=2, column=4, padx=2)
    Q_entry = tk.Entry(params_frame, width=3)
    Q_entry.insert(0, "1")
    Q_entry.grid(row=2, column=5, padx=2)
    
    tk.Label(params_frame, text="s:", bg="#F5F8F6").grid(row=2, column=6, padx=2)
    s_entry = tk.Entry(params_frame, width=3)
    s_entry.insert(0, "12")
    s_entry.grid(row=2, column=7, padx=2)

    # Buttons frame
    btn_frame = tk.Frame(root, bg="#F5F8F6")
    btn_frame.pack(pady=15)
    
    def load_sample():
        # Load example price history
        sample_prices = [
            10.99, 11.25, 11.50, 11.75, 12.00, 12.50, 
            12.75, 13.00, 13.50, 13.75, 14.00, 14.25,
            14.50, 14.75, 15.00, 15.25, 15.50, 15.75
        ]
        hist_text.delete('1.0', tk.END)
        hist_text.insert(tk.END, '\n'.join(str(p) for p in sample_prices))
    # Add action buttons
    modern_button(btn_frame, "Load Sample Data", load_sample, w=140, h=32, bg="#4CAF50")
    # Enter bulk commodities data page
    modern_button(btn_frame, "Enter Commodities Data", lambda: show_bulk_entry_page(), w=180, h=32, bg="#90A4AE")
    # Predict shows the forecast without updating the DB
    modern_button(btn_frame, "Predict", lambda: predict_price(), w=120, h=32, bg="#FFC107")
    modern_button(btn_frame, "Run SARIMA Prediction", run_sarima_prediction, w=160, h=32, bg="#2196F3")


def show_bulk_entry_page():
    """Page for bulk entering commodities in a spreadsheet-like table.

    Columns: Product Category, Commodity Name, Brand Names, Size, Price
    """
    clear_frame()
    top_left_back(show_sarima_prediction)
    root.configure(bg="#F5F8F6")
    tk.Label(root, text="Bulk Commodities Entry", font=("Segoe UI", 20, "bold"), bg="#F5F8F6").pack(pady=10)

    frame = tk.Frame(root, bg="#F5F8F6")
    frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=6)

    cols = ("category", "name", "brand", "size", "price")
    headings = ("Product Category", "Commodity Name", "Brand Names", "Size", "Price")

    tree_frame = tk.Frame(frame)
    tree_frame.pack(fill=tk.BOTH, expand=True)

    tree_scroll_y = tk.Scrollbar(tree_frame, orient=tk.VERTICAL)
    tree_scroll_x = tk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)

    tree = ttk.Treeview(tree_frame, columns=cols, show="headings", yscrollcommand=tree_scroll_y.set, xscrollcommand=tree_scroll_x.set)
    for c, h in zip(cols, headings):
        tree.heading(c, text=h)
        tree.column(c, width=140, anchor='w')

    tree_scroll_y.config(command=tree.yview)
    tree_scroll_x.config(command=tree.xview)
    tree_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
    tree_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
    tree.pack(fill=tk.BOTH, expand=True)

    # helper to add an empty row
    def add_row():
        tree.insert('', 'end', values=("", "", "", "", ""))

    def remove_selected():
        sel = tree.selection()
        for s in sel:
            tree.delete(s)

    # editing support: place an Entry over the cell on double-click
    edit_entry = None
    def on_double_click(event):
        nonlocal edit_entry
        region = tree.identify('region', event.x, event.y)
        if region != 'cell':
            return
        row_id = tree.identify_row(event.y)
        col = tree.identify_column(event.x)
        if not row_id or not col:
            return
        col_idx = int(col.replace('#', '')) - 1
        x, y, width, height = tree.bbox(row_id, col)
        value = tree.item(row_id)['values'][col_idx]

        edit_entry = tk.Entry(tree)
        edit_entry.insert(0, value)
        edit_entry.place(x=x, y=y, width=width, height=height)

        def save_edit(e=None):
            new_val = edit_entry.get()
            vals = list(tree.item(row_id)['values'])
            vals[col_idx] = new_val
            tree.item(row_id, values=vals)
            edit_entry.destroy()

        edit_entry.bind('<Return>', save_edit)
        edit_entry.bind('<FocusOut>', save_edit)
        edit_entry.focus_set()

    tree.bind('<Double-1>', on_double_click)

    # Actions
    actions = tk.Frame(root, bg="#F5F8F6")
    actions.pack(pady=8)
    # CSV import button
    def import_csv():
        path = filedialog.askopenfilename(title="Open CSV", filetypes=[("CSV files","*.csv"), ("All files","*.*")])
        if not path:
            return
        try:
            with open(path, newline='', encoding='utf-8') as fh:
                reader = csv.DictReader(fh)
                # Map CSV headers to our columns (case-insensitive)
                header_map = {}
                for h in reader.fieldnames or []:
                    key = h.strip().lower()
                    if key in ("product category", "category"):
                        header_map['category'] = h
                    elif key in ("commodity name", "name"):
                        header_map['name'] = h
                    elif key in ("brand names", "brand"):
                        header_map['brand'] = h
                    elif key in ("size", "size/weight"):
                        header_map['size'] = h
                    elif key in ("price", "prices"):
                        header_map['price'] = h

                # read rows
                count = 0
                for r in reader:
                    vals = [
                        r.get(header_map.get('category', ''), '') if header_map.get('category') else r.get('category', r.get('Product Category', '')),
                        r.get(header_map.get('name', ''), '') if header_map.get('name') else r.get('name', r.get('Commodity Name', '')),
                        r.get(header_map.get('brand', ''), '') if header_map.get('brand') else r.get('brand', r.get('Brand Names', '')),
                        r.get(header_map.get('size', ''), '') if header_map.get('size') else r.get('size', r.get('Size', '')),
                        r.get(header_map.get('price', ''), '') if header_map.get('price') else r.get('price', r.get('Price', ''))
                    ]
                    tree.insert('', 'end', values=tuple(vals))
                    count += 1
                messagebox.showinfo("Import CSV", f"Imported {count} rows from CSV")
        except Exception as e:
            messagebox.showerror("Import Error", f"Failed to import CSV: {e}")
    tk.Button(actions, text="Import CSV", command=import_csv, bg="#607D8B", fg="white").pack(side=tk.LEFT, padx=6)

    # Excel (.xlsx) import button
    def import_excel():
        path = filedialog.askopenfilename(title="Open Excel", filetypes=[("Excel files","*.xlsx;*.xls"), ("All files","*.*")])
        if not path:
            return
        try:
            # import pandas lazily to avoid hard dependency unless used
            try:
                import pandas as pd
            except Exception:
                messagebox.showerror("Dependency missing", "pandas/openpyxl are required to import Excel files. Please install using: python -m pip install pandas openpyxl")
                return

            df = pd.read_excel(path, engine='openpyxl')
            # normalize columns to lowercase map
            cols = {c.strip().lower(): c for c in df.columns}
            count = 0
            for _, row in df.iterrows():
                vals = [
                    row.get(cols.get('product category') or cols.get('category') or 'category', '') if cols else row.get('Category', ''),
                    row.get(cols.get('commodity name') or cols.get('name') or 'name', '') if cols else row.get('Name', ''),
                    row.get(cols.get('brand names') or cols.get('brand') or 'brand', '') if cols else row.get('Brand', ''),
                    row.get(cols.get('size') or 'size', '') if cols else row.get('Size', ''),
                    row.get(cols.get('price') or 'price', '') if cols else row.get('Price', '')
                ]
                tree.insert('', 'end', values=tuple(vals))
                count += 1
            messagebox.showinfo("Import Excel", f"Imported {count} rows from Excel")
        except Exception as e:
            messagebox.showerror("Import Error", f"Failed to import Excel file: {e}")

    tk.Button(actions, text="Import Excel", command=import_excel, bg="#3E7CB1", fg="white").pack(side=tk.LEFT, padx=6)
    tk.Button(actions, text="Add Row", command=add_row, bg="#4CAF50", fg="white").pack(side=tk.LEFT, padx=6)
    tk.Button(actions, text="Remove Selected", command=remove_selected, bg="#E53935", fg="white").pack(side=tk.LEFT, padx=6)

    # Auto-tune SARIMA option for threaded predictions
    auto_tune_var = tk.BooleanVar(value=False)
    try:
        cb = tk.Checkbutton(actions, text="Auto-tune SARIMA", variable=auto_tune_var, bg="#F5F8F6")
        cb.pack(side=tk.LEFT, padx=8)
    except Exception:
        pass

    def start_predict_bulk():
        # collect rows
        rows = []
        for iid in tree.get_children():
            vals = tree.item(iid)['values']
            # map raw values
            raw_price = vals[4] if len(vals) > 4 else ''
            # keep raw string for potential multiline series
            price_str = raw_price if raw_price is not None else ''
            # map to dict
            row = {
                'category': vals[0].strip() if len(vals) > 0 and vals[0] is not None else '',
                'name': vals[1].strip() if len(vals) > 1 and vals[1] is not None else '',
                'brand': vals[2].strip() if len(vals) > 2 and vals[2] is not None else '',
                'size': vals[3].strip() if len(vals) > 3 and vals[3] is not None else '',
                'price_raw': price_str
            }
            if row['name']:
                rows.append(row)

        if not rows:
            messagebox.showerror("Error", "No commodity rows to process")
            return

        try:
            from sarima import db
        except Exception:
            messagebox.showerror("Error", "Database module not available")
            return

        # Stats and lock for monitoring background tasks
        stats = {'imported': len(rows), 'auto_predicted': 0, 'inserted': 0, 'failed': []}
        stats_lock = threading.Lock()
        # Event used to signal cancellation from the UI to background threads
        cancel_event = threading.Event()

        # Helper to run prediction for a multiline series in background
        def predict_and_update(r, tune=False):
            try:
                series_text = r.get('price_raw', '')
                # parse series using module-level helper
                series = parse_series(series_text)
                predicted_price = None
                if cancel_event.is_set():
                    # honor cancellation request
                    with stats_lock:
                        stats['failed'].append(f"CANCELLED:{r.get('name')}")
                    return False

                if len(series) >= 12:
                    # If tune requested, try pmdarima.auto_arima first
                    if tune:
                        try:
                            import pmdarima as pm
                            # auto_arima with sensible limits
                            arima_model = pm.arima.auto_arima(series, seasonal=True, m=12, max_p=3, max_q=3, max_P=2, max_Q=2, max_d=2, max_D=1, error_action='ignore', suppress_warnings=True, stepwise=True)
                            order = arima_model.order
                            seasonal_order = arima_model.seasonal_order if hasattr(arima_model, 'seasonal_order') else (0,0,0,0)
                            # Fit using statsmodels for forecast
                            import pandas as pd
                            from statsmodels.tsa.statespace.sarimax import SARIMAX
                            try:
                                dates = pd.date_range(end=pd.Timestamp.now(), periods=len(series), freq='M')
                                ts = pd.Series(series, index=dates)
                                model = SARIMAX(ts, order=order, seasonal_order=seasonal_order, enforce_stationarity=False, enforce_invertibility=False)
                                res = model.fit(disp=False)
                                forecast = res.get_forecast(steps=1)
                                predicted_price = float(forecast.predicted_mean.iloc[-1])
                            except Exception as e:
                                print(f"Tuned background prediction failed for {r.get('name')}: {e}")
                                predicted_price = None
                        except Exception:
                            # pmdarima not available or failed: fall back to default SARIMA
                            tune = False
                    if not tune:
                        # Fit simple SARIMA using defaults (non-blocking)
                        try:
                            import pandas as pd
                            from statsmodels.tsa.statespace.sarimax import SARIMAX
                            dates = pd.date_range(end=pd.Timestamp.now(), periods=len(series), freq='M')
                            ts = pd.Series(series, index=dates)
                            model = SARIMAX(ts, order=(1,1,1), seasonal_order=(1,1,1,12), enforce_stationarity=False, enforce_invertibility=False)
                            res = model.fit(disp=False)
                            forecast = res.get_forecast(steps=1)
                            predicted_price = float(forecast.predicted_mean.iloc[-1])
                        except Exception as e:
                            # If cancellation occurred during heavy compute, record it as cancelled
                            if cancel_event.is_set():
                                with stats_lock:
                                    stats['failed'].append(f"CANCELLED:{r.get('name')}")
                                return False
                            print(f"Background prediction failed for {r.get('name')}: {e}")
                            predicted_price = None

                # Insert or update DB
                existing = next((c for c in db.list_commodities() if c.get('name') == r['name']), None)
                if existing:
                    if predicted_price is not None:
                        db.update_commodity(existing['id'], price=predicted_price)
                        with stats_lock:
                            stats['auto_predicted'] += 1
                    else:
                        # try to use the single-value price if provided
                        try:
                            p = float(r.get('price_raw'))
                            db.update_commodity(existing['id'], price=p)
                            with stats_lock:
                                stats['inserted'] += 1
                        except Exception:
                            with stats_lock:
                                stats['failed'].append(r.get('name'))
                else:
                    if predicted_price is not None:
                        db.add_commodity(name=r['name'], brand=r['brand'] or None, size=r['size'] or None, price=predicted_price, category=r['category'] or None)
                        with stats_lock:
                            stats['auto_predicted'] += 1
                    else:
                        try:
                            p = float(r.get('price_raw'))
                        except Exception:
                            p = 0.0
                        try:
                            db.add_commodity(name=r['name'], brand=r['brand'] or None, size=r['size'] or None, price=p, category=r['category'] or None)
                            with stats_lock:
                                stats['inserted'] += 1
                        except Exception:
                            with stats_lock:
                                stats['failed'].append(r.get('name'))
                return True
            except Exception as e:
                print(f"Bulk processing error for {r.get('name')}: {e}")
                with stats_lock:
                    stats['failed'].append(r.get('name'))
                return False

        # Insert into DB (create or update) so they are available in prediction page
        background_threads = []
        for r in rows:
            try:
                # If price_raw contains multiple lines, run prediction in background
                price_raw = r.get('price_raw') or ''
                if '\n' in str(price_raw) or (',' in str(price_raw) and '\n' not in str(price_raw)):
                    # spawn a thread to run prediction and update DB (pass tune flag)
                    t = threading.Thread(target=lambda rr=r: predict_and_update(rr, tune=auto_tune_var.get()), daemon=True)
                    t.start()
                    background_threads.append(t)
                else:
                    # simple insert/update using float price when possible
                    try:
                        val = float(price_raw) if price_raw not in (None, '') else None
                    except Exception:
                        val = None
                    existing = next((c for c in db.list_commodities() if c.get('name') == r['name']), None)
                    try:
                        if existing:
                            if val is not None:
                                db.update_commodity(existing['id'], price=val)
                                with stats_lock:
                                    stats['inserted'] += 1
                        else:
                            db.add_commodity(name=r['name'], brand=r['brand'] or None, size=r['size'] or None, price=val or 0.0, category=r['category'] or None)
                            with stats_lock:
                                stats['inserted'] += 1
                    except Exception as e:
                        print(f"Bulk insert error for {r['name']}: {e}")
                        with stats_lock:
                            stats['failed'].append(r.get('name'))
            except Exception as e:
                # continue processing others but note the error
                print(f"Bulk insert error for {r['name']}: {e}")

        # Set a flag so the Sarima prediction page can auto-select the first imported commodity
        try:
            if rows:
                # store the name so the prediction page can pre-select it
                root._auto_select_commodity_name = rows[0]['name']
        except Exception:
            pass

        # If background threads are present, show a progress dialog and monitor them
        if background_threads:
            progress_win = tk.Toplevel(root)
            progress_win.title("Processing Predictions")
            progress_win.geometry("420x120")
            progress_win.transient(root)
            try:
                progress_win.grab_set()
            except Exception:
                pass
            lbl = tk.Label(progress_win, text="Processing background predictions...", font=("Segoe UI", 11))
            lbl.pack(pady=12)
            status_lbl = tk.Label(progress_win, text="Starting...", font=("Segoe UI", 10))
            status_lbl.pack(pady=6)

            # Progress bar
            try:
                prog = ttk.Progressbar(progress_win, mode='indeterminate', length=300)
                prog.pack(pady=6)
                prog.start(50)
            except Exception:
                prog = None

            # Cancel button
            def on_cancel():
                cancel_event.set()
                status_lbl.config(text="Cancellation requested — waiting for running tasks to stop...")
                try:
                    cancel_btn.config(state=tk.DISABLED)
                except Exception:
                    pass

            cancel_btn = tk.Button(progress_win, text="Cancel", command=on_cancel, bg="#E53935", fg="white")
            cancel_btn.pack(pady=4)

            def check_threads():
                remaining = sum(1 for t in background_threads if t.is_alive())
                with stats_lock:
                    ap = stats.get('auto_predicted', 0)
                    ins = stats.get('inserted', 0)
                    failed = list(stats.get('failed', []))
                status_lbl.config(text=f"Remaining: {remaining} — Auto: {ap} — Inserted: {ins} — Failed: {len(failed)}")
                if remaining == 0:
                    try:
                        if prog:
                            prog.stop()
                        progress_win.destroy()
                    except Exception:
                        pass
                    # show completion summary
                    summary = f"Imported {stats.get('imported', 0)} rows.\nAuto-predicted: {ap}\nInserted (static): {ins}\nFailed: {len(failed)}"
                    if failed:
                        summary += f"\n\nFailed rows: {', '.join(failed[:10])}{'...' if len(failed)>10 else ''}"
                    messagebox.showinfo("Bulk Import Complete", summary)
                    schedule_navigation(show_sarima_prediction)
                else:
                    progress_win.after(500, check_threads)

            # start monitoring
            progress_win.after(200, check_threads)
        else:
            # No background threads; show immediate summary
            with stats_lock:
                ap = stats.get('auto_predicted', 0)
                ins = stats.get('inserted', 0)
                failed = list(stats.get('failed', []))
            summary = f"Imported {stats.get('imported', 0)} rows.\nAuto-predicted: {ap}\nInserted (static): {ins}\nFailed: {len(failed)}"
            if failed:
                summary += f"\n\nFailed rows: {', '.join(failed[:10])}{'...' if len(failed)>10 else ''}"
            messagebox.showinfo("Bulk Import", summary)
            schedule_navigation(show_sarima_prediction)

    tk.Button(actions, text="Start Predict", command=start_predict_bulk, bg="#2196F3", fg="white").pack(side=tk.LEFT, padx=6)
    tk.Button(actions, text="Back", command=lambda: schedule_navigation(show_sarima_prediction), bg="#9E9E9E", fg="white").pack(side=tk.LEFT, padx=6)

    def parse_series(text):
        """Parse price history into a list of floats."""
        import re
        raw = text.strip()
        if not raw:
            return []
        # split on newlines
        parts = [p.strip() for p in raw.split('\n')]
        vals = []
        for p in parts:
            try:
                vals.append(float(p))
            except Exception:
                # skip non-numeric
                pass
        return vals

    def run_sarima_prediction():
        """Run SARIMA prediction and update commodity price."""
        import pandas as pd
        import numpy as np
        import matplotlib.pyplot as plt
        from statsmodels.tsa.statespace.sarimax import SARIMAX
        from statsmodels.tsa.stattools import adfuller
        from statsmodels.tsa.seasonal import seasonal_decompose
        import warnings
        warnings.filterwarnings('ignore')

        # Validate inputs
        name = name_entry.get().strip()
        if not name:
            messagebox.showerror("Error", "Commodity name is required")
            return

        prices = parse_series(hist_text.get('1.0', tk.END))
        if len(prices) < 12:
            messagebox.showerror("Error", "Please provide at least 12 months of historical prices")
            return

        try:
            periods = int(periods_entry.get())
            if periods < 1:
                raise ValueError()
        except:
            messagebox.showerror("Error", "Forecast periods must be a positive integer")
            return

        # Use UI SARIMA parameters if provided, else auto-detect
        try:
            order = (
                int(p_entry.get()),
                int(d_entry.get()),
                int(q_entry.get())
            )
            seasonal_order = (
                int(P_entry.get()),
                int(D_entry.get()),
                int(Q_entry.get()),
                int(s_entry.get())
            )
        except:
            order = (1, 1, 1)
            seasonal_order = (1, 1, 1, 12)

        try:
            # Create time series data
            dates = pd.date_range(end=pd.Timestamp.now(), periods=len(prices), freq='M')
            ts = pd.Series(prices, index=dates)

            # Stationarity check and differencing
            def check_stationarity(ts):
                result = adfuller(ts.dropna())
                return result[1] <= 0.05

            d = order[1]
            ts_stationary = ts.copy()
            for i in range(d):
                if not check_stationarity(ts_stationary):
                    ts_stationary = ts_stationary.diff().dropna()

            # Seasonality detection (optional, can use UI value)
            s_period = seasonal_order[3]
            if s_period < 2:
                try:
                    decomp = seasonal_decompose(ts, model='additive', period=12)
                    s_period = 12
                except Exception:
                    s_period = 0

            # Fit SARIMA model
            model = SARIMAX(
                ts,
                order=order,
                seasonal_order=(seasonal_order[0], seasonal_order[1], seasonal_order[2], s_period),
                enforce_stationarity=False,
                enforce_invertibility=False
            )
            results = model.fit(disp=False)

            # Generate forecast
            forecast = results.get_forecast(steps=periods)
            predicted_prices = forecast.predicted_mean
            confidence_int = forecast.conf_int()

            # Update or create commodity
            brand = brand_entry.get().strip()
            category = category_entry.get().strip()
            predicted_price = float(predicted_prices.iloc[-1])  # Use last predicted price

            if selected_var.get() == "-- New Commodity --":
                # Create new commodity
                commodity_id = db.add_commodity(
                    name=name,
                    brand=brand or None,
                    size=None,
                    price=predicted_price,
                    category=category or None
                )
            else:
                # Update existing commodity
                commodity = next((c for c in commodities if c['name'] == selected_var.get()), None)
                if commodity:
                    db.update_commodity(
                        commodity['id'],
                        price=predicted_price
                    )

            # Show success and forecast
            result_text = f"Prediction successful!\n\n"
            result_text += f"Predicted prices for next {periods} months:\n"
            for i, (price, (lower, upper)) in enumerate(zip(predicted_prices, confidence_int.values)):
                result_text += f"Month {i+1}: ${price:.2f} (95% CI: ${lower:.2f} - ${upper:.2f})\n"

            messagebox.showinfo("Success", result_text)

            # Return to home page
            show_home()

        except Exception as e:
            messagebox.showerror("Error", f"Prediction failed: {str(e)}")
            return

            minv, maxv = min(combined), max(combined)
            span = maxv - minv if maxv != minv else 1.0
            left_pad, right_pad, top_pad, bottom_pad = 8, 8, 8, 8
            plot_area_w = plot_w - left_pad - right_pad
            plot_area_h = plot_h - top_pad - bottom_pad
            step_x = plot_area_w / (len(combined)-1)
            points = []
            for idx, val in enumerate(combined):
                x = left_pad + idx * step_x
                y = top_pad + (1 - (val - minv) / span) * plot_area_h
                points.append((x, y))
            # draw lines
            for i in range(len(points)-1):
                x1, y1 = points[i]
                x2, y2 = points[i+1]
                # forecasts (last `periods`) draw as dashed red
    def predict_price():
        """Run the SARIMA model on the provided series and show forecast without updating DB."""
        import pandas as pd
        import numpy as np
        from statsmodels.tsa.statespace.sarimax import SARIMAX
        import warnings
        warnings.filterwarnings('ignore')

        name = name_entry.get().strip()
        if not name:
            messagebox.showerror("Error", "Commodity name is required")
            return

        prices = parse_series(hist_text.get('1.0', tk.END))
        if len(prices) < 12:
            messagebox.showerror("Error", "Please provide at least 12 months of historical prices")
            return

        try:
            periods = int(periods_entry.get())
            if periods < 1:
                raise ValueError()
        except:
            messagebox.showerror("Error", "Forecast periods must be a positive integer")
            return

        try:
            order = (
                int(p_entry.get()),
                int(d_entry.get()),
                int(q_entry.get())
            )
            seasonal_order = (
                int(P_entry.get()),
                int(D_entry.get()),
                int(Q_entry.get()),
                int(s_entry.get())
            )
        except:
            order = (1, 1, 1)
            seasonal_order = (1, 1, 1, 12)

        try:
            dates = pd.date_range(end=pd.Timestamp.now(), periods=len(prices), freq='M')
            ts = pd.Series(prices, index=dates)

            # Fit SARIMA model
            model = SARIMAX(
                ts,
                order=order,
                seasonal_order=seasonal_order,
                enforce_stationarity=False,
                enforce_invertibility=False
            )
            results = model.fit(disp=False)

            forecast = results.get_forecast(steps=periods)
            predicted_prices = forecast.predicted_mean
            confidence_int = forecast.conf_int()

            result_text = f"Predicted prices for next {periods} months:\n"
            for i, (price, (lower, upper)) in enumerate(zip(predicted_prices, confidence_int.values)):
                result_text += f"Month {i+1}: ${price:.2f} (95% CI: ${lower:.2f} - ${upper:.2f})\n"

            messagebox.showinfo("Prediction", result_text)
        except Exception as e:
            messagebox.showerror("Error", f"Prediction failed: {e}")
            return
        
    # end of prediction handlers


def show_register():
    # Back button will be placed under Confirm button
    clear_frame()
    top_left_back()
    root.configure(bg="white")
    # (logo intentionally shown only on the Get Started page)
    tk.Label(root, text="Register Your Account", font=("Segoe UI", 28, "bold"), bg="white", fg="black").pack(pady=10, anchor="center")
    form_frame = tk.Frame(root, bg="#F5F8F6")
    form_frame.pack(pady=(40,2))
    form_frame.place(relx=0.5, rely=0.5, anchor="center")
    # Inline error label for register validation
    register_error_label = tk.Label(form_frame, text="", fg="red", bg=form_frame.cget('bg'), font=("Segoe UI", 9))
    register_error_label.pack(pady=(4,0))
    def square_entry(parent, show=None, is_password=False):
        frame = tk.Frame(parent, bg="white")
        canvas = tk.Canvas(frame, width=340, height=36, bg="white", highlightthickness=0)
        entry = tk.Entry(frame, bd=0, relief="flat", font=("Segoe UI", 12), show=show, bg="white", fg="black", highlightbackground="black", highlightcolor="black")
        def draw():
            canvas.delete("all")
            canvas.create_rectangle(2, 2, 326, 28, fill="white", outline="black", width=1)
        def on_enter(e):
            draw()
        def on_leave(e):
            draw()
        def on_focus_in(e):
            draw()
        def on_focus_out(e):
            draw()
        draw()
        canvas.pack(side=tk.LEFT)
        entry.place(x=18, y=8, width=280 if not is_password else 250, height=20)
        entry.bind("<Enter>", on_enter)
        entry.bind("<Leave>", on_leave)
        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)
        if is_password:
            # Draw eye icon (black)
            eye_canvas = tk.Canvas(frame, width=22, height=22, bg=frame['bg'], highlightthickness=0)
            def draw_eye(opened=True):
                eye_canvas.delete("all")
                # Eye outline (black)
                eye_canvas.create_oval(4, 8, 18, 16, outline="#111", width=2, fill=frame['bg'])
                # Iris (black)
                if opened:
                    eye_canvas.create_oval(10, 11, 14, 15, fill="#111", outline="")
                else:
                    eye_canvas.create_line(6, 18, 16, 8, fill="#111", width=2)
            show_pw = [show == None]
            def toggle_pw():
                show_pw[0] = not show_pw[0]
                entry.config(show="" if show_pw[0] else "*")
                draw_eye(show_pw[0])
            draw_eye(show_pw[0])
            eye_canvas.bind("<Button-1>", lambda e: toggle_pw())
            eye_canvas.place(x=270, y=5)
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
        # Make the field labels use the form background so the whole block is cohesive
        tk.Label(form_frame, text=label, font=label_font, anchor="center", width=16, justify="center", bg=form_frame.cget('bg'), fg="black").pack(anchor="center")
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
        elif label == "Address:":
            address_frame, address_entry = f, e
    # Horizontal Gender and Role selection
    select_frame = tk.Frame(form_frame, bg="#F5F8F6")
    select_frame.pack(pady=2)
    # Gender
    tk.Label(select_frame, text="Gender:", font=label_font, bg="#F5F8F6").pack(side=tk.LEFT, padx=(0,6))
    gender_var = tk.StringVar(value="Select")
    gender_menu = tk.OptionMenu(select_frame, gender_var, "Male", "Female", "Other")
    gender_menu.config(font=("Segoe UI", 9))
    gender_menu.pack(side=tk.LEFT, padx=(0,16))
    # Role
    tk.Label(select_frame, text="Role (Admin/Client)", font=label_font, bg="#F5F8F6").pack(side=tk.LEFT, padx=(0,6))
    role_var = tk.StringVar(value="Client")
    role_menu = tk.OptionMenu(select_frame, role_var, "Admin", "Client")
    role_menu.config(font=("Segoe UI", 9))
    role_menu.pack(side=tk.LEFT)
    tk.Label(form_frame, text="Password:", font=label_font, anchor="center", width=16, justify="center", bg="white").pack(anchor="center")
    pass_frame, password_entry = square_entry(form_frame, show="*", is_password=True)
    pass_frame.pack(pady=2, anchor="center")
    tk.Label(form_frame, text="Confirm Password:", font=label_font, anchor="center", width=16, justify="center", bg="white").pack(anchor="center")
    conf_frame, confirm_entry = square_entry(form_frame, show="*", is_password=True)
    conf_frame.pack(pady=2, anchor="center")
    def register_action():
        # Detailed debug logging to trace execution
        print("DEBUG: register_action starting")
        print(f"DEBUG: name: {bool(name_entry.get())}")
        print(f"DEBUG: username: {bool(username_entry.get())}")
        print(f"DEBUG: role: {role_var.get()}")
        # Relaxed validation: only check that all fields are filled
        register_error_label.config(text="")
        if not all([
            name_entry.get(), username_entry.get(), phone_entry.get(), email_entry.get(),
            age_entry.get(), gender_var.get(), address_entry.get(), password_entry.get(), confirm_entry.get()
        ]):
            register_error_label.config(text="Please fill in all fields.")
            return
        if password_entry.get() != confirm_entry.get():
            register_error_label.config(text="Passwords do not match.")
            return
        # Persist the new user into the DB if available; otherwise fall back to in-memory registration
        from sarima import db
        try:
            user_id = db.add_user(name_entry.get(), username_entry.get(), email_entry.get(), password_entry.get(), role_var.get())
        except Exception as e:
            # Likely an IntegrityError for duplicate username; show a friendly inline message
            try:
                import sqlite3
                if isinstance(e, sqlite3.IntegrityError):
                    register_error_label.config(text="Username already exists. Please choose a different username.")
                    return
            except Exception:
                pass
            # Generic fallback
            register_error_label.config(text=f"Could not register user: {e}")
            return

        # Store some session fields on root
        try:
            root.registered_name = name_entry.get()
            root.registered_username = username_entry.get()
            root.registered_phone = phone_entry.get()
            root.registered_email = email_entry.get()
            root.registered_age = age_entry.get()
            root.registered_gender = gender_var.get()
            root.registered_address = address_entry.get()
            root.registered_role = role_var.get()
        except Exception:
            pass

        messagebox.showinfo("Register", f"Registration successful!\nName: {name_entry.get()}\nPhone: {phone_entry.get()}\nEmail: {email_entry.get()}\nAge: {age_entry.get()}\nGender: {gender_var.get()}\nRole: {role_var.get()}\nAddress: {address_entry.get()}")
        if role_var.get() == "Admin":
            root.admin_registered = True
            root.admin_name = name_entry.get()
            root.admin_username = username_entry.get()
            root.admin_password = password_entry.get()
            # schedule navigation after the messagebox closes
            root.after(50, show_admin_account_confirmation)
        else:
            root.after(50, show_home)
    def modern_button(parent, text, command, row, col=0):
        w, h, r = 100, 22, 7
        btn_canvas = tk.Canvas(parent, width=w+3, height=h+6, bg="#F5F8F6", highlightthickness=0)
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
        bind_canvas_click(btn_canvas, command)
        btn_canvas.pack(pady=1)
        return btn_canvas

    btn_frame = tk.Frame(form_frame, bg="#F5F8F6")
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
        bind_canvas_click(btn_canvas, command)
        btn_canvas.pack(pady=4, anchor="center")
        return btn_canvas

    # Confirm button (big, visible, working)
    big_modern_button(btn_frame, "Confirm", register_action)
    # Allow pressing Enter to submit registration for convenience/debugging
    try:
        root.unbind('<Return>')
    except Exception:
        pass
    try:
        root.bind('<Return>', lambda e: register_action())
    except Exception:
        pass
    show_get_started = get_show_get_started()
    if show_get_started:
        big_modern_button(btn_frame, "Back", show_get_started)
    else:
        big_modern_button(btn_frame, "Back", lambda: clear_frame())


def show_sarima_prediction():
    """Display SARIMA prediction page with parameter input and forecast results."""
    clear_frame()
    top_left_back()
    
    # Main container
    main_frame = tk.Frame(root, bg="white")
    main_frame.pack(fill=tk.BOTH, expand=True)
    
    # Header
    header_frame = tk.Frame(main_frame, bg="#1976d2", height=60)
    header_frame.pack(fill=tk.X)
    header_frame.pack_propagate(False)
    
    tk.Label(header_frame, text="SARIMA Forecasting", font=("Segoe UI", 20, "bold"), 
             bg="#1976d2", fg="white").pack(pady=12)
    
    # Content frame with scrolling
    canvas = tk.Canvas(main_frame, bg="white", highlightthickness=0)
    scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="white")
    
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    # Parameters Section
    params_frame = tk.LabelFrame(scrollable_frame, text="Model Parameters", 
                                  font=("Segoe UI", 12, "bold"), bg="white", padx=12, pady=10)
    params_frame.pack(padx=12, pady=10, fill=tk.X)
    
    # SARIMA (p,d,q)x(P,D,Q,s) parameters
    params_info_frame = tk.Frame(params_frame, bg="white")
    params_info_frame.pack(fill=tk.X, pady=8)
    
    tk.Label(params_info_frame, text="ARIMA (p, d, q):", font=("Segoe UI", 10, "bold"), bg="white").pack(anchor="w")
    
    arima_frame = tk.Frame(params_frame, bg="white")
    arima_frame.pack(fill=tk.X, pady=4)
    
    tk.Label(arima_frame, text="p:", bg="white").pack(side=tk.LEFT, padx=4)
    p_var = tk.IntVar(value=1)
    tk.Spinbox(arima_frame, from_=0, to=5, textvariable=p_var, width=5).pack(side=tk.LEFT, padx=2)
    
    tk.Label(arima_frame, text="d:", bg="white").pack(side=tk.LEFT, padx=4)
    d_var = tk.IntVar(value=1)
    tk.Spinbox(arima_frame, from_=0, to=5, textvariable=d_var, width=5).pack(side=tk.LEFT, padx=2)
    
    tk.Label(arima_frame, text="q:", bg="white").pack(side=tk.LEFT, padx=4)
    q_var = tk.IntVar(value=1)
    tk.Spinbox(arima_frame, from_=0, to=5, textvariable=q_var, width=5).pack(side=tk.LEFT, padx=2)
    
    # Seasonal parameters
    tk.Label(params_info_frame, text="Seasonal (P, D, Q, s):", font=("Segoe UI", 10, "bold"), bg="white").pack(anchor="w", pady=(8, 0))
    
    seasonal_frame = tk.Frame(params_frame, bg="white")
    seasonal_frame.pack(fill=tk.X, pady=4)
    
    tk.Label(seasonal_frame, text="P:", bg="white").pack(side=tk.LEFT, padx=4)
    P_var = tk.IntVar(value=1)
    tk.Spinbox(seasonal_frame, from_=0, to=5, textvariable=P_var, width=5).pack(side=tk.LEFT, padx=2)
    
    tk.Label(seasonal_frame, text="D:", bg="white").pack(side=tk.LEFT, padx=4)
    D_var = tk.IntVar(value=1)
    tk.Spinbox(seasonal_frame, from_=0, to=5, textvariable=D_var, width=5).pack(side=tk.LEFT, padx=2)
    
    tk.Label(seasonal_frame, text="Q:", bg="white").pack(side=tk.LEFT, padx=4)
    Q_var = tk.IntVar(value=1)
    tk.Spinbox(seasonal_frame, from_=0, to=5, textvariable=Q_var, width=5).pack(side=tk.LEFT, padx=2)
    
    tk.Label(seasonal_frame, text="s:", bg="white").pack(side=tk.LEFT, padx=4)
    s_var = tk.IntVar(value=12)
    tk.Spinbox(seasonal_frame, from_=1, to=52, textvariable=s_var, width=5).pack(side=tk.LEFT, padx=2)
    
    # Forecast period
    forecast_frame = tk.Frame(params_frame, bg="white")
    forecast_frame.pack(fill=tk.X, pady=8)
    
    tk.Label(forecast_frame, text="Forecast Steps:", font=("Segoe UI", 10, "bold"), bg="white").pack(anchor="w")
    
    steps_frame = tk.Frame(params_frame, bg="white")
    steps_frame.pack(fill=tk.X, pady=4)
    
    steps_var = tk.IntVar(value=12)
    tk.Label(steps_frame, text="Periods ahead:", bg="white").pack(side=tk.LEFT, padx=4)
    tk.Spinbox(steps_frame, from_=1, to=120, textvariable=steps_var, width=5).pack(side=tk.LEFT, padx=2)
    
    # Options
    options_frame = tk.LabelFrame(scrollable_frame, text="Forecast Options", 
                                   font=("Segoe UI", 12, "bold"), bg="white", padx=12, pady=10)
    options_frame.pack(padx=12, pady=10, fill=tk.X)
    
    auto_tune_var = tk.BooleanVar(value=False)
    tk.Checkbutton(options_frame, text="Auto-tune parameters (uses pmdarima)", 
                   variable=auto_tune_var, bg="white", font=("Segoe UI", 10)).pack(anchor="w", pady=4)
    
    include_ci_var = tk.BooleanVar(value=True)
    tk.Checkbutton(options_frame, text="Include confidence intervals (95%)", 
                   variable=include_ci_var, bg="white", font=("Segoe UI", 10)).pack(anchor="w", pady=4)
    
    # Results Section (initially empty)
    results_frame = tk.LabelFrame(scrollable_frame, text="Forecast Results", 
                                   font=("Segoe UI", 12, "bold"), bg="white", padx=12, pady=10)
    results_frame.pack(padx=12, pady=10, fill=tk.BOTH, expand=True)
    
    results_text = tk.Text(results_frame, height=10, width=60, bg="#F5F8F6", 
                           font=("Courier New", 9), wrap=tk.WORD)
    results_text.pack(fill=tk.BOTH, expand=True)
    
    # Model info label
    info_label = tk.Label(results_frame, text="", font=("Segoe UI", 9), 
                         bg="white", fg="#666", justify=tk.LEFT)
    info_label.pack(anchor="w", pady=4)
    
    # Action buttons
    button_frame = tk.Frame(scrollable_frame, bg="white")
    button_frame.pack(pady=10, fill=tk.X)
    
    def run_forecast():
        """Execute SARIMA forecast with given parameters."""
        results_text.config(state=tk.NORMAL)
        results_text.delete("1.0", tk.END)
        
        try:
            import numpy as np
            from statsmodels.tsa.statespace.sarimax import SARIMAX
            
            # Use loaded data if available, otherwise use sample data
            if hasattr(root, 'loaded_forecast_data') and root.loaded_forecast_data:
                prices = root.loaded_forecast_data['prices']
                data = np.array(prices, dtype=float)
                data_source = "Loaded from user data"
            else:
                # Generate sample time series data for demonstration
                np.random.seed(42)
                trend = np.linspace(100, 150, 120)
                seasonal = 20 * np.sin(np.linspace(0, 12*2*np.pi/120, 120))
                noise = np.random.normal(0, 5, 120)
                data = trend + seasonal + noise
                data_source = "Sample data (no user data loaded)"
            
            results_text.insert(tk.END, "⏳ Fitting SARIMA model...\n\n")
            root.update()
            
            # Fit SARIMA model
            try:
                order = (p_var.get(), d_var.get(), q_var.get())
                seasonal_order = (P_var.get(), D_var.get(), Q_var.get(), s_var.get())
                
                model = SARIMAX(data, order=order, seasonal_order=seasonal_order)
                fitted_model = model.fit(disp=False)
                
                # Generate forecast
                forecast_steps = steps_var.get()
                forecast_result = fitted_model.get_forecast(steps=forecast_steps)
                forecast_vals = forecast_result.predicted_mean
                
                # Display results
                results_text.delete("1.0", tk.END)
                results_text.insert(tk.END, f"{'✓ SARIMA Model Fitted Successfully'}\n")
                results_text.insert(tk.END, f"{'='*50}\n\n")
                
                results_text.insert(tk.END, f"Data Source: {data_source}\n")
                results_text.insert(tk.END, f"Data Points: {len(data)}\n\n")
                
                results_text.insert(tk.END, f"Model Parameters:\n")
                results_text.insert(tk.END, f"  ARIMA: {order}\n")
                results_text.insert(tk.END, f"  Seasonal: {seasonal_order}\n\n")
                
                results_text.insert(tk.END, f"Model Statistics:\n")
                results_text.insert(tk.END, f"  AIC: {fitted_model.aic:.2f}\n")
                results_text.insert(tk.END, f"  BIC: {fitted_model.bic:.2f}\n\n")
                
                results_text.insert(tk.END, f"{'Forecast Results (Next ' + str(forecast_steps) + ' periods)'}\n")
                results_text.insert(tk.END, f"{'='*50}\n")
                
                for i, val in enumerate(forecast_vals, 1):
                    results_text.insert(tk.END, f"  Period {i:3d}: {val:10.2f}\n")
                
                if include_ci_var.get():
                    conf_int = forecast_result.conf_int()
                    results_text.insert(tk.END, f"\n{'95% Confidence Intervals'}\n")
                    results_text.insert(tk.END, f"{'='*50}\n")
                    for i, (lower, upper) in enumerate(conf_int.values, 1):
                        results_text.insert(tk.END, f"  Period {i:3d}: [{lower:8.2f}, {upper:8.2f}]\n")
                
                info_label.config(text="✓ Forecast completed successfully")
                
            except Exception as e:
                results_text.insert(tk.END, f"Error fitting model: {str(e)}\n\n")
                results_text.insert(tk.END, f"Try different parameters or check data format.")
                info_label.config(text=f"✗ Error: {str(e)}", fg="red")
        
        except ImportError as e:
            results_text.insert(tk.END, f"Missing required package: {str(e)}\n\n")
            results_text.insert(tk.END, f"Install with: pip install statsmodels numpy")
            info_label.config(text="Missing dependencies", fg="red")
        
        results_text.config(state=tk.DISABLED)
    
    def clear_results():
        """Clear the results display."""
        results_text.config(state=tk.NORMAL)
        results_text.delete("1.0", tk.END)
        results_text.config(state=tk.DISABLED)
        info_label.config(text="")
    
    def export_results():
        """Export forecast results to admin commodity form."""
        try:
            # Check if we have loaded data
            if not hasattr(root, 'loaded_forecast_data') or not root.loaded_forecast_data:
                messagebox.showwarning("Export", "No data loaded. Please load commodity data first using 'Load Data' button.")
                return
            
            # Extract commodity info from loaded data
            prices = root.loaded_forecast_data.get('prices', [])
            if not prices:
                messagebox.showwarning("Export", "No price data available to export.")
                return
            
            # Create export dialog
            export_win = tk.Toplevel(root)
            export_win.title("Export to Commodity")
            export_win.geometry("420x350")
            export_win.transient(root)
            export_win.configure(bg="#F5F8F6")
            
            tk.Label(export_win, text="Add Commodity to Database", font=("Segoe UI", 12, "bold"), bg="#F5F8F6").pack(pady=10)
            
            # Form fields
            tk.Label(export_win, text="Commodity Name:", bg="#F5F8F6", font=("Segoe UI", 10)).pack(anchor="w", padx=16, pady=(8, 2))
            name_entry = tk.Entry(export_win, width=40, font=("Segoe UI", 10))
            name_entry.pack(pady=4, padx=16, fill=tk.X)
            
            tk.Label(export_win, text="Brand:", bg="#F5F8F6", font=("Segoe UI", 10)).pack(anchor="w", padx=16, pady=(8, 2))
            brand_entry = tk.Entry(export_win, width=40, font=("Segoe UI", 10))
            brand_entry.pack(pady=4, padx=16, fill=tk.X)
            
            tk.Label(export_win, text="Product Category:", bg="#F5F8F6", font=("Segoe UI", 10)).pack(anchor="w", padx=16, pady=(8, 2))
            category_entry = tk.Entry(export_win, width=40, font=("Segoe UI", 10))
            category_entry.pack(pady=4, padx=16, fill=tk.X)
            
            tk.Label(export_win, text="Size/Weight:", bg="#F5F8F6", font=("Segoe UI", 10)).pack(anchor="w", padx=16, pady=(8, 2))
            size_entry = tk.Entry(export_win, width=40, font=("Segoe UI", 10))
            size_entry.pack(pady=4, padx=16, fill=tk.X)
            
            tk.Label(export_win, text="Price (Initial):", bg="#F5F8F6", font=("Segoe UI", 10)).pack(anchor="w", padx=16, pady=(8, 2))
            price_entry = tk.Entry(export_win, width=40, font=("Segoe UI", 10))
            price_entry.insert(0, f"{prices[0]:.2f}" if prices else "0.00")
            price_entry.pack(pady=4, padx=16, fill=tk.X)
            
            # Status label
            status_label = tk.Label(export_win, text="", bg="#F5F8F6", font=("Segoe UI", 9))
            status_label.pack(pady=(8, 0))
            
            def save_commodity():
                """Save commodity to database."""
                try:
                    name = name_entry.get().strip()
                    brand = brand_entry.get().strip()
                    category = category_entry.get().strip()
                    size = size_entry.get().strip()
                    price_str = price_entry.get().strip()
                    
                    if not name:
                        status_label.config(text="❌ Commodity name is required.", fg="red")
                        return
                    
                    try:
                        price = float(price_str) if price_str else 0.0
                    except ValueError:
                        status_label.config(text="❌ Price must be a valid number.", fg="red")
                        return
                    
                    from sarima import db
                    db.add_commodity(name, brand, size, price, category)
                    
                    status_label.config(text="✓ Commodity added to database!", fg="green")
                    export_win.after(1500, export_win.destroy)
                    messagebox.showinfo("Success", f"Commodity '{name}' added with price ₦{price:.2f}")
                
                except Exception as e:
                    status_label.config(text=f"❌ Error: {str(e)[:40]}", fg="red")
            
            # Buttons
            button_frame = tk.Frame(export_win, bg="#F5F8F6")
            button_frame.pack(pady=12, fill=tk.X, padx=16)
            
            tk.Button(button_frame, text="Save Commodity", command=save_commodity, bg="#4CAF50", fg="white", width=15).pack(side=tk.LEFT, padx=4)
            tk.Button(button_frame, text="Cancel", command=export_win.destroy, bg="#9E9E9E", fg="white", width=15).pack(side=tk.LEFT, padx=4)
            
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export: {str(e)}")
    
    # Global variable to store loaded data
    if not hasattr(root, 'loaded_forecast_data'):
        root.loaded_forecast_data = None
    
    def show_data_loader_modal():
        """Open modal window for loading commodity price data."""
        modal = tk.Toplevel(root)
        modal.title("Load Commodity Data")
        modal.geometry("900x550")
        modal.resizable(True, True)
        
        # Make modal transient and focus on it
        modal.transient(root)
        modal.grab_set()
        
        # Header
        header_frame = tk.Frame(modal, bg="#1976d2", height=50)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="Load Commodity Data", font=("Segoe UI", 14, "bold"), 
                 bg="#1976d2", fg="white").pack(pady=10)
        
        # Instructions
        instr_frame = tk.Frame(modal, bg="white")
        instr_frame.pack(fill=tk.X, padx=10, pady=8)
        
        instr_label = tk.Label(instr_frame, 
            text="Enter commodity data: Date, Name, Category, Brand, Size/Weight, Establishment, Price\nUse sample data or upload file, then click Confirm.",
            font=("Segoe UI", 9), bg="white", justify=tk.LEFT, wraplength=700)
        instr_label.pack(anchor="w")
        
        # Data table frame
        table_frame = tk.LabelFrame(modal, text="Commodity Data", font=("Segoe UI", 10, "bold"), 
                                    bg="white", padx=10, pady=10)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)
        
        # Treeview for spreadsheet-like entry
        tree_frame = tk.Frame(table_frame, bg="white")
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        tree_scroll = ttk.Scrollbar(tree_frame)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        data_tree = ttk.Treeview(tree_frame, columns=("Date", "Name", "Category", "Brand", "Size", "Establishment", "Price"), 
                                 height=12, yscrollcommand=tree_scroll.set)
        tree_scroll.config(command=data_tree.yview)
        
        data_tree.column("#0", width=0, stretch=tk.NO)
        data_tree.column("Date", anchor=tk.W, width=100)
        data_tree.column("Name", anchor=tk.W, width=110)
        data_tree.column("Category", anchor=tk.W, width=100)
        data_tree.column("Brand", anchor=tk.W, width=90)
        data_tree.column("Size", anchor=tk.W, width=80)
        data_tree.column("Establishment", anchor=tk.W, width=100)
        data_tree.column("Price", anchor=tk.CENTER, width=70)
        
        data_tree.heading("#0", text="", anchor=tk.W)
        data_tree.heading("Date", text="Date (YYYY-MM-DD)", anchor=tk.W)
        data_tree.heading("Name", text="Commodity Name", anchor=tk.W)
        data_tree.heading("Category", text="Category", anchor=tk.W)
        data_tree.heading("Brand", text="Brand", anchor=tk.W)
        data_tree.heading("Size", text="Size/Weight", anchor=tk.W)
        data_tree.heading("Establishment", text="Establishment", anchor=tk.W)
        data_tree.heading("Price", text="Price", anchor=tk.CENTER)
        
        data_tree.pack(fill=tk.BOTH, expand=True)
        
        # Button row for data manipulation
        button_row = tk.Frame(table_frame, bg="white")
        button_row.pack(fill=tk.X, pady=(8, 0))
        
        def add_row():
            """Add empty row to tree."""
            data_tree.insert("", "end", values=("", "", "", "", "", "", ""))
        
        def remove_selected():
            """Remove selected rows."""
            for item in data_tree.selection():
                data_tree.delete(item)
        
        def load_sample_data():
            """Load sample commodity data."""
            data_tree.delete(*data_tree.get_children())
            sample_dates = [f"2024-{i:02d}-01" for i in range(1, 13)]
            sample_names = ["Wilkins", "Wilkins", "Coca-Cola", "Coca-Cola", "Fanta", "Fanta", "Sprite", "Sprite", "Heineken", "Heineken", "Guinness", "Guinness"]
            sample_categories = ["Bottled Water", "Bottled Water", "Soft Drink", "Soft Drink", "Soft Drink", "Soft Drink", "Soft Drink", "Soft Drink", "Beer", "Beer", "Stout", "Stout"]
            sample_brands = ["Wilkins", "Wilkins", "Coca-Cola", "Coca-Cola", "Fanta", "Fanta", "Sprite", "Sprite", "Heineken", "Heineken", "Guinness", "Guinness"]
            sample_sizes = ["1L", "1L", "500ml", "500ml", "330ml", "330ml", "330ml", "330ml", "500ml", "500ml", "330ml", "330ml"]
            sample_establishments = ["Manila Market", "Quezon City Market", "Cebu Store", "Davao Market", "Iloilo Store", "Manila Market", "Quezon City Market", "Cebu Store", "Davao Market", "Iloilo Store", "Manila Market", "Quezon City Market"]
            sample_prices = [100 + i*5 + (i%3)*2 for i in range(len(sample_dates))]
            
            for date, name, category, brand, size, establishment, price in zip(sample_dates, sample_names, sample_categories, sample_brands, sample_sizes, sample_establishments, sample_prices):
                data_tree.insert("", "end", values=(date, name, category, brand, size, establishment, f"{price:.2f}"))
        
        def upload_file():
            """Open file browser to select and load CSV file."""
            file_path = filedialog.askopenfilename(
                title="Select CSV File",
                filetypes=[("CSV files", "*.csv"), ("Excel files", "*.xlsx"), ("All files", "*.*")],
                initialdir="."
            )
            
            if not file_path:
                return
            
            try:
                import csv
                import openpyxl
                
                data_tree.delete(*data_tree.get_children())
                record_count = 0
                
                # Handle CSV files
                if file_path.endswith('.csv'):
                    with open(file_path, 'r', encoding='utf-8') as csvfile:
                        reader = csv.reader(csvfile)
                        # Skip header if present
                        for i, row in enumerate(reader):
                            if i == 0 and row[0].lower() in ['date', 'commodity', 'name']:
                                continue  # Skip header row
                            
                            if len(row) >= 7:
                                try:
                                    date_str = row[0].strip()
                                    name = row[1].strip()
                                    category = row[2].strip()
                                    brand = row[3].strip()
                                    size = row[4].strip()
                                    establishment = row[5].strip()
                                    price = float(row[6].strip())
                                    data_tree.insert("", "end", values=(date_str, name, category, brand, size, establishment, f"{price:.2f}"))
                                    record_count += 1
                                except (ValueError, IndexError):
                                    pass
                
                # Handle Excel files
                elif file_path.endswith(('.xlsx', '.xls')):
                    wb = openpyxl.load_workbook(file_path)
                    ws = wb.active
                    
                    for i, row in enumerate(ws.iter_rows(values_only=True)):
                        if i == 0:
                            continue  # Skip header row
                        
                        if row and len(row) >= 7:
                            try:
                                date_str = str(row[0]).strip()
                                name = str(row[1]).strip()
                                category = str(row[2]).strip()
                                brand = str(row[3]).strip()
                                size = str(row[4]).strip()
                                establishment = str(row[5]).strip()
                                price = float(str(row[6]).strip())
                                data_tree.insert("", "end", values=(date_str, name, category, brand, size, establishment, f"{price:.2f}"))
                                record_count += 1
                            except (ValueError, TypeError):
                                pass
                
                if record_count > 0:
                    messagebox.showinfo("Success", f"Loaded {record_count} commodity records from file.")
                else:
                    messagebox.showwarning("No Data", "No valid records found in file.")
            
            except Exception as e:
                messagebox.showerror("File Error", f"Failed to load file: {str(e)}")
        
        tk.Button(button_row, text="Add Row", command=add_row, 
                 bg="#2196F3", fg="white", width=12).pack(side=tk.LEFT, padx=4, pady=4)
        tk.Button(button_row, text="Remove Selected", command=remove_selected, 
                 bg="#f44336", fg="white", width=12).pack(side=tk.LEFT, padx=4, pady=4)
        tk.Button(button_row, text="Sample Data", command=load_sample_data, 
                 bg="#FF9800", fg="white", width=12).pack(side=tk.LEFT, padx=4, pady=4)
        tk.Button(button_row, text="Upload File", command=upload_file, 
                 bg="#9C27B0", fg="white", width=12).pack(side=tk.LEFT, padx=4, pady=4)
        
        # Action buttons
        action_frame = tk.Frame(modal, bg="white")
        action_frame.pack(fill=tk.X, padx=10, pady=(8, 12))
        
        def confirm_and_close():
            """Extract data and apply to forecast."""
            rows = data_tree.get_children()
            if not rows:
                messagebox.showwarning("No Data", "Please add at least one data point.")
                return
            
            # Extract data into lists
            dates = []
            names = []
            categories = []
            brands = []
            sizes = []
            establishments = []
            prices = []
            try:
                for item in rows:
                    values = data_tree.item(item, 'values')
                    date_str = values[0]
                    name_str = values[1]
                    category_str = values[2]
                    brand_str = values[3]
                    size_str = values[4]
                    establishment_str = values[5]
                    price_str = values[6]
                    
                    if date_str and name_str and price_str:
                        dates.append(date_str)
                        names.append(name_str)
                        categories.append(category_str)
                        brands.append(brand_str)
                        sizes.append(size_str)
                        establishments.append(establishment_str)
                        prices.append(float(price_str))
                
                if not prices:
                    messagebox.showwarning("Invalid Data", "Could not parse any valid price data.")
                    return
                
                # Store loaded data in root for Run Forecast to use
                root.loaded_forecast_data = {
                    'dates': dates,
                    'names': names,
                    'categories': categories,
                    'brands': brands,
                    'sizes': sizes,
                    'establishments': establishments,
                    'prices': prices
                }
                
                messagebox.showinfo("Success", f"Loaded {len(prices)} commodity records.\nReady to forecast!")
                modal.destroy()
            
            except ValueError as e:
                messagebox.showerror("Data Error", f"Invalid data format: {str(e)}")
        
        tk.Button(action_frame, text="Confirm", command=confirm_and_close, 
                 bg="#4CAF50", fg="white", width=15).pack(side=tk.LEFT, padx=4, pady=4)
        tk.Button(action_frame, text="Cancel", command=modal.destroy, 
                 bg="#9E9E9E", fg="white", width=15).pack(side=tk.LEFT, padx=4, pady=4)
    
    # Button styling helpers
    tk.Button(button_frame, text="Load Data", command=show_data_loader_modal, 
              bg="#FF5722", fg="white", width=15).pack(side=tk.LEFT, padx=4)
    tk.Button(button_frame, text="Run Forecast", command=run_forecast, 
              bg="#4CAF50", fg="white", width=15).pack(side=tk.LEFT, padx=4)
    tk.Button(button_frame, text="Clear Results", command=clear_results, 
              bg="#FFC107", fg="black", width=15).pack(side=tk.LEFT, padx=4)
    tk.Button(button_frame, text="Export", command=export_results, 
              bg="#2196F3", fg="white", width=15).pack(side=tk.LEFT, padx=4)
    tk.Button(button_frame, text="Back", command=show_home, 
              bg="#9E9E9E", fg="white", width=15).pack(side=tk.LEFT, padx=4)

