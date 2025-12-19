import tkinter as tk
from tkinter import messagebox
from database import Database
from auth_window import AuthWindow
from admin_window import AdminWindow
from user_window import UserWindow

class CatCafeApp:
    def __init__(self):
        self.db = Database()
        self.root = tk.Tk()
        self.root.title("Purrfect Cafe ☕🐱")
        self.root.geometry("1400x800")
        self.root.configure(bg='#f8f3e9')
        
        self.current_user = None
        self.user_type = None
        self.user_id = None
        
        self.show_auth_window()
        
    def show_auth_window(self):
        self.auth_window = AuthWindow(self.root, self.on_auth_success)
        
    def on_auth_success(self, user_type, user_id, username):
        self.user_type = user_type
        self.user_id = user_id
        self.current_user = username
        self.root.deiconify()
        
        if user_type == "admin":
            from admin_window import AdminWindow
            self.main_window = AdminWindow(self.root, self.db, self.logout, username)
        else:
            from user_window import UserWindow
            self.main_window = UserWindow(self.root, self.db, self.logout, username, user_id)
    
    def logout(self):
        self.current_user = None
        self.user_type = None
        self.user_id = None
        if hasattr(self, 'main_window'):
            self.main_window.clear_window()
        self.root.withdraw()
        self.show_auth_window()
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = CatCafeApp()
    app.run()