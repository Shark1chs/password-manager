import customtkinter as ctk
import sqlite3


class sign_in_class:
    def __init__(self, root, app):
        self.root = root
        self.app = app
        self.name = ""
        self.id_account_data = None
        self.label_register = ctk.CTkLabel(self.root, text="Sign in", font=("Arial", 35, "bold"))
        self.name_entry = ctk.CTkEntry(self.root, placeholder_text="Devise name...", width=300, height=40)
        self.devise_pw_entry = ctk.CTkEntry(self.root, placeholder_text="Devise password...", width=300, height=40)
        self.button_register = ctk.CTkButton(self.root, text="Sign in", width=300, height=40,
                                            command=self.sign_in_account)
        self.label_sign_in = ctk.CTkLabel(self.root, text="Don't have an account?", font=("Arial", 15, "bold"))
        self.sign_in_button = ctk.CTkLabel(self.root, text="Register", text_color="blue",
                                           font=("Arial", 15, "underline"))
        self.sign_in_button.bind("<Button-1>", lambda e: self.app.register_window())
        self.label_not_records = ctk.CTkLabel(self.root, text="You don't have any records.",
                                              font=("Arial", 20, "bold"))
        self.button_add_record = ctk.CTkButton(self.root, text="Add record", width=120, height=40)

    def show_widgets(self):
        self.label_register.pack(side="top", pady=(100, 0))
        self.name_entry.pack(side='top', pady=(30, 0))
        self.devise_pw_entry.pack(side='top', pady=(5, 0))
        self.button_register.pack(side='top', pady=(10, 0))
        self.label_sign_in.place(x=150, y=310)
        self.sign_in_button.place(x=330, y=310)

    def hide_widgets(self):
        self.label_register.pack_forget()
        self.name_entry.pack_forget()
        self.devise_pw_entry.pack_forget()
        self.button_register.pack_forget()
        self.label_sign_in.place_forget()
        self.sign_in_button.place_forget()
        self.label_not_records.pack_forget()
        self.button_add_record.place_forget()

    def sign_in_account(self):
        username = self.name_entry.get()
        password = self.devise_pw_entry.get()

        self.name = username

        if not username or not password:
            return
        
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, password FROM account WHERE name=? AND password=?", (username, password))
        user = cursor.fetchone()
        conn.close()
        if user:
            self.id_account_data = user[0]
            self.hide_widgets()
            self.app.add_recordes_window()

    def id_account(self):
        return self.id_account_data

    def name_profile(self):
        return self.name