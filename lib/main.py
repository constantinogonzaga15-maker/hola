import tkinter as tk
from tkinter import messagebox, PhotoImage
import os
from PIL import Image, ImageTk
from .app_components import EntryField, ModernButton, Validator, Security

class HOLAAApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("HOLAA Application")
        self.root.geometry("800x600")
        self.root.configure(bg="white")
        
        # Initialize storage
        self.commodities = []
        self.admin_password_hash = Security.hash_password("commodity123")
        
        # Start the application
        self.show_get_started()
    
    def clear_frame(self):
        """Clear all widgets from the main window."""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def load_logo(self):
        """Attempt to load and display the logo."""
        # Search both module-local and project-root assets directories
        base_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.abspath(os.path.join(base_dir, os.pardir))
        candidates = [os.path.join(base_dir, "assets"), os.path.join(project_root, "assets")]
        for assets_dir in candidates:
            for ext in [".jpg", ".png", ".gif"]:
                # support filenames like holaa_logo, logo, etc.
                for name in ["holaa_logo", "logo", "app_logo"]:
                    logo_path = os.path.join(assets_dir, f"{name}{ext}")
                    if os.path.exists(logo_path):
                        try:
                            if ext == ".jpg":
                                img = Image.open(logo_path)
                                img.thumbnail((240, 240), Image.LANCZOS)
                                photo = ImageTk.PhotoImage(img)
                            else:
                                photo = PhotoImage(file=logo_path)
                            logo_widget = tk.Label(self.root, image=photo, bg="#f2f4f7")
                            logo_widget.image = photo  # Keep a reference
                            logo_widget.pack(pady=(12, 6))
                            return True
                        except Exception as e:
                            print(f"Failed to load logo: {e}")
        return False
    
    def show_get_started(self):
        """Display the initial welcome screen."""
        self.clear_frame()
        # ensure logo is loaded at top
        self.load_logo()

        # Overall background
        self.root.configure(bg="#f2f4f7")

        # Container for the two card panels
        container = tk.Frame(self.root, bg="#f2f4f7")
        container.place(relx=0.5, rely=0.55, anchor="center")

        card_width = 340
        card_height = 520

        def make_card(parent, title, subtitle, primary_text, primary_cmd):
            card = tk.Frame(parent, bg="white", bd=0, highlightthickness=0)
            card.configure(width=card_width, height=card_height)
            # use a canvas to draw a rounded-rectangle-like background shadow
            canvas = tk.Canvas(card, width=card_width, height=card_height, bg="#f2f4f7", highlightthickness=0)
            canvas.place(x=0, y=0)
            # rounded rectangle background
            radius = 18
            x0, y0, x1, y1 = 8, 8, card_width-8, card_height-8
            canvas.create_rectangle(x0, y0, x1, y1, fill="#ffffff", outline="#e6e9ee", width=1, smooth=True)

            inner = tk.Frame(card, bg="white")
            inner.place(relx=0.5, rely=0.06, anchor="n")

            # Title
            tk.Label(inner, text=title, font=("Segoe UI", 20, "bold"), bg="white").pack(pady=(18,2))
            tk.Label(inner, text=subtitle, font=("Segoe UI", 10), bg="white", fg="#666666", wraplength=card_width-40, justify="center").pack(pady=(0,12))

            # Real entry fields using EntryField for consistent styling
            fields_frame = tk.Frame(inner, bg="white")
            fields_frame.pack(pady=6)

            entries = {}
            if primary_text.lower().startswith("login") or title.lower().startswith("log"):
                # Email
                f_email = tk.Frame(fields_frame, bg="#fafafa")
                f_email.pack(pady=8, padx=12, fill="x")
                _, email_entry = EntryField.create(f_email)
                email_entry.configure(font=("Segoe UI", 11))
                email_entry.insert(0, "")
                entries['email'] = email_entry

                # Password
                f_pass = tk.Frame(fields_frame, bg="#fafafa")
                f_pass.pack(pady=8, padx=12, fill="x")
                _, pass_entry = EntryField.create(f_pass, is_password=True)
                pass_entry.configure(font=("Segoe UI", 11))
                entries['password'] = pass_entry
            else:
                # Register card minimal fields
                f_name = tk.Frame(fields_frame, bg="#fafafa")
                f_name.pack(pady=6, padx=12, fill="x")
                _, name_entry = EntryField.create(f_name)
                name_entry.configure(font=("Segoe UI", 11))
                entries['name'] = name_entry

                f_email = tk.Frame(fields_frame, bg="#fafafa")
                f_email.pack(pady=6, padx=12, fill="x")
                _, email_entry = EntryField.create(f_email)
                email_entry.configure(font=("Segoe UI", 11))
                entries['email'] = email_entry

                f_pass = tk.Frame(fields_frame, bg="#fafafa")
                f_pass.pack(pady=6, padx=12, fill="x")
                _, pass_entry = EntryField.create(f_pass, is_password=True)
                pass_entry.configure(font=("Segoe UI", 11))
                entries['password'] = pass_entry

                f_conf = tk.Frame(fields_frame, bg="#fafafa")
                f_conf.pack(pady=6, padx=12, fill="x")
                _, conf_entry = EntryField.create(f_conf, is_password=True)
                conf_entry.configure(font=("Segoe UI", 11))
                entries['confirm'] = conf_entry

            # Primary button
            btn_frame = tk.Frame(inner, bg="white")
            btn_frame.pack(pady=18)
            style_btn = ModernButton.create(btn_frame, primary_text, primary_cmd)
            # match design green color
            normal_bg = "#2ecc71"
            hover_bg = "#28b463"
            try:
                style_btn.config(bg=normal_bg, activebackground=hover_bg)
            except Exception:
                pass
            style_btn.pack(ipadx=30, ipady=6)

            # hover effects
            def _on_enter(e):
                try:
                    e.widget.config(bg=hover_bg)
                except Exception:
                    pass

            def _on_leave(e):
                try:
                    e.widget.config(bg=normal_bg)
                except Exception:
                    pass

            style_btn.bind("<Enter>", _on_enter)
            style_btn.bind("<Leave>", _on_leave)

            # Secondary link
            tk.Label(inner, text="Or Continue With Account", font=("Segoe UI", 9), bg="white", fg="#777777").pack(pady=(18,8))
            social = tk.Frame(inner, bg="white")
            social.pack()
            for label in ["f", "G", ""]:
                circle = tk.Label(social, text=label, bg="#ffffff", bd=1, relief="solid", width=4, height=2)
                circle.pack(side="left", padx=6)
                # simple hover for social icons
                circle.bind("<Enter>", lambda e, w=circle: w.config(bg="#f0f8f3"))
                circle.bind("<Leave>", lambda e, w=circle: w.config(bg="#ffffff"))

            return card

        # Left: Login card
        left_card = make_card(container, "Log in", "Enter your email and password to securely access your account and manage your services.", "Login", self.show_login)
        left_card.grid(row=0, column=0, padx=(0,24))

        # Right: Create account card
        right_card = make_card(container, "Create Account", "Create a new account to get started and enjoy seamless access to our features.", "Create Account", self.show_register)
        right_card.grid(row=0, column=1)

        # small slide-in animation for the container
        start_rely = 0.9
        target_rely = 0.55
        step = 0.03

        def animate(rely):
            if rely <= target_rely:
                container.place_configure(relx=0.5, rely=target_rely, anchor="center")
                return
            container.place_configure(relx=0.5, rely=rely, anchor="center")
            self.root.after(12, lambda: animate(rely - step))

        container.place_configure(relx=0.5, rely=start_rely, anchor="center")
        self.root.after(80, lambda: animate(start_rely))

        # Back arrows (small decorative)
        left_back = tk.Label(left_card, text="←", bg="white", fg="#333333", font=("Segoe UI", 12))
        left_back.place(x=10, y=10)
        right_back = tk.Label(right_card, text="←", bg="white", fg="#333333", font=("Segoe UI", 12))
        right_back.place(x=10, y=10)

        # ensure root background reset on exit functions
        def restore_bg():
            self.root.configure(bg="white")
        # keep existing navigation buttons behavior unchanged
    
    def show_login(self):
        """Display the login screen."""
        self.clear_frame()
        
        tk.Label(self.root, text="Log in Your Account",
                font=("Segoe UI", 28, "bold"),
                bg="white", fg="black").pack(pady=20)
        
        form_frame = tk.Frame(self.root, bg="white")
        form_frame.pack(pady=20)
        
        # Create entry fields
        name_frame, name_entry = EntryField.create(form_frame)
        username_frame, username_entry = EntryField.create(form_frame)
        password_frame, password_entry = EntryField.create(form_frame, is_password=True)
        
        name_frame.pack(pady=10)
        username_frame.pack(pady=10)
        password_frame.pack(pady=10)
        
        # Role selection
        role_var = tk.StringVar(value="Client")
        role_frame = tk.Frame(form_frame, bg="white")
        role_frame.pack(pady=10)
        
        tk.Label(role_frame, text="Role:",
                font=("Segoe UI", 11),
                bg="white").pack(side=tk.LEFT, padx=5)
        
        tk.OptionMenu(role_frame, role_var, "Admin", "Client").pack(side=tk.LEFT)
        
        def login():
            if not all([name_entry.get(), username_entry.get(), password_entry.get()]):
                messagebox.showerror("Error", "Please fill in all fields")
                return
                
            if role_var.get() == "Admin":
                if Security.verify_password(password_entry.get(), self.admin_password_hash):
                    self.show_admin()
                else:
                    messagebox.showerror("Error", "Invalid admin credentials")
            else:
                self.show_home()
        
        # Buttons
        ModernButton.create(form_frame, "Login", login).pack(pady=10)
        ModernButton.create(form_frame, "Back", self.show_get_started).pack(pady=5)
    
    def show_register(self):
        """Display the registration screen."""
        self.clear_frame()
        
        tk.Label(self.root, text="Register Your Account",
                font=("Segoe UI", 28, "bold"),
                bg="white", fg="black").pack(pady=20)
        
        form_frame = tk.Frame(self.root, bg="white")
        form_frame.pack(pady=20)
        
        # Create entry fields
        fields = {}
        for label in ["Name", "Username", "Phone Number", "Email", "Age", "Address"]:
            frame = tk.Frame(form_frame, bg="white")
            frame.pack(pady=5)
            tk.Label(frame, text=f"{label}:", font=("Segoe UI", 11),
                    bg="white", width=15, anchor="e").pack(side=tk.LEFT, padx=5)
            entry_frame, entry = EntryField.create(frame, width=30)
            entry_frame.pack(side=tk.LEFT)
            fields[label.lower().replace(" ", "_")] = entry
        
        # Gender and Role selection
        select_frame = tk.Frame(form_frame, bg="white")
        select_frame.pack(pady=10)
        
        # Gender
        gender_frame = tk.Frame(select_frame, bg="white")
        gender_frame.pack(side=tk.LEFT, padx=20)
        tk.Label(gender_frame, text="Gender:", font=("Segoe UI", 11),
                bg="white").pack(side=tk.LEFT, padx=5)
        gender_var = tk.StringVar(value="Select")
        tk.OptionMenu(gender_frame, gender_var, "Male", "Female", "Other").pack(side=tk.LEFT)
        
        # Role
        role_frame = tk.Frame(select_frame, bg="white")
        role_frame.pack(side=tk.LEFT, padx=20)
        tk.Label(role_frame, text="Role:", font=("Segoe UI", 11),
                bg="white").pack(side=tk.LEFT, padx=5)
        role_var = tk.StringVar(value="Client")
        tk.OptionMenu(role_frame, role_var, "Admin", "Client").pack(side=tk.LEFT)
        
        # Password fields
        pass_frame = tk.Frame(form_frame, bg="white")
        pass_frame.pack(pady=5)
        tk.Label(pass_frame, text="Password:", font=("Segoe UI", 11),
                bg="white", width=15, anchor="e").pack(side=tk.LEFT, padx=5)
        password_frame, password_entry = EntryField.create(pass_frame, is_password=True)
        password_frame.pack(side=tk.LEFT)
        
        conf_frame = tk.Frame(form_frame, bg="white")
        conf_frame.pack(pady=5)
        tk.Label(conf_frame, text="Confirm Password:", font=("Segoe UI", 11),
                bg="white", width=15, anchor="e").pack(side=tk.LEFT, padx=5)
        confirm_frame, confirm_entry = EntryField.create(conf_frame, is_password=True)
        confirm_frame.pack(side=tk.LEFT)
        
        def register():
            # Validate all fields
            if not all(entry.get() for entry in fields.values()):
                messagebox.showerror("Error", "Please fill in all fields")
                return
            
            if not Validator.email(fields['email'].get()):
                messagebox.showerror("Error", "Please enter a valid email address")
                return
                
            if not Validator.phone(fields['phone_number'].get()):
                messagebox.showerror("Error", "Please enter a valid phone number")
                return
                
            if not Validator.age(fields['age'].get()):
                messagebox.showerror("Error", "Please enter a valid age")
                return
                
            if password_entry.get() != confirm_entry.get():
                messagebox.showerror("Error", "Passwords do not match")
                return
                
            valid, msg = Validator.password(password_entry.get())
            if not valid:
                messagebox.showerror("Error", msg)
                return
            
            # Store user data
            self.current_user = {
                'name': fields['name'].get(),
                'username': fields['username'].get(),
                'phone': fields['phone_number'].get(),
                'email': fields['email'].get(),
                'age': fields['age'].get(),
                'gender': gender_var.get(),
                'address': fields['address'].get(),
                'role': role_var.get(),
                'password_hash': Security.hash_password(password_entry.get())
            }
            
            messagebox.showinfo("Success", "Registration successful!")
            
            if role_var.get() == "Admin":
                self.show_admin_confirmation()
            else:
                self.show_home()
        
        # Buttons
        button_frame = tk.Frame(form_frame, bg="white")
        button_frame.pack(pady=20)
        ModernButton.create(button_frame, "Register", register).pack(pady=10)
        ModernButton.create(button_frame, "Back", self.show_get_started).pack()

    def show_admin_confirmation(self):
        """Display admin account confirmation screen."""
        self.clear_frame()
        
        tk.Label(self.root, text="Admin Account Confirmation",
                font=("Segoe UI", 22, "bold"),
                bg="white", fg="black").pack(pady=20)
        
        form_frame = tk.Frame(self.root, bg="white")
        form_frame.pack(pady=20)
        
        tk.Label(form_frame, text="Email:", font=("Segoe UI", 11),
                bg="white").pack(pady=5)
        _, email_entry = EntryField.create(form_frame)
        
        tk.Label(form_frame, text="Admin Password:", font=("Segoe UI", 11),
                bg="white").pack(pady=5)
        _, password_entry = EntryField.create(form_frame, is_password=True)
        
        def confirm():
            if not Validator.email(email_entry.get()):
                messagebox.showerror("Error", "Please enter a valid email address")
                return
                
            if Security.verify_password(password_entry.get(), self.admin_password_hash):
                self.show_admin()
            else:
                messagebox.showerror("Error", "Incorrect admin password")
        
        ModernButton.create(form_frame, "Confirm", confirm).pack(pady=10)
        ModernButton.create(form_frame, "Back", self.show_register).pack()

    def show_admin(self):
        """Display admin dashboard."""
        self.clear_frame()
        
        tk.Label(self.root, text="Admin Dashboard",
                font=("Segoe UI", 28, "bold"),
                bg="white", fg="black").pack(pady=20)
        
        # Commodity management
        table_frame = tk.Frame(self.root, bg="white")
        table_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        # Add commodity form
        form_frame = tk.Frame(table_frame, bg="white")
        form_frame.pack(fill=tk.X, pady=10)
        
        fields = {}
        for label in ["Name", "Brand", "Size/Weight", "Price"]:
            frame = tk.Frame(form_frame, bg="white")
            frame.pack(side=tk.LEFT, padx=10)
            tk.Label(frame, text=label, font=("Segoe UI", 10),
                    bg="white").pack()
            _, entry = EntryField.create(frame, width=15)
            fields[label.lower().replace("/", "_")] = entry
        
        def add_commodity():
            if not all(entry.get() for entry in fields.values()):
                messagebox.showerror("Error", "Please fill in all fields")
                return
            
            self.commodities.append({
                'name': fields['name'].get(),
                'brand': fields['brand'].get(),
                'size': fields['size_weight'].get(),
                'price': fields['price'].get()
            })
            
            for entry in fields.values():
                entry.delete(0, tk.END)
            
            self.update_commodity_table(table_frame)
        
        ModernButton.create(form_frame, "Add", add_commodity).pack(side=tk.LEFT, padx=10)
        
        # Create initial table
        self.update_commodity_table(table_frame)
        
        # Navigation buttons
        nav_frame = tk.Frame(self.root, bg="white")
        nav_frame.pack(pady=20)
        ModernButton.create(nav_frame, "Back to Home", self.show_home).pack(side=tk.LEFT, padx=10)
        ModernButton.create(nav_frame, "Logout", self.show_get_started).pack(side=tk.LEFT, padx=10)

    def update_commodity_table(self, parent):
        """Update the commodity table display."""
        # Remove existing table if any
        for widget in parent.winfo_children():
            if isinstance(widget, tk.Frame) and widget.winfo_name() == "table":
                widget.destroy()
        
        # Create new table
        table = tk.Frame(parent, name="table", bg="white")
        table.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Headers
        headers = ["Name", "Brand", "Size/Weight", "Price", "Actions"]
        for col, header in enumerate(headers):
            tk.Label(table, text=header, font=("Segoe UI", 11, "bold"),
                    bg="#e3f2fd", width=15).grid(row=0, column=col, padx=2, pady=2)
        
        # Data rows
        for row, item in enumerate(self.commodities, start=1):
            tk.Label(table, text=item['name'], bg="white").grid(row=row, column=0, padx=2, pady=2)
            tk.Label(table, text=item['brand'], bg="white").grid(row=row, column=1, padx=2, pady=2)
            tk.Label(table, text=item['size'], bg="white").grid(row=row, column=2, padx=2, pady=2)
            tk.Label(table, text=item['price'], bg="white").grid(row=row, column=3, padx=2, pady=2)
            
            action_frame = tk.Frame(table, bg="white")
            action_frame.grid(row=row, column=4, padx=2, pady=2)
            
            def make_remove_callback(index):
                return lambda: self.remove_commodity(index, parent)
            
            ModernButton.create(action_frame, "Remove",
                              make_remove_callback(row-1),
                              width=8, height=1).pack(side=tk.LEFT, padx=2)

    def remove_commodity(self, index, parent):
        """Remove a commodity from the list."""
        if messagebox.askyesno("Confirm", "Are you sure you want to remove this item?"):
            self.commodities.pop(index)
            self.update_commodity_table(parent)

    def show_home(self):
        """Display the main home screen."""
        self.clear_frame()
        
        # Header
        header_frame = tk.Frame(self.root, bg="white")
        header_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(header_frame, text="Search for Commodities",
                font=("Segoe UI", 24, "bold"),
                bg="white", fg="black").pack(side=tk.LEFT, padx=20)
        
        # User info button
        def show_user_info():
            if hasattr(self, 'current_user'):
                info = f"Name: {self.current_user['name']}\n"
                info += f"Email: {self.current_user['email']}\n"
                info += f"Role: {self.current_user['role']}"
                messagebox.showinfo("User Information", info)
            else:
                messagebox.showinfo("User Information", "No user information available")
        
        ModernButton.create(header_frame, "Profile", show_user_info,
                          width=10, height=1).pack(side=tk.RIGHT, padx=20)
        
        # Search
        search_frame = tk.Frame(self.root, bg="white")
        search_frame.pack(fill=tk.X, pady=20, padx=20)
        
        tk.Label(search_frame, text="Search:", font=("Segoe UI", 11),
                bg="white").pack(side=tk.LEFT, padx=5)
        
        search_entry = tk.Entry(search_frame, font=("Segoe UI", 11), width=40)
        search_entry.pack(side=tk.LEFT, padx=5)
        
        def search():
            query = search_entry.get().lower()
            results = [c for c in self.commodities 
                      if query in c['name'].lower() or query in c['brand'].lower()]
            self.update_search_results(results)
        
        ModernButton.create(search_frame, "Search", search,
                          width=10, height=1).pack(side=tk.LEFT, padx=5)
        
        # Results area
        self.results_frame = tk.Frame(self.root, bg="white")
        self.results_frame.pack(fill=tk.BOTH, expand=True, pady=10, padx=20)
        
        # Initial results
        self.update_search_results(self.commodities)
        
        # Navigation
        nav_frame = tk.Frame(self.root, bg="white")
        nav_frame.pack(fill=tk.X, pady=10)
        
        if hasattr(self, 'current_user') and self.current_user['role'] == "Admin":
            ModernButton.create(nav_frame, "Admin Dashboard", self.show_admin,
                              width=15, height=1).pack(side=tk.LEFT, padx=20)
        
        ModernButton.create(nav_frame, "Logout", self.show_get_started,
                          width=10, height=1).pack(side=tk.RIGHT, padx=20)

    def update_search_results(self, results):
        """Update the search results display."""
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        
        if not results:
            tk.Label(self.results_frame, text="No results found",
                    font=("Segoe UI", 12), bg="white").pack(pady=20)
            return
        
        # Create headers
        headers = ["Name", "Brand", "Size/Weight", "Price"]
        header_frame = tk.Frame(self.results_frame, bg="#e3f2fd")
        header_frame.pack(fill=tk.X, pady=(0, 2))
        
        for header in headers:
            tk.Label(header_frame, text=header, font=("Segoe UI", 11, "bold"),
                    bg="#e3f2fd", width=15).pack(side=tk.LEFT, padx=2, pady=5)
        
        # Create scrollable results
        canvas = tk.Canvas(self.results_frame, bg="white")
        scrollbar = tk.Scrollbar(self.results_frame, orient="vertical",
                               command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="white")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Add results
        for item in results:
            row = tk.Frame(scrollable_frame, bg="white")
            row.pack(fill=tk.X, pady=1)
            
            tk.Label(row, text=item['name'], bg="white", width=15).pack(side=tk.LEFT, padx=2)
            tk.Label(row, text=item['brand'], bg="white", width=15).pack(side=tk.LEFT, padx=2)
            tk.Label(row, text=item['size'], bg="white", width=15).pack(side=tk.LEFT, padx=2)
            tk.Label(row, text=item['price'], bg="white", width=15).pack(side=tk.LEFT, padx=2)
        
        # Pack the scrollable area
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def run(self):
        """Start the application main loop."""
        self.root.mainloop()

if __name__ == "__main__":
    app = HOLAAApp()
    app.run()