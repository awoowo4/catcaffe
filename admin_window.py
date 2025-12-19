# admin_window.py - исправленные методы
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class AdminWindow:
    def __init__(self, root, db, logout_callback, username):
        self.root = root
        self.db = db
        self.logout_callback = logout_callback
        self.username = username
        
        self.clear_window()
        self.create_header_nav()
        self.create_content_area()
        self.show_dashboard_page()
        
    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def create_header_nav(self):
        header = tk.Frame(self.root, bg='#8b4513', height=120)
        header.pack(fill='x')
        
        title_label = tk.Label(header, text="🐱 Purrfect Cafe 🐱", 
                              bg='#8b4513', fg='white', font=('Arial', 32, 'bold'))
        title_label.pack(pady=30)
        
        nav_frame = tk.Frame(self.root, bg='#654321', height=70)
        nav_frame.pack(fill='x')
        
        buttons = [
            ("📊 Панель управления", self.show_dashboard_page),
            ("📋 Активные заказы", self.show_active_orders_page),
            ("📁 Архив заказов", self.show_archive_page),
            ("👥 Пользователи", self.show_users_page)
        ]
        
        for text, command in buttons:
            btn = tk.Button(nav_frame, text=text, 
                          bg='#654321', fg='white', font=('Arial', 14, 'bold'),
                          borderwidth=0, activebackground='#543210',
                          command=command, padx=20, pady=10)
            btn.pack(side='left', padx=20)
        
        logout_btn = tk.Button(nav_frame, text="🚪 Выйти", 
                              bg='#8b4513', fg='white', font=('Arial', 14),
                              command=self.logout_callback, padx=15, pady=8)
        logout_btn.pack(side='right', padx=25)
        
        user_label = tk.Label(nav_frame, text=f"👑 {self.username}", 
                             bg='#654321', fg='white', font=('Arial', 14))
        user_label.pack(side='right', padx=20)
    
    def create_content_area(self):
        self.content_container = tk.Frame(self.root, bg='#f8f3e9')
        self.content_container.pack(fill='both', expand=True)
        
        self.canvas = tk.Canvas(self.content_container, bg='#f8f3e9', highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.content_container, orient="vertical", command=self.canvas.yview)
        
        self.scrollable_frame = tk.Frame(self.canvas, bg='#f8f3e9')
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw", width=1180)
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
    def clear_content(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
    
    def show_dashboard_page(self):
        self.clear_content()
        
        tk.Label(self.scrollable_frame, text="📊 Панель управления", 
                bg='#f8f3e9', fg='#8b4513', font=('Arial', 30, 'bold')).pack(pady=30)
        
        # Statistics cards
        stats_frame = tk.Frame(self.scrollable_frame, bg='#f8f3e9')
        stats_frame.pack(pady=20, padx=50)
        
        orders = self.db.get_all_orders()
        total_orders = len(orders)
        
        # Исправленные индексы для статусов
        pending_orders = len([o for o in orders if self.get_order_status(o) == 'pending'])
        active_orders = len([o for o in orders if self.get_order_status(o) in ['pending', 'preparing', 'ready']])
        
        # Исправленный расчет выручки
        total_revenue = sum(self.get_order_final_price(o) for o in orders)
        
        stats = [
            ("📦 Всего заказов", total_orders, "#8b4513"),
            ("⏳ Ожидают", pending_orders, "#d2691e"),
            ("🔥 Активные", active_orders, "#b35917"),
            ("💰 Выручка", f"{total_revenue:.0f}₽", "#654321")
        ]
        
        for i, (title, value, color) in enumerate(stats):
            if i % 2 == 0:
                row_frame = tk.Frame(stats_frame, bg='#f8f3e9')
                row_frame.pack(pady=10)
            
            card = tk.Frame(row_frame, bg=color, relief=tk.RAISED, borderwidth=3, width=500, height=120)
            card.pack(side='left', padx=20, pady=10)
            card.pack_propagate(False)
            
            tk.Label(card, text=title, 
                    bg=color, fg='white', font=('Arial', 18, 'bold')).pack(pady=(20, 5))
            tk.Label(card, text=str(value), 
                    bg=color, fg='white', font=('Arial', 24, 'bold')).pack()
        
        # Recent orders table
        tk.Label(self.scrollable_frame, text="📝 Последние заказы", 
                bg='#f8f3e9', fg='#8b4513', font=('Arial', 24, 'bold')).pack(pady=30)
        
        table_frame = tk.Frame(self.scrollable_frame, bg='white', relief=tk.RIDGE, borderwidth=2)
        table_frame.pack(fill='x', padx=50, pady=20)
        
        # Table headers
        headers = ['ID', 'Клиент', 'Дата', 'Сумма', 'Скидка', 'Итог', 'Статус', 'Действия']
        for i, header in enumerate(headers):
            tk.Label(table_frame, text=header, 
                    bg='#8b4513', fg='white', font=('Arial', 12, 'bold'),
                    width=15 if i < len(headers)-1 else 20).grid(row=0, column=i, padx=2, pady=10, sticky='nsew')
        
        # Recent orders (last 5)
        recent_orders = orders[:5]
        for row_idx, order in enumerate(recent_orders, start=1):
            order_id = self.get_order_id(order)
            username = self.get_order_username(order)
            order_time = self.get_order_time(order)
            total_price = self.get_order_total_price(order)
            discount_amount = self.get_order_discount_amount(order)
            final_price = self.get_order_final_price(order)
            status = self.get_order_status(order)
            
            tk.Label(table_frame, text=f"#{order_id:06d}", 
                    bg='white', fg='#654321').grid(row=row_idx, column=0, padx=2, pady=5)
            tk.Label(table_frame, text=username, 
                    bg='white', fg='#654321').grid(row=row_idx, column=1, padx=2, pady=5)
            tk.Label(table_frame, text=order_time[11:19] if order_time else "", 
                    bg='white', fg='#654321').grid(row=row_idx, column=2, padx=2, pady=5)
            tk.Label(table_frame, text=f"{total_price:.0f}₽", 
                    bg='white', fg='#654321').grid(row=row_idx, column=3, padx=2, pady=5)
            tk.Label(table_frame, text=f"{discount_amount:.0f}₽", 
                    bg='white', fg='green').grid(row=row_idx, column=4, padx=2, pady=5)
            tk.Label(table_frame, text=f"{final_price:.0f}₽", 
                    bg='white', fg='#8b4513', font=('Arial', 11, 'bold')).grid(row=row_idx, column=5, padx=2, pady=5)
            
            status_text = {
                'pending': '⏳ Ожидает',
                'preparing': '👨‍🍳 Готовится',
                'ready': '✅ Готов',
                'archived': '📁 В архиве'
            }.get(status, status)
            
            tk.Label(table_frame, text=status_text, 
                    bg='white', fg='#654321').grid(row=row_idx, column=6, padx=2, pady=5)
            
            action_frame = tk.Frame(table_frame, bg='white')
            action_frame.grid(row=row_idx, column=7, padx=2, pady=5)
            
            tk.Button(action_frame, text="👁️", 
                     bg='#8b4513', fg='white', font=('Arial', 10),
                     width=3, command=lambda oid=order_id: self.view_order_details(oid)).pack(side='left', padx=1)
            tk.Button(action_frame, text="✏️", 
                     bg='#d2691e', fg='white', font=('Arial', 10),
                     width=3, command=lambda oid=order_id: self.edit_order_status(oid)).pack(side='left', padx=1)
    
    def show_active_orders_page(self):
        self.clear_content()
        
        tk.Label(self.scrollable_frame, text="📋 Активные заказы", 
                bg='#f8f3e9', fg='#8b4513', font=('Arial', 30, 'bold')).pack(pady=30)
        
        orders = self.db.get_all_orders()
        # Исправленный фильтр с использованием метода-хелпера
        active_orders = [o for o in orders if self.get_order_status(o) in ['pending', 'preparing', 'ready']]
        
        if not active_orders:
            tk.Label(self.scrollable_frame, text="Нет активных заказов", 
                    bg='#f8f3e9', fg='#654321', font=('Arial', 18)).pack(pady=50)
            return
        
        for order in active_orders:
            self.create_order_card(order)
    
    def create_order_card(self, order):
        order_id = self.get_order_id(order)
        username = self.get_order_username(order)
        items_str = self.get_order_items(order)
        total_price = self.get_order_total_price(order)
        discount_amount = self.get_order_discount_amount(order)
        final_price = self.get_order_final_price(order)
        status = self.get_order_status(order)
        order_time = self.get_order_time(order)
        
        order_card = tk.Frame(self.scrollable_frame, bg='white', relief=tk.RAISED, borderwidth=2)
        order_card.pack(fill='x', padx=100, pady=15)
        
        # Header
        header_frame = tk.Frame(order_card, bg='#e8d8b9')
        header_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(header_frame, text=f"Заказ #{order_id:06d} от {order_time[:16] if order_time else ''}", 
                bg='#e8d8b9', fg='#8b4513', font=('Arial', 16, 'bold')).pack(side='left')
        
        tk.Label(header_frame, text=f"Клиент: {username}", 
                bg='#e8d8b9', fg='#654321', font=('Arial', 14)).pack(side='left', padx=30)
        
        # Items
        items_frame = tk.Frame(order_card, bg='white')
        items_frame.pack(fill='x', padx=30, pady=10)
        
        if items_str:
            items = items_str.split(';')
            for item_str in items:
                if ':' in item_str:
                    name, quantity, price = item_str.split(':')
                    item_frame = tk.Frame(items_frame, bg='white')
                    item_frame.pack(fill='x', pady=2)
                    
                    tk.Label(item_frame, text=f"• {name}", 
                            bg='white', fg='#654321', font=('Arial', 12)).pack(side='left')
                    tk.Label(item_frame, text=f"x{quantity}", 
                            bg='white', fg='#8b4513', font=('Arial', 12, 'bold')).pack(side='left', padx=10)
                    tk.Label(item_frame, text=f"{int(quantity) * int(price)}₽", 
                            bg='white', fg='#654321', font=('Arial', 12)).pack(side='right')
        
        # Footer with totals and actions
        footer_frame = tk.Frame(order_card, bg='#f8f3e9')
        footer_frame.pack(fill='x', padx=20, pady=15)
        
        totals_frame = tk.Frame(footer_frame, bg='#f8f3e9')
        totals_frame.pack(side='left')
        
        tk.Label(totals_frame, text=f"Сумма: {total_price:.0f}₽", 
                bg='#f8f3e9', fg='#654321', font=('Arial', 12)).pack(anchor='w')
        
        if discount_amount > 0:
            tk.Label(totals_frame, text=f"Скидка: {discount_amount:.0f}₽", 
                    bg='#f8f3e9', fg='green', font=('Arial', 12)).pack(anchor='w')
        
        tk.Label(totals_frame, text=f"ИТОГО: {final_price:.0f}₽", 
                bg='#f8f3e9', fg='#8b4513', font=('Arial', 14, 'bold')).pack(anchor='w')
        
        # Status and actions
        status_frame = tk.Frame(footer_frame, bg='#f8f3e9')
        status_frame.pack(side='right')
        
        status_text = {
            'pending': '⏳ Ожидает',
            'preparing': '👨‍🍳 Готовится',
            'ready': '✅ Готов',
            'archived': '📁 В архиве'
        }.get(status, status)
        
        status_label = tk.Label(status_frame, text=status_text, 
                               bg='#f8f3e9', fg='#654321', font=('Arial', 14, 'bold'))
        status_label.pack(side='left', padx=20)
        
        action_frame = tk.Frame(status_frame, bg='#f8f3e9')
        action_frame.pack(side='left')
        
        if status != 'archived':
            tk.Button(action_frame, text="👁️ Просмотр", 
                     bg='#8b4513', fg='white', font=('Arial', 11),
                     padx=10, pady=5, command=lambda oid=order_id: self.view_order_details(oid)).pack(side='left', padx=5)
            
            tk.Button(action_frame, text="✏️ Статус", 
                     bg='#d2691e', fg='white', font=('Arial', 11),
                     padx=10, pady=5, command=lambda oid=order_id: self.edit_order_status(oid)).pack(side='left', padx=5)
            
            if status == 'ready':
                tk.Button(action_frame, text="📁 В архив", 
                         bg='#654321', fg='white', font=('Arial', 11),
                         padx=10, pady=5, command=lambda oid=order_id: self.archive_order(oid)).pack(side='left', padx=5)
    
    def view_order_details(self, order_id):
        order = self.db.get_order_details(order_id)
        if not order:
            messagebox.showerror("Ошибка", "Заказ не найден")
            return
        
        details_window = tk.Toplevel(self.root)
        details_window.title(f"Детали заказа #{order_id:06d}")
        details_window.geometry("600x700")
        details_window.configure(bg='white')
        
        # Извлекаем данные с использованием методов-хелперов
        order_id_val = self.get_order_id(order)
        username = self.get_order_username(order)
        items_str = self.get_order_items(order)
        total_price = self.get_order_total_price(order)
        discount_amount = self.get_order_discount_amount(order)
        final_price = self.get_order_final_price(order)
        status = self.get_order_status(order)
        order_time = self.get_order_time(order)
        
        # Receipt style display
        header_frame = tk.Frame(details_window, bg='white')
        header_frame.pack(fill='x', padx=30, pady=30)
        
        tk.Label(header_frame, text="🐱 Purrfect Cafe 🐱", 
                bg='white', fg='black', font=('Arial', 20, 'bold')).pack()
        tk.Label(header_frame, text="Чек заказа", 
                bg='white', fg='black', font=('Arial', 18, 'bold')).pack(pady=10)
        tk.Label(header_frame, text="=" * 40, 
                bg='white', fg='black', font=('Courier', 10)).pack(pady=5)
        
        # Order info
        info_frame = tk.Frame(details_window, bg='white')
        info_frame.pack(fill='x', padx=30, pady=10)
        
        tk.Label(info_frame, text=f"Номер заказа: #{order_id_val:06d}", 
                bg='white', fg='black', font=('Courier', 12)).pack(anchor='w')
        tk.Label(info_frame, text=f"Клиент: {username}", 
                bg='white', fg='black', font=('Courier', 12)).pack(anchor='w')
        tk.Label(info_frame, text=f"Дата: {order_time[:19] if order_time else ''}", 
                bg='white', fg='black', font=('Courier', 12)).pack(anchor='w')
        
        status_text = {
            'pending': '⏳ В ожидании',
            'preparing': '👨‍🍳 Готовится',
            'ready': '✅ Готов',
            'archived': '📁 В архиве'
        }.get(status, status)
        
        tk.Label(info_frame, text=f"Статус: {status_text}", 
                bg='white', fg='black', font=('Courier', 12, 'bold')).pack(anchor='w')
        tk.Label(info_frame, text="-" * 40, 
                bg='white', fg='black', font=('Courier', 10)).pack(pady=5)
        
        # Items
        items_frame = tk.Frame(details_window, bg='white')
        items_frame.pack(fill='x', padx=30, pady=10)
        
        if items_str:
            items = items_str.split(';')
            for item_str in items:
                if ':' in item_str:
                    name, quantity, price = item_str.split(':')
                    item_frame = tk.Frame(items_frame, bg='white')
                    item_frame.pack(fill='x', pady=2)
                    
                    tk.Label(item_frame, text=f"{name[:30]:30}", 
                            bg='white', fg='black', font=('Courier', 11), anchor='w').pack(side='left')
                    tk.Label(item_frame, text=f"{quantity} x {price} = {int(quantity) * int(price)}₽", 
                            bg='white', fg='black', font=('Courier', 11)).pack(side='right')
        
        tk.Label(items_frame, text="-" * 40, 
                bg='white', fg='black', font=('Courier', 10)).pack(pady=10)
        
        # Totals
        total_frame = tk.Frame(details_window, bg='white')
        total_frame.pack(fill='x', padx=30, pady=10)
        
        tk.Label(total_frame, text=f"Сумма:".ljust(15), 
                bg='white', fg='black', font=('Courier', 12)).pack(anchor='w')
        tk.Label(total_frame, text=f"{total_price:.0f}₽".rjust(25), 
                bg='white', fg='black', font=('Courier', 12)).pack(anchor='e')
        
        if discount_amount > 0:
            discount_percent = (discount_amount / total_price) * 100 if total_price > 0 else 0
            tk.Label(total_frame, text=f"Скидка {discount_percent:.0f}%:", 
                    bg='white', fg='black', font=('Courier', 12)).pack(anchor='w')
            tk.Label(total_frame, text=f"-{discount_amount:.0f}₽".rjust(25), 
                    bg='white', fg='green', font=('Courier', 12)).pack(anchor='e')
        
        tk.Label(total_frame, text="-" * 40, 
                bg='white', fg='black', font=('Courier', 10)).pack(pady=5)
        
        tk.Label(total_frame, text="ИТОГО:", 
                bg='white', fg='black', font=('Courier', 14, 'bold')).pack(anchor='w')
        tk.Label(total_frame, text=f"{final_price:.0f}₽".rjust(25), 
                bg='white', fg='black', font=('Courier', 14, 'bold')).pack(anchor='e')
        
        tk.Label(total_frame, text="=" * 40, 
                bg='white', fg='black', font=('Courier', 10)).pack(pady=10)
        
        tk.Button(details_window, text="Закрыть", 
                 bg='#8b4513', fg='white', font=('Arial', 12),
                 padx=20, pady=10, command=details_window.destroy).pack(pady=20)
    
    def edit_order_status(self, order_id):
        status_window = tk.Toplevel(self.root)
        status_window.title("Изменение статуса")
        status_window.geometry("400x300")
        status_window.configure(bg='#f8f3e9')
        status_window.resizable(False, False)
        
        tk.Label(status_window, text=f"Заказ #{order_id:06d}", 
                bg='#f8f3e9', fg='#8b4513', font=('Arial', 18, 'bold')).pack(pady=20)
        
        tk.Label(status_window, text="Выберите новый статус:", 
                bg='#f8f3e9', fg='#654321', font=('Arial', 14)).pack(pady=10)
        
        status_var = tk.StringVar()
        statuses = [
            ('⏳ В ожидании', 'pending'),
            ('👨‍🍳 Готовится', 'preparing'),
            ('✅ Готов', 'ready')
        ]
        
        for text, value in statuses:
            rb = tk.Radiobutton(status_window, text=text, value=value, variable=status_var,
                               bg='#f8f3e9', fg='#654321', font=('Arial', 12), selectcolor='#f8f3e9')
            rb.pack(anchor='w', padx=80, pady=5)
        
        def save_status():
            if status_var.get():
                self.db.update_order_status(order_id, status_var.get())
                status_window.destroy()
                self.show_active_orders_page()
                messagebox.showinfo("Успех", "Статус заказа обновлен")
            else:
                messagebox.showwarning("Ошибка", "Выберите статус")
        
        tk.Button(status_window, text="Сохранить", 
                 bg='#8b4513', fg='white', font=('Arial', 14),
                 padx=20, pady=10, command=save_status).pack(pady=20)
    
    def archive_order(self, order_id):
        if messagebox.askyesno("Подтверждение", "Перевести заказ в архив?"):
            self.db.archive_order(order_id)
            self.show_active_orders_page()
            messagebox.showinfo("Успех", "Заказ перемещен в архив")
    
    def show_archive_page(self):
        self.clear_content()
        
        tk.Label(self.scrollable_frame, text="📁 Архив заказов", 
                bg='#f8f3e9', fg='#8b4513', font=('Arial', 30, 'bold')).pack(pady=30)
        
        orders = self.db.get_all_orders()
        # Исправленный фильтр
        archived_orders = [o for o in orders if self.get_order_status(o) == 'archived']
        
        if not archived_orders:
            tk.Label(self.scrollable_frame, text="Архив пуст", 
                    bg='#f8f3e9', fg='#654321', font=('Arial', 18)).pack(pady=50)
            return
        
        for order in archived_orders:
            self.create_order_card(order)
    
    def show_users_page(self):
            self.clear_content()
            
            tk.Label(self.scrollable_frame, text="👥 Управление пользователями", 
                    bg='#f8f3e9', fg='#8b4513', font=('Arial', 30, 'bold')).pack(pady=30)
            
            # Получаем всех пользователей из базы данных
            users = self.get_all_users()
            
            if not users:
                tk.Label(self.scrollable_frame, text="Нет пользователей", 
                        bg='#f8f3e9', fg='#654321', font=('Arial', 18)).pack(pady=50)
                return
            
            # Таблица пользователей
            table_frame = tk.Frame(self.scrollable_frame, bg='white', relief=tk.RIDGE, borderwidth=2)
            table_frame.pack(fill='both', expand=True, padx=50, pady=20)
            
            # Заголовки таблицы
            headers = ['ID', 'Имя', 'Email', 'Телефон', 'Заказы', 'Потрачено', 'Скидка', 'Админ', 'Дата регистрации']
            for i, header in enumerate(headers):
                tk.Label(table_frame, text=header, 
                        bg='#8b4513', fg='white', font=('Arial', 12, 'bold'),
                        width=12).grid(row=0, column=i, padx=2, pady=10, sticky='nsew')
            
            # Данные пользователей
            for row_idx, user in enumerate(users, start=1):
                user_id, username, email, phone, total_orders, total_spent, discount, is_admin, reg_date = user
                
                # ID
                tk.Label(table_frame, text=str(user_id), 
                        bg='white', fg='#654321').grid(row=row_idx, column=0, padx=2, pady=5)
                
                # Имя пользователя
                tk.Label(table_frame, text=username, 
                        bg='white', fg='#8b4513', font=('Arial', 11, 'bold')).grid(row=row_idx, column=1, padx=2, pady=5)
                
                # Email
                tk.Label(table_frame, text=email if email else "-", 
                        bg='white', fg='#654321').grid(row=row_idx, column=2, padx=2, pady=5)
                
                # Телефон
                tk.Label(table_frame, text=phone if phone else "-", 
                        bg='white', fg='#654321').grid(row=row_idx, column=3, padx=2, pady=5)
                
                # Количество заказов
                tk.Label(table_frame, text=str(total_orders), 
                        bg='white', fg='#654321').grid(row=row_idx, column=4, padx=2, pady=5)
                
                # Потрачено
                tk.Label(table_frame, text=f"{total_spent:.0f}₽", 
                        bg='white', fg='#d2691e', font=('Arial', 11, 'bold')).grid(row=row_idx, column=5, padx=2, pady=5)
                
                # Скидка
                tk.Label(table_frame, text=f"{discount}%", 
                        bg='white', fg='green' if discount > 0 else '#654321').grid(row=row_idx, column=6, padx=2, pady=5)
                
                # Админ
                admin_text = "✅" if is_admin else "❌"
                tk.Label(table_frame, text=admin_text, 
                        bg='white', fg='#654321').grid(row=row_idx, column=7, padx=2, pady=5)
                
                # Дата регистрации
                tk.Label(table_frame, text=reg_date[:10] if reg_date else "", 
                        bg='white', fg='#654321').grid(row=row_idx, column=8, padx=2, pady=5)
                
                # Действия
                action_frame = tk.Frame(table_frame, bg='white')
                action_frame.grid(row=row_idx, column=9, padx=2, pady=5)
                
                tk.Button(action_frame, text="👁️", 
                        bg='#8b4513', fg='white', font=('Arial', 10),
                        width=3, command=lambda uid=user_id: self.view_user_details(uid)).pack(side='left', padx=1)
                
                tk.Button(action_frame, text="📊", 
                        bg='#d2691e', fg='white', font=('Arial', 10),
                        width=3, command=lambda uid=user_id: self.view_user_stats(uid)).pack(side='left', padx=1)
                
                if not is_admin:
                    tk.Button(action_frame, text="✏️", 
                            bg='#654321', fg='white', font=('Arial', 10),
                            width=3, command=lambda uid=user_id: self.edit_user(uid)).pack(side='left', padx=1)
            
            # Статистика внизу
            stats_frame = tk.Frame(self.scrollable_frame, bg='#e8d8b9', relief=tk.RAISED, borderwidth=3)
            stats_frame.pack(fill='x', pady=30, padx=100)
            
            total_users = len(users)
            total_admins = len([u for u in users if u[7]])  # is_admin поле
            total_spent_all = sum(u[5] for u in users)  # total_spent поле
            
            stats_text = f"""
            👥 Всего пользователей: {total_users}
            👑 Администраторов: {total_admins}
            💰 Общая выручка от всех пользователей: {total_spent_all:.0f}₽
            📈 Средний чек: {total_spent_all/total_users if total_users > 0 else 0:.0f}₽
            """
            
            tk.Label(stats_frame, text=stats_text, 
                    bg='#e8d8b9', fg='#654321', font=('Arial', 14), justify='left').pack(pady=20, padx=20)
        
    def get_all_users(self):
        """Получить всех пользователей из базы данных"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, username, email, phone, total_orders, total_spent, discount, is_admin, registration_date FROM users ORDER BY registration_date DESC"
        )
        users = cursor.fetchall()
        conn.close()
        return users
    
    def view_user_details(self, user_id):
        """Просмотр детальной информации о пользователе"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT username, email, phone, total_orders, total_spent, discount, is_admin, registration_date FROM users WHERE id=?",
            (user_id,)
        )
        user = cursor.fetchone()
        conn.close()
        
        if not user:
            messagebox.showerror("Ошибка", "Пользователь не найден")
            return
        
        username, email, phone, total_orders, total_spent, discount, is_admin, reg_date = user
        
        details_window = tk.Toplevel(self.root)
        details_window.title(f"Детали пользователя: {username}")
        details_window.geometry("500x600")
        details_window.configure(bg='white')
        
        # Заголовок
        tk.Label(details_window, text=f"👤 {username}", 
                bg='white', fg='#8b4513', font=('Arial', 20, 'bold')).pack(pady=20)
        
        # Информация
        info_frame = tk.Frame(details_window, bg='white')
        info_frame.pack(fill='x', padx=30, pady=10)
        
        info_text = f"""
        📧 Email: {email if email else "Не указан"}
        📱 Телефон: {phone if phone else "Не указан"}
        🛍️ Всего заказов: {total_orders}
        💰 Потрачено всего: {total_spent:.0f}₽
        🎁 Скидка: {discount}%
        👑 Статус: {"Администратор" if is_admin else "Пользователь"}
        📅 Дата регистрации: {reg_date[:10] if reg_date else "Неизвестно"}
        """
        
        tk.Label(info_frame, text=info_text, 
                bg='white', fg='#654321', font=('Arial', 14), justify='left').pack(anchor='w')
        
        # Заказы пользователя
        tk.Label(details_window, text="📋 Последние заказы:", 
                bg='white', fg='#8b4513', font=('Arial', 16, 'bold')).pack(pady=20)
        
        orders = self.db.get_user_orders(user_id, 5)
        
        if orders:
            for order in orders:
                order_id = order[0] if len(order) > 0 else 0
                final_price = order[6] if len(order) > 6 else 0
                status = order[7] if len(order) > 7 else ""
                order_time = order[8] if len(order) > 8 else ""
                
                order_frame = tk.Frame(details_window, bg='#f8f3e9')
                order_frame.pack(fill='x', padx=30, pady=5)
                
                tk.Label(order_frame, text=f"#{order_id:06d} - {final_price:.0f}₽ - {order_time[:16]}", 
                        bg='#f8f3e9', fg='#654321', font=('Arial', 12)).pack(anchor='w')
        
        tk.Button(details_window, text="Закрыть", 
                bg='#8b4513', fg='white', font=('Arial', 12),
                padx=20, pady=10, command=details_window.destroy).pack(pady=20)
    
    def view_user_stats(self, user_id):
        """Статистика пользователя"""
        messagebox.showinfo("Статистика", "Функция статистики в разработке")
    
    def edit_user(self, user_id):
        """Редактирование пользователя"""
        messagebox.showinfo("Редактирование", "Функция редактирования в разработке")
    
    # Методы-хелперы для безопасного доступа к данным заказа
    def get_order_id(self, order):
        try:
            return order[0] if len(order) > 0 else 0
        except:
            return 0
    
    def get_order_username(self, order):
        try:
            return order[2] if len(order) > 2 else ""
        except:
            return ""
    
    def get_order_items(self, order):
        try:
            return order[3] if len(order) > 3 else ""
        except:
            return ""
    
    def get_order_total_price(self, order):
        try:
            return float(order[4]) if len(order) > 4 else 0.0
        except:
            return 0.0
    
    def get_order_discount_amount(self, order):
        try:
            return float(order[5]) if len(order) > 5 else 0.0
        except:
            return 0.0
    
    def get_order_final_price(self, order):
        try:
            return float(order[6]) if len(order) > 6 else 0.0
        except:
            return 0.0
    
    def get_order_status(self, order):
        try:
            return order[7] if len(order) > 7 else ""
        except:
            return ""
    
    def get_order_time(self, order):
        try:
            return order[8] if len(order) > 8 else ""
        except:
            return ""