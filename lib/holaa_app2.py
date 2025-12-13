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
                    logo_widget.image = photo  # Keep reference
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
                        logo_widget.image = photo  # Keep reference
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

        # Button frame
        button_frame = tk.Frame(self.root, bg="white")
        button_frame.place(relx=0.5, rely=0.55, anchor="center")
        
        # Create modern rectangle buttons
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

    def show_login(self):
        """Display the login screen."""
        self.clear_frame()
        
        # Title
        tk.Label(self.root, text="Log in Your Account", 
                font=("Segoe UI", 28, "bold"), 
                bg="white", fg="black").pack(pady=20)
        
        # Form frame
        form_frame = tk.Frame(self.root, bg="white")
        form_frame.pack(pady=2)
        form_frame.place(relx=0.5, rely=0.5, anchor="center")
        
        # Entry fields
        label_font = ("Segoe UI", 11)
        entries = {}
        
        for label, is_password in [
            ("Name:", False),
            ("Username:", False),
            ("Password:", True)
        ]:
            tk.Label(form_frame, text=label, font=label_font, 
                    anchor="center", width=16, justify="center",
                    bg="white", fg="black").pack(anchor="center")
                    
            f, e = self.square_entry(form_frame, is_password=is_password)
            f.pack(pady=2, anchor="center")
            entries[label.replace(":", "")] = e
            
        # Role selection
        tk.Label(form_frame, text="Role (Admin/Client)", 
                font=label_font, anchor="center", width=16,
                justify="center", bg="white").pack(anchor="center")
                
        role_var = tk.StringVar(value="Client")
        role_menu = tk.OptionMenu(form_frame, role_var, "Admin", "Client")
        role_menu.config(font=("Segoe UI", 9))
        role_menu.pack(pady=2, anchor="center")
        
        def login_action():
            if not entries["Name"].get():
                messagebox.showerror("Error", "Please enter your name.")
            elif not entries["Username"].get():
                messagebox.showerror("Error", "Please enter your username.")
            elif not entries["Password"].get():
                messagebox.showerror("Error", "Please enter your password.")
            elif role_var.get() == "Admin":
                # Route to admin confirmation
                self.registered_name = entries["Name"].get()
                self.registered_username = entries["Username"].get()
                self.registered_role = "Admin"
                self.show_admin_account_confirmation()
            else:
                # Regular user login
                self.registered_name = entries["Name"].get()
                self.registered_username = entries["Username"].get()
                self.registered_role = "Client"
                messagebox.showinfo("Login", f"Login successful!\nName: {entries['Name'].get()}")
                self.show_home()
                
        # Button frame
        btn_frame = tk.Frame(form_frame, bg="#F1F7F5")
        btn_frame.pack(pady=8, anchor="center")
        
        # Login and Back buttons
        self.modern_button(btn_frame, "Login", login_action)
        self.modern_button(btn_frame, "Back", self.show_get_started)
        
    def show_home(self):
        """Display the home screen."""
        self.clear_frame()
        
        # Menu icon
        def open_menu(event=None):
            menu_win = tk.Toplevel(self.root)
            menu_win.title("Menu")
            menu_win.geometry("200x120")
            menu_win.configure(bg="#F1F5F4")
            
            tk.Label(menu_win, text="Menu", font=("Segoe UI", 14, "bold"), 
                    bg="#EFF4F2").pack(pady=8)
            
            def open_settings():
                messagebox.showinfo("Settings", "Settings page (to be implemented)")
                
            tk.Button(menu_win, text="Settings", command=open_settings,
                     bg="#1976d2", fg="white", font=("Segoe UI", 11, "bold"),
                     width=18).pack(pady=6)
                     
            tk.Button(menu_win, text="Close", command=menu_win.destroy,
                     bg="#cccccc", font=("Segoe UI", 10),
                     width=18).pack(pady=2)

        menu_btn = tk.Canvas(self.root, width=40, height=40,
                           highlightthickness=0, bg=self.root['bg'])
        menu_btn.place(x=350, y=10)
        
        for i in range(3):
            menu_btn.create_rectangle(10, 10 + i*8, 30, 16 + i*8, fill="#111", outline="")
            
        menu_btn.bind("<Button-1>", open_menu)

        # Account button
        def show_account(event=None):
            username = self.registered_username
            if username:
                messagebox.showinfo("Account Info", f"Username: {username}")
            else:
                messagebox.showinfo("Account Info", "No account registered.")
                
        account_btn = tk.Canvas(self.root, width=40, height=40,
                              highlightthickness=0, bg=self.root['bg'])
        account_btn.place(x=10, y=10)
        account_btn.create_oval(5, 5, 35, 35, fill="#F0F4F2", outline="")
        account_btn.create_text(20, 20, text="A", font=("Arial", 16, "bold"), fill="white")
        account_btn.bind("<Button-1>", show_account)

        # Main content
        tk.Label(self.root, text="Search for Commodities",
                font=("Segoe UI", 32, "bold"), fg="black",
                bg="white").pack(pady=20)

        # Search frame
        search_frame = tk.Frame(self.root)
        search_frame.pack(pady=10)
        tk.Label(search_frame, text="Search:").pack(side=tk.LEFT)
        search_entry = tk.Entry(search_frame, width=40, font=("Segoe UI", 12))
        search_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)

        # Table frame
        table_frame = tk.Frame(self.root)
        table_frame.pack(pady=20)

        def render_table(data):
            for widget in table_frame.winfo_children():
                widget.destroy()
                
            # Headers
            headers = ["Name of Commodities", "Brand Names", "Size/weight", "Price"]
            for col, header in enumerate(headers):
                tk.Label(table_frame, text=header, font=("Arial", 12)).grid(
                    row=0, column=col, padx=10)
            
            # Data rows
            for i, c in enumerate(data, 1):
                tk.Label(table_frame, text=c["name"]).grid(row=i, column=0, padx=10)
                tk.Label(table_frame, text=c["brand"]).grid(row=i, column=1, padx=10)
                tk.Label(table_frame, text=c["size"]).grid(row=i, column=2, padx=10)
                tk.Label(table_frame, text=c["price"]).grid(row=i, column=3, padx=10)

        def search_action():
            query = search_entry.get().lower()
            results = [c for c in self.commodities 
                      if query in c["name"].lower() or query in c["brand"].lower()]
            render_table(results)

        # Add Go button to search frame
        self.modern_button(search_frame, "Go", search_action)

        # Add home page buttons
        button_frame = tk.Frame(self.root, bg="#F8FCFB")
        button_frame.pack(pady=10)
        
        if self.registered_role == "Admin":
            def admin_page_entry():
                if not self.admin_registered:
                    self.show_admin_signup()
                else:
                    self.show_admin()
            self.modern_button(button_frame, "Admin Page", admin_page_entry)
            
        def confirm_logout():
            if messagebox.askyesno("Logout", "Are you sure you want to log out?"):
                self.show_get_started()
                
        self.modern_button(button_frame, "Logout", confirm_logout)

        # Back button
        back_frame = tk.Frame(self.root, bg="#F6F9F8")
        back_frame.pack(pady=10)
        self.modern_button(back_frame, "Back", self.show_get_started)