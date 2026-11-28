import customtkinter as ctk
import sqlite3


class record_class:
    def __init__(self, root, app):
        self.app = app
        self.root = root
        self.records = []
        self.scrollable_frame = ctk.CTkScrollableFrame(
            master=self.root,
            width=550,
            height=550,
            fg_color="transparent"
        )
        self.entry_site = ctk.CTkEntry(self.root, placeholder_text="Site name", width=170, height=40)
        self.entry_login = ctk.CTkEntry(self.root, placeholder_text="Login", width=170, height=40)
        self.entry_password = ctk.CTkEntry(self.root, placeholder_text="Password", width=170, height=40)
        self.label_site = ctk.CTkLabel(self.root, text=self.entry_site.get(), font=("Arial", 15, "bold"))
        self.label_login = ctk.CTkLabel(self.root, text=self.entry_login.get(), font=("Arial", 15, "bold"))
        self.label_password = ctk.CTkLabel(self.root, text=self.entry_password.get(), font=("Arial", 15, "bold"))
        self.button_confirm_record = ctk.CTkButton(self.root, text="✔", width=40, height=40, command=self.save_record)
        self.button_add_record = ctk.CTkButton(self.root, text="+ Add", width=100, height=30, command=self.add_record)
        self.button_refresh_record = ctk.CTkButton(self.root, text="⟳", width=30, height=30, hover_color="darkgreen",
                                                fg_color="green", command=self.add_record_widgets, state="disabled")
        self.profile_button = ctk.CTkLabel(self.root, text=self.app.name(), font=("Arial", 20, "bold"))

    def show_widgets(self):
        self.button_add_record.place(x=10, y=10)
        self.button_refresh_record.place(x=120, y=10)
        self.profile_button.place(relx=1.0, x=-10, y=10, anchor="ne")
        self.scrollable_frame.place(y=100)

    def hide_widgets(self):
        self.button_add_record.place_forget()
        self.profile_button.place_forget()

    def add_record(self):
        self.entry_site.place(x=10, y=50)
        self.entry_login.place(x=190, y=50)
        self.entry_password.place(x=370, y=50)
        self.button_confirm_record.place(x=550, y=50)

    def save_record(self):
        login = self.entry_login.get().strip()
        site = self.entry_site.get().strip()
        password = self.entry_password.get().strip()
        user_id = self.app.id_account_data()
        if login and site and password:
            try:
                conn = sqlite3.connect("database.db")
                cursor = conn.cursor()
                cursor.execute("INSERT INTO records (site, login, password, id_account_data) VALUES (?, ?, ?, ?)",
                            (site, login, password, user_id))
                cursor.execute("SELECT count_records FROM account WHERE name=?", (self.app.name(),))
                cursor.execute("UPDATE account SET count_records = count_records + 1 WHERE id = ?", (user_id,))
                conn.commit()

                self.hide_add_widgets()
                self.button_refresh_record.configure(state="normal")

            except sqlite3.Error as e:
                print(f"Ошибка бд: {e}")

            finally:
                conn.close()

    def hide_add_widgets(self):
        self.entry_site.place_forget()
        self.entry_login.place_forget()
        self.entry_password.place_forget()
        self.button_confirm_record.place_forget()

    def add_record_widgets(self):
        site = self.entry_site.get()
        login = self.entry_login.get()
        password = self.entry_password.get()
        record_data = {'site': site, 'login': login, 'password': password}
        self.records.append(record_data)

        block_frame = ctk.CTkFrame(self.scrollable_frame, fg_color="transparent")
        block_frame.pack(pady=5, padx=10, fill="x")

        columns_frame = ctk.CTkFrame(block_frame, fg_color="transparent")
        columns_frame.pack(fill="x", padx=5, pady=5)

        site_frame = ctk.CTkFrame(columns_frame, fg_color="transparent")
        site_frame.pack(side="left", padx=5, fill="both", expand=True)
        
        site_label = ctk.CTkLabel(
            site_frame,
            text="Site",
            font=("Arial", 12, "bold"),
            text_color="gray"
        )
        site_label.pack(anchor="w")
        
        site_textbox = ctk.CTkTextbox(
            master=site_frame,
            height=50,
            width=150,
            wrap="word",
            font=("Arial", 16)
        )
        site_textbox.pack(fill="both", expand=True, pady=(2, 0))
        site_textbox.insert("0.0", site)
        site_textbox.configure(state="disabled")

        login_frame = ctk.CTkFrame(columns_frame, fg_color="transparent")
        login_frame.pack(side="left", padx=5, fill="both", expand=True)
        
        login_label = ctk.CTkLabel(
            login_frame,
            text="Login",
            font=("Arial", 12, "bold"),
            text_color="gray"
        )
        login_label.pack(anchor="w")
        
        login_textbox = ctk.CTkTextbox(
            master=login_frame,
            height=50,
            width=150,
            wrap="word",
            font=("Arial", 16)
        )
        login_textbox.pack(fill="both", expand=True, pady=(2, 0))
        login_textbox.insert("0.0", login)
        login_textbox.configure(state="disabled")

        password_frame = ctk.CTkFrame(columns_frame, fg_color="transparent")
        password_frame.pack(side="left", padx=5, fill="both", expand=True)
        
        password_label = ctk.CTkLabel(
            password_frame,
            text="Password",
            font=("Arial", 12, "bold"),
            text_color="gray"
        )
        password_label.pack(anchor="w")
        
        password_textbox = ctk.CTkTextbox(
            master=password_frame,
            height=50,
            width=150,
            wrap="word",
            font=("Arial", 16)
        )
        password_textbox.pack(fill="both", expand=True, pady=(2, 0))
        password_textbox.insert("0.0", password)
        password_textbox.configure(state="disabled")
        self.button_refresh_record.configure(state="disabled")