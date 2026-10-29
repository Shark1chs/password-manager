import customtkinter as ctk
from sign_in import sign_in_class
from register import register_class
from add_recordes import record_class


class Application:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.resizable(False, False)
        self.root.geometry("600x700")
        self.root.title("Password manager")
        self.register_obj = register_class(self.root, self)
        self.sign_in_obj = sign_in_class(self.root, self)
        self.record_obj = record_class(self.root, self)
        self.register_window()
        self.root.mainloop()

    def name(self):
        if hasattr(self.register_obj, 'name_profile'):
            username = self.register_obj.name_profile()
            if username.strip():
                return username

        if hasattr(self.sign_in_obj, 'name_profile'):
            username = self.sign_in_obj.name_profile()
            if username.strip():
                return username
            
        return 'User'
    
    def register_window(self):
        self.register_obj.show_widgets()
        self.sign_in_obj.hide_widgets()

    def id_account_data(self):
        return self.sign_in_obj.id_account_data

    def sign_in_window(self):
        self.sign_in_obj.show_widgets()
        self.register_obj.hide_widgets()
    
    def add_recordes_window(self):
        self.record_obj.show_widgets()

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("green")
    app = Application()