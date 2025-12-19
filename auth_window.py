import tkinter as tk
from tkinter import ttk, messagebox
import re

class AuthWindow:
    def __init__(self, root, on_auth_success):
        self.root = root
        self.on_auth_success = on_auth_success
        
        self.window = tk.Toplevel(root)
        self.window.title("Purrfect Cafe ☕🐱 - Вход")
        self.window.geometry("500x900")
        self.window.configure(bg='#f8f3e9')
        self.window.resizable(False, False)
        self.window.protocol("WM_DELETE_WINDOW", lambda: root.destroy())
        
        self.create_widgets()
        self.root.withdraw()
    
    def create_widgets(self):
        header_frame = tk.Frame(self.window, bg='#8b4513', height=120)
        header_frame.pack(fill='x', pady=(0, 30))
        
        title_label = tk.Label(header_frame, text="🐱 Purrfect Cafe 🐱", 
                              bg='#8b4513', fg='white', font=('Arial', 32, 'bold'))
        title_label.pack(pady=40)
        
        subtitle_label = tk.Label(self.window, text="Добро пожаловать в мир кофе и котиков!", 
                                bg='#f8f3e9', fg='#d2691e', font=('Arial', 16))
        subtitle_label.pack(pady=(0, 30))
        
        self.notebook = ttk.Notebook(self.window)
        self.notebook.pack(fill='both', expand=True, padx=40, pady=20)
        
        self.create_login_tab()
        self.create_register_tab()

        footer_frame = tk.Frame(self.window, bg='#f8f3e9')
        footer_frame.pack(fill='x', pady=20)
        
        cat_art = tk.Label(footer_frame, text="""
        ╱|、
        (˚ˎ 。7  
         |、˜〵          
         じしˍ,)ノ""", 
        bg='#f8f3e9', fg='#654321', font=('Courier', 14))
        cat_art.pack()
    
    def create_login_tab(self):
        login_frame = tk.Frame(self.notebook, bg='#f8f3e9')
        self.notebook.add(login_frame, text='Вход')
        
        form_frame = tk.Frame(login_frame, bg='white', relief=tk.RAISED, borderwidth=2)
        form_frame.pack(fill='both', expand=True, padx=20, pady=30)
        
        tk.Label(form_frame, text="Войдите в свой аккаунт", 
                bg='white', fg='#8b4513', font=('Arial', 20, 'bold')).pack(pady=(40, 30))
        
        tk.Label(form_frame, text="Имя пользователя:", 
                bg='white', fg='#654321', font=('Arial', 12)).pack(pady=(10, 5))
        self.login_username = tk.Entry(form_frame, font=('Arial', 14), width=30)
        self.login_username.pack(pady=(0, 20))
        
        tk.Label(form_frame, text="Пароль:", 
                bg='white', fg='#654321', font=('Arial', 12)).pack(pady=(10, 5))
        self.login_password = tk.Entry(form_frame, show="•", font=('Arial', 14), width=30)
        self.login_password.pack(pady=(0, 40))
        
        login_btn = tk.Button(form_frame, text="ВОЙТИ", 
                            bg='#8b4513', fg='white', font=('Arial', 14, 'bold'),
                            width=20, height=2, command=self.login)
        login_btn.pack(pady=20)
        
        hint_frame = tk.Frame(form_frame, bg='white')
        hint_frame.pack(pady=20)
        
        tk.Label(hint_frame, text="Тестовый аккаунт:", 
                bg='white', fg='#654321', font=('Arial', 10)).pack()
        tk.Label(hint_frame, text="admin / admin123", 
                bg='white', fg='#d2691e', font=('Courier', 10)).pack()
    
    def create_register_tab(self):
        register_frame = tk.Frame(self.notebook, bg='#f8f3e9')
        self.notebook.add(register_frame, text='Регистрация')
        
        form_frame = tk.Frame(register_frame, bg='white', relief=tk.RAISED, borderwidth=2)
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        tk.Label(form_frame, text="Создайте новый аккаунт", 
                bg='white', fg='#8b4513', font=('Arial', 20, 'bold')).pack(pady=(30, 20))
        
        tk.Label(form_frame, text="Имя пользователя*:", 
                bg='white', fg='#654321', font=('Arial', 12)).pack(pady=(10, 5))
        self.reg_username = tk.Entry(form_frame, font=('Arial', 14), width=30)
        self.reg_username.pack(pady=(0, 10))
        
        tk.Label(form_frame, text="Email:", 
                bg='white', fg='#654321', font=('Arial', 12)).pack(pady=(10, 5))
        self.reg_email = tk.Entry(form_frame, font=('Arial', 14), width=30)
        self.reg_email.pack(pady=(0, 10))
        
        tk.Label(form_frame, text="Телефон:", 
                bg='white', fg='#654321', font=('Arial', 12)).pack(pady=(10, 5))
        self.reg_phone = tk.Entry(form_frame, font=('Arial', 14), width=30)
        self.reg_phone.pack(pady=(0, 10))
        
        tk.Label(form_frame, text="Пароль*:", 
                bg='white', fg='#654321', font=('Arial', 12)).pack(pady=(10, 5))
        self.reg_password = tk.Entry(form_frame, show="•", font=('Arial', 14), width=30)
        self.reg_password.pack(pady=(0, 10))
        
        tk.Label(form_frame, text="Подтвердите пароль*:", 
                bg='white', fg='#654321', font=('Arial', 12)).pack(pady=(10, 5))
        self.reg_confirm = tk.Entry(form_frame, show="•", font=('Arial', 14), width=30)
        self.reg_confirm.pack(pady=(0, 30))
        
        register_btn = tk.Button(form_frame, text="ЗАРЕГИСТРИРОВАТЬСЯ", 
                               bg='#d2691e', fg='white', font=('Arial', 14, 'bold'),
                               width=20, height=2, command=self.register)
        register_btn.pack(pady=20)
        
        tk.Label(form_frame, text="* - обязательные поля", 
                bg='white', fg='#654321', font=('Arial', 10)).pack(pady=10)
    
    def login(self):
        from database import Database
        db = Database()
        
        username = self.login_username.get()
        password = self.login_password.get()
        
        if not username or not password:
            messagebox.showwarning("Ошибка", "Заполните все поля")
            return
        
        result = db.authenticate_user(username, password)
        if result:
            user_id, is_admin = result
            self.window.destroy()
            self.on_auth_success("admin" if is_admin else "user", user_id, username)
        else:
            messagebox.showerror("Ошибка", "Неверное имя пользователя или пароль")
    
    def validate_email(self, email):
        if not email:
            return True
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def validate_phone(self, phone):
        if not phone:
            return True
        pattern = r'^\+?[1-9]\d{1,14}$'
        return re.match(pattern, phone) is not None
    
    def register(self):
        from database import Database
        db = Database()
        
        username = self.reg_username.get()
        email = self.reg_email.get()
        phone = self.reg_phone.get()
        password = self.reg_password.get()
        confirm = self.reg_confirm.get()
        
        if not username or not password or not confirm:
            messagebox.showwarning("Ошибка", "Заполните все обязательные поля")
            return
        
        if len(username) < 3:
            messagebox.showwarning("Ошибка", "Имя пользователя должно быть не менее 3 символов")
            return
        
        if len(password) < 6:
            messagebox.showwarning("Ошибка", "Пароль должен быть не менее 6 символов")
            return
        
        if password != confirm:
            messagebox.showerror("Ошибка", "Пароли не совпадают")
            return
        
        if email and not self.validate_email(email):
            messagebox.showerror("Ошибка", "Неверный формат email")
            return
        
        if phone and not self.validate_phone(phone):
            messagebox.showerror("Ошибка", "Неверный формат телефона")
            return
        
        user_id, success = db.register_user(username, password, email, phone)
        if success:
            messagebox.showinfo("Успех", "Регистрация прошла успешно! Теперь войдите в систему.")
            self.notebook.select(0)
            self.reg_username.delete(0, tk.END)
            self.reg_email.delete(0, tk.END)
            self.reg_phone.delete(0, tk.END)
            self.reg_password.delete(0, tk.END)
            self.reg_confirm.delete(0, tk.END)
        else:
            messagebox.showerror("Ошибка", "Пользователь с таким именем уже существует")