import customtkinter as ctk
import sqlite3


class register_class:
    def __init__(self, root, app):
        self.root = root
        self.app = app
        self.label_register = ctk.CTkLabel(self.root, text="Register", font=("Arial", 35, "bold"))
        self.name_entry = ctk.CTkEntry(self.root, placeholder_text="Devise name...", width=300, height=40)
        self.devise_pw_entry = ctk.CTkEntry(self.root, placeholder_text="Devise password...", width=300, height=40)
        self.confirm_pw_entry = ctk.CTkEntry(self.root, placeholder_text="Confirm password...", width=300, height=40)
        self.button_register = ctk.CTkButton(self.root, text="Register", width=300, height=40, 
                                             command=self.register_account)
        self.label_sign_in = ctk.CTkLabel(self.root, text="Already have an account?", font=("Arial", 15, "bold"))
    
        self.sign_in_button = ctk.CTkLabel(self.root, text="Sign in", text_color="blue", 
                                           font=("Arial", 15, "underline"))
        self.sign_in_button.bind("<Button-1>", lambda e: self.app.sign_in_window())
        self.profile_button = ctk.CTkLabel(self.root, font=("Arial", 15, "bold"))
        self.button_add_record = ctk.CTkButton(self.root, text="+", width=30, height=30)

    def show_widgets(self):
        self.label_register.pack(side="top", pady=(100, 0))
        self.name_entry.pack(side='top', pady=(30, 0))
        self.devise_pw_entry.pack(side='top', pady=(5, 0))
        self.confirm_pw_entry.pack(side='top', pady=(5, 0))
        self.button_register.pack(side='top', pady=(10, 0))
        self.label_sign_in.place(x=150, y=350)
        self.sign_in_button.place(x=340, y=350)

    def hide_widgets(self):
        self.label_register.pack_forget()
        self.name_entry.pack_forget()
        self.devise_pw_entry.pack_forget()
        self.confirm_pw_entry.pack_forget()
        self.button_register.pack_forget()
        self.label_sign_in.place_forget()
        self.sign_in_button.place_forget()
        self.profile_button.place_forget()
        self.button_add_record.place_forget()

    def register_account(self):
        if self.devise_pw_entry.get().strip() != "" and \
                self.name_entry.get().strip() != "" and \
                self.confirm_pw_entry.get().strip() != "" and \
                    self.devise_pw_entry.get() == self.confirm_pw_entry.get():
            self.hide_widgets()
            conn = sqlite3.connect("database.db")
            cursor = conn.cursor()
            cursor.execute('''INSERT INTO account (password, name) VALUES (?, ?)''', (self.devise_pw_entry.get(), self.name_entry.get()))
            conn.commit()
            conn.close()
            self.button_add_record.place(relx=0, x=10, y=10)
            self.profile()

    def profile(self):
        self.profile_button.configure(text=self.name_entry.get())
        self.profile_button.place(relx=1.0, x=-10, y=10, anchor="ne")