import customtkinter as ctk
from sign_in import sign_in_class
from register import register_class

class Application:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.resizable(False, False)
        self.root.geometry("600x700")
        self.root.title("Password manager")
        self.register_obj = register_class(self.root, self)
        self.sign_in_obj = sign_in_class(self.root, self)
        self.register_window()
        self.root.mainloop()

    def register_window(self):
        self.register_obj.show_widgets()
        self.sign_in_obj.hide_widgets()

    def sign_in_window(self):
        self.sign_in_obj.show_widgets()
        self.register_obj.hide_widgets()

if __name__ == "__main__":
    app = Application()