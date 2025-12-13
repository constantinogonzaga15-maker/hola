"""
Profile page UI for user information updates.
"""
import tkinter as tk
from tkinter import messagebox
import app_globals
from lib.ui.theme import COLORS, TYPOGRAPHY, SPACING
from lib.ui.advanced_widgets import ModernProgressBar
from lib.db import update_user_profile, set_user_password, verify_user

def show_profile_page(user_data):
    """Display the user profile page."""
    profile_window = tk.Toplevel(app_globals.root if getattr(app_globals, 'root', None) is not None else None)
    profile_window.title("User Profile")
    profile_window.geometry("400x500")
    profile_window.configure(bg=COLORS['background']['paper'])

    # Header
    header = tk.Frame(profile_window, bg=COLORS['primary']['main'])
    header.pack(fill=tk.X, padx=0, pady=0)
    
    title = tk.Label(
        header,
        text="Profile Settings",
        font=TYPOGRAPHY['h5'],
        fg=COLORS['background']['paper'],
        bg=COLORS['primary']['main']
    )
    title.pack(pady=SPACING['md'])

    # Content
    content = tk.Frame(profile_window, bg=COLORS['background']['paper'])
    content.pack(fill=tk.BOTH, expand=True, padx=SPACING['lg'], pady=SPACING['md'])

    # Profile Form
    name_label = tk.Label(
        content,
        text="Full Name",
        font=TYPOGRAPHY['body1'],
        fg=COLORS['text']['primary'],
        bg=COLORS['background']['paper']
    )
    name_label.pack(anchor=tk.W, pady=(SPACING['md'], SPACING['xs']))

    name_entry = tk.Entry(
        content,
        font=TYPOGRAPHY['body1'],
        bg=COLORS['background']['default']
    )
    name_entry.insert(0, user_data.get('name', ''))
    name_entry.pack(fill=tk.X)

    email_label = tk.Label(
        content,
        text="Email",
        font=TYPOGRAPHY['body1'],
        fg=COLORS['text']['primary'],
        bg=COLORS['background']['paper']
    )
    email_label.pack(anchor=tk.W, pady=(SPACING['md'], SPACING['xs']))

    email_entry = tk.Entry(
        content,
        font=TYPOGRAPHY['body1'],
        bg=COLORS['background']['default']
    )
    email_entry.insert(0, user_data.get('email', ''))
    email_entry.pack(fill=tk.X)

    # Password Change Section
    pw_frame = tk.LabelFrame(
        content,
        text="Change Password",
        font=TYPOGRAPHY['body1'],
        fg=COLORS['text']['primary'],
        bg=COLORS['background']['paper']
    )
    pw_frame.pack(fill=tk.X, pady=SPACING['md'])

    current_pw_label = tk.Label(
        pw_frame,
        text="Current Password",
        font=TYPOGRAPHY['body1'],
        fg=COLORS['text']['primary'],
        bg=COLORS['background']['paper']
    )
    current_pw_label.pack(anchor=tk.W, pady=(SPACING['sm'], 0))

    current_pw_entry = tk.Entry(pw_frame, show="*", font=TYPOGRAPHY['body1'])
    current_pw_entry.pack(fill=tk.X, padx=SPACING['sm'])

    new_pw_label = tk.Label(
        pw_frame,
        text="New Password",
        font=TYPOGRAPHY['body1'],
        fg=COLORS['text']['primary'],
        bg=COLORS['background']['paper']
    )
    new_pw_label.pack(anchor=tk.W, pady=(SPACING['sm'], 0))

    new_pw_entry = tk.Entry(pw_frame, show="*", font=TYPOGRAPHY['body1'])
    new_pw_entry.pack(fill=tk.X, padx=SPACING['sm'])

    confirm_pw_label = tk.Label(
        pw_frame,
        text="Confirm New Password",
        font=TYPOGRAPHY['body1'],
        fg=COLORS['text']['primary'],
        bg=COLORS['background']['paper']
    )
    confirm_pw_label.pack(anchor=tk.W, pady=(SPACING['sm'], 0))

    confirm_pw_entry = tk.Entry(pw_frame, show="*", font=TYPOGRAPHY['body1'])
    confirm_pw_entry.pack(fill=tk.X, padx=SPACING['sm'])

    # Progress indicator
    progress = ModernProgressBar(content, width=360)
    progress.pack(pady=SPACING['md'])
    progress.set_value(0)

    def save_profile():
        """Save profile changes."""
        progress.set_value(20)
        
        # Validate inputs
        new_name = name_entry.get().strip()
        new_email = email_entry.get().strip()
        current_pw = current_pw_entry.get()
        new_pw = new_pw_entry.get()
        confirm_pw = confirm_pw_entry.get()

        if not new_name or not new_email:
            messagebox.showerror("Error", "Name and email are required")
            progress.set_value(0)
            return

        progress.set_value(40)

        # Update profile info
        try:
            update_user_profile(user_data['id'], {
                'name': new_name,
                'email': new_email
            })
            progress.set_value(60)

            # Handle password change if requested
            if current_pw and new_pw:
                if new_pw != confirm_pw:
                    messagebox.showerror("Error", "New passwords do not match")
                    progress.set_value(0)
                    return

                # Verify current password
                if not verify_user(user_data['email'], current_pw):
                    messagebox.showerror("Error", "Current password is incorrect")
                    progress.set_value(0)
                    return

                # Update password
                set_user_password(user_data['id'], new_pw)
                progress.set_value(80)

            progress.set_value(100)
            messagebox.showinfo("Success", "Profile updated successfully")
            profile_window.destroy()

        except Exception as e:
            messagebox.showerror("Error", f"Failed to update profile: {str(e)}")
            progress.set_value(0)

    # Save button
    save_btn = tk.Button(
        content,
        text="Save Changes",
        font=TYPOGRAPHY['button'],
        fg=COLORS['background']['paper'],
        bg=COLORS['primary']['main'],
        activebackground=COLORS['primary']['dark'],
        activeforeground=COLORS['background']['paper'],
        cursor="hand2",
        command=save_profile
    )
    save_btn.pack(pady=SPACING['lg'])

    # Cancel button
    cancel_btn = tk.Button(
        content,
        text="Cancel",
        font=TYPOGRAPHY['button'],
        fg=COLORS['text']['primary'],
        bg=COLORS['background']['paper'],
        activebackground=COLORS['grey'][200],
        cursor="hand2",
        command=profile_window.destroy
    )
    cancel_btn.pack()