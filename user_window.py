# user_window.py - исправленная версия
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class UserWindow:
    def __init__(self, root, db, logout_callback, username, user_id):
        self.root = root
        self.db = db
        self.logout_callback = logout_callback
        self.username = username
        self.user_id = user_id
        
        self.selected_items = {}
        
        self.clear_window()
        self.create_header_nav()
        self.create_content_area()
        self.show_home_page()
        
    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def create_header_nav(self):
        header = tk.Frame(self.root, bg='#8b4513', height=120)
        header.pack(fill='x')
        
        title_label = tk.Label(header, text="🐱 Purrfect Cafe 🐱", 
                              bg='#8b4513', fg='white', font=('Arial', 32, 'bold'))
        title_label.pack(pady=30)
        
        nav_frame = tk.Frame(self.root, bg='#d2691e', height=70)
        nav_frame.pack(fill='x')
        
        buttons = [
            ("🏠 Главная", self.show_home_page),
            ("📋 Меню", self.show_menu_page),
            ("🛒 Корзина", self.show_cart_page),
            ("👤 Профиль", self.show_profile_page)
        ]
        
        for text, command in buttons:
            btn = tk.Button(nav_frame, text=text, 
                          bg='#d2691e', fg='white', font=('Arial', 16, 'bold'),
                          borderwidth=0, activebackground='#b35917',
                          command=command, padx=25, pady=10)
            btn.pack(side='left', padx=20)
        
        logout_btn = tk.Button(nav_frame, text="🚪 Выйти", 
                              bg='#8b4513', fg='white', font=('Arial', 14),
                              command=self.logout_callback, padx=20, pady=8)
        logout_btn.pack(side='right', padx=25)
    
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
    
    def show_home_page(self):
        self.clear_content()
        
        welcome_label = tk.Label(self.scrollable_frame, text=f"Добро пожаловать, {self.username}! 🐾", 
                               bg='#f8f3e9', fg='#8b4513', font=('Arial', 28, 'bold'))
        welcome_label.pack(pady=40)
        
        # Cat art and slogan
        cat_frame = tk.Frame(self.scrollable_frame, bg='#f8f3e9')
        cat_frame.pack(pady=20)
        
        cat_art = tk.Label(cat_frame, text="""
        ╱|、
        (˚ˎ 。7  
         |、˜〵          
         じしˍ,)ノ""", 
        bg='#f8f3e9', fg='#654321', font=('Courier', 20))
        cat_art.pack(side='left', padx=50)
        
        slogan_label = tk.Label(cat_frame, text="Кофе + Кошки =\nИдеальный день! ☕🐱", 
                               bg='#f8f3e9', fg='#8b4513', font=('Arial', 24, 'bold'))
        slogan_label.pack(side='left', padx=50)
        
        # Cafe info
        info_frame = tk.Frame(self.scrollable_frame, bg='#e8d8b9', relief=tk.RAISED, borderwidth=3)
        info_frame.pack(pady=30, padx=100, fill='x')
        
        info_text = """
        🕒 Часы работы: 8:00 - 22:00
        📍 Адрес: Улица Котофея, д. 15
        📞 Телефон: +7 (999) 123-45-67
        🐱 У нас живут 5 пушистых друзей!
        """
        
        info_label = tk.Label(info_frame, text=info_text, 
                             bg='#e8d8b9', fg='#654321', font=('Arial', 18), justify='left')
        info_label.pack(pady=20, padx=20)
        
        # Promo
        promo_frame = tk.Frame(self.scrollable_frame, bg='#8b4513')
        promo_frame.pack(pady=30, padx=100, fill='x')
        
        promo_label = tk.Label(promo_frame, text="🎉 СКИДКА 5% ПОСЛЕ 5 ЗАКАЗОВ! 🎉", 
                              bg='#8b4513', fg='white', font=('Arial', 20, 'bold'))
        promo_label.pack(pady=15)
        
        # Popular items
        quick_menu_label = tk.Label(self.scrollable_frame, text="🍽️ Популярные позиции", 
                                   bg='#f8f3e9', fg='#8b4513', font=('Arial', 24, 'bold'))
        quick_menu_label.pack(pady=30)
        
        quick_items = [
            ("☕ Латте", "240₽", "Популярный кофе с молоком"),
            ("🍰 Тирамису", "320₽", "Итальянский десерт"),
            ("🥪 Сэндвич", "320₽", "С индейкой и овощами"),
            ("🍵 Матча латте", "280₽", "Японский зеленый чай"),
            ("🧁 Макарон", "180₽", "Французское пирожное"),
            ("🍝 Паста", "420₽", "Карбонара с беконом")
        ]
        
        items_per_row = 3
        for i in range(0, len(quick_items), items_per_row):
            row_frame = tk.Frame(self.scrollable_frame, bg='#f8f3e9')
            row_frame.pack(pady=15)
            
            for j in range(items_per_row):
                if i + j < len(quick_items):
                    name, price, desc = quick_items[i + j]
                    self.create_item_card(row_frame, name, price, desc)
    
    def create_item_card(self, parent, name, price, description):
        card = tk.Frame(parent, bg='white', relief=tk.RAISED, borderwidth=2, width=350, height=220)
        card.pack(side='left', padx=20, pady=10)
        card.pack_propagate(False)
        
        name_label = tk.Label(card, text=name, 
                             bg='white', fg='#8b4513', font=('Arial', 18, 'bold'))
        name_label.pack(pady=(25, 10))
        
        desc_label = tk.Label(card, text=description, 
                             bg='white', fg='#654321', font=('Arial', 13))
        desc_label.pack(pady=5, padx=10)
        
        price_label = tk.Label(card, text=price, 
                              bg='white', fg='#d2691e', font=('Arial', 22, 'bold'))
        price_label.pack(pady=15)
        
        item_name = name[2:]  # Remove emoji
        if item_name not in self.selected_items:
            self.selected_items[item_name] = {'price': int(price.replace('₽', '')), 'quantity': 0}
        
        add_button = tk.Button(card, text="+ Добавить в корзину", 
                             bg='#d2691e', fg='white', font=('Arial', 10, 'bold'),
                             padx=20, pady=30, command=lambda n=item_name, p=int(price.replace('₽', '')): self.add_to_cart(n, p))
        add_button.pack(pady=15)
    
    def show_menu_page(self):
        self.clear_content()
        
        menu_label = tk.Label(self.scrollable_frame, text="📋 Наше меню", 
                             bg='#f8f3e9', fg='#8b4513', font=('Arial', 30, 'bold'))
        menu_label.pack(pady=30)
        
        menu_items = self.db.get_menu_items()
        categories = {}
        
        for item in menu_items:
            # Исправлено: получаем только 5 полей
            item_id, category, name, description, price = item
            if category not in categories:
                categories[category] = []
            categories[category].append((name, price, description))
        
        for category_name, items in categories.items():
            cat_frame = tk.Frame(self.scrollable_frame, bg='#f8f3e9')
            cat_frame.pack(fill='x', pady=25, padx=20)
            
            cat_label = tk.Label(cat_frame, text=category_name, 
                                bg='#f8f3e9', fg='#8b4513', font=('Arial', 24, 'bold'))
            cat_label.pack(anchor='w', pady=10)
            
            separator = ttk.Separator(cat_frame, orient='horizontal')
            separator.pack(fill='x', pady=5)
            
            items_per_row = 3
            for i in range(0, len(items), items_per_row):
                row_frame = tk.Frame(cat_frame, bg='#f8f3e9')
                row_frame.pack(pady=15)
                
                for j in range(items_per_row):
                    if i + j < len(items):
                        name, price, desc = items[i + j]
                        self.create_menu_item(row_frame, name, price, desc)
    
    def create_menu_item(self, parent, name, price, description):
        item_frame = tk.Frame(parent, bg='white', relief=tk.RIDGE, borderwidth=2, width=350, height=220)
        item_frame.pack(side='left', padx=20, pady=5)
        item_frame.pack_propagate(False)
        
        name_label = tk.Label(item_frame, text=name, 
                             bg='white', fg='#8b4513', font=('Arial', 16, 'bold'))
        name_label.pack(pady=(25, 5))
        
        desc_label = tk.Label(item_frame, text=description, 
                             bg='white', fg='#654321', font=('Arial', 12))
        desc_label.pack(pady=5, padx=10)
        
        price_label = tk.Label(item_frame, text=f"{price}₽", 
                              bg='white', fg='#d2691e', font=('Arial', 20, 'bold'))
        price_label.pack(pady=15)
        
        if name not in self.selected_items:
            self.selected_items[name] = {'price': price, 'quantity': 0}
        
        quantity = self.selected_items[name]['quantity']
        
        button_frame = tk.Frame(item_frame, bg='white')
        button_frame.pack(pady=15)
        
        if quantity > 0:
            qty_label = tk.Label(button_frame, text=f"×{quantity}", 
                                bg='white', fg='#8b4513', font=('Arial', 16, 'bold'))
            qty_label.pack(side='left', padx=10)
        
        add_button = tk.Button(button_frame, text="+ Добавить", 
                             bg='#d2691e', fg='white', font=('Arial', 14, 'bold'),
                             padx=20, pady=10, command=lambda n=name: self.add_to_cart(n, price))
        add_button.pack(side='right')
    
    def add_to_cart(self, item_name, price):
        if item_name in self.selected_items:
            self.selected_items[item_name]['quantity'] += 1
            messagebox.showinfo("Добавлено", f"{item_name} добавлен в корзину! 🛒")
    
    def show_cart_page(self):
        self.clear_content()
        
        cart_label = tk.Label(self.scrollable_frame, text="🛒 Ваша корзина", 
                             bg='#f8f3e9', fg='#8b4513', font=('Arial', 28, 'bold'))
        cart_label.pack(pady=30)
        
        cart_content_frame = tk.Frame(self.scrollable_frame, bg='#f8f3e9')
        cart_content_frame.pack(fill='both', expand=True, padx=20)
        
        # Get user discount - используем упрощенный метод
        user_info = self.db.get_user_info(self.user_id)
        if user_info:
            username, total_orders, total_spent, discount = user_info
        else:
            discount = 0
        
        total = 0
        has_items = False
        
        for item_name, data in self.selected_items.items():
            if data['quantity'] > 0:
                has_items = True
                item_frame = tk.Frame(cart_content_frame, bg='white', relief=tk.RIDGE, borderwidth=1)
                item_frame.pack(fill='x', pady=10, padx=5)
                
                name_label = tk.Label(item_frame, text=item_name, 
                                     bg='white', fg='#654321', font=('Arial', 14))
                name_label.pack(side='left', padx=20, pady=15)
                
                quantity_frame = tk.Frame(item_frame, bg='white')
                quantity_frame.pack(side='left', padx=20)
                
                minus_btn = tk.Button(quantity_frame, text="➖", 
                                    bg='#d2691e', fg='white', font=('Arial', 14),
                                    width=4, height=1, command=lambda n=item_name: self.update_cart_quantity(n, -1))
                minus_btn.pack(side='left')
                
                quantity_label = tk.Label(quantity_frame, text=f"{data['quantity']}", 
                                        bg='white', fg='#8b4513', font=('Arial', 16, 'bold'))
                quantity_label.pack(side='left', padx=10)
                
                plus_btn = tk.Button(quantity_frame, text="➕", 
                                   bg='#d2691e', fg='white', font=('Arial', 14),
                                   width=4, height=1, command=lambda n=item_name: self.update_cart_quantity(n, 1))
                plus_btn.pack(side='left')
                
                item_total = data['price'] * data['quantity']
                total += item_total
                
                price_frame = tk.Frame(item_frame, bg='white')
                price_frame.pack(side='right', padx=20)
                
                price_label = tk.Label(price_frame, text=f"{item_total}₽", 
                                      bg='white', fg='#d2691e', font=('Arial', 18, 'bold'))
                price_label.pack(side='right', padx=20)
                
                remove_btn = tk.Button(price_frame, text="🗑️", 
                                     bg='#ff6b6b', fg='white', font=('Arial', 14),
                                     width=4, height=1, command=lambda n=item_name: self.remove_from_cart(n))
                remove_btn.pack(side='right')
        
        if not has_items:
            empty_label = tk.Label(cart_content_frame, text="Корзина пуста 😿\nДобавьте что-нибудь из меню!", 
                                  bg='#f8f3e9', fg='#654321', font=('Arial', 18))
            empty_label.pack(pady=80)
        
        # Order summary
        summary_frame = tk.Frame(self.scrollable_frame, bg='#e8d8b9', relief=tk.RAISED, borderwidth=3)
        summary_frame.pack(fill='x', pady=30, padx=100)
        
        discount_amount = total * (discount / 100)
        final_total = total - discount_amount
        
        summary_text = f"""
        📋 Позиций в заказе: {len([i for i in self.selected_items.values() if i['quantity'] > 0])}
        💰 Сумма заказа: {total}₽
        🎁 Ваша скидка: {discount}% ({discount_amount:.0f}₽)
        💵 Итого к оплате: {final_total:.0f}₽
        """
        
        if discount > 0:
            summary_text += f"\n✅ Скидка применена! Спасибо за {total_orders if 'total_orders' in locals() else 0} заказов!"
        
        summary_label = tk.Label(summary_frame, text=summary_text, 
                                bg='#e8d8b9', fg='#654321', font=('Arial', 16), justify='left')
        summary_label.pack(pady=20, padx=20)
        
        # Buttons
        button_frame = tk.Frame(self.scrollable_frame, bg='#f8f3e9')
        button_frame.pack(pady=30)
        
        if has_items:
            order_btn = tk.Button(button_frame, text="ОФОРМИТЬ ЗАКАЗ 🐾", 
                                bg='#8b4513', fg='white', font=('Arial', 18, 'bold'),
                                padx=30, pady=15, command=self.make_order)
            order_btn.pack(side='left', padx=20)
        
        clear_btn = tk.Button(button_frame, text="🗑️ Очистить корзину", 
                            bg='#d2691e', fg='white', font=('Arial', 16, 'bold'),
                            padx=25, pady=12, command=self.clear_cart)
        clear_btn.pack(side='left', padx=20)
        
        continue_btn = tk.Button(button_frame, text="🛍️ Продолжить покупки", 
                               bg='#654321', fg='white', font=('Arial', 16, 'bold'),
                               padx=25, pady=12, command=self.show_menu_page)
        continue_btn.pack(side='left', padx=20)
    
    def update_cart_quantity(self, item_name, change):
        if item_name in self.selected_items:
            new_quantity = self.selected_items[item_name]['quantity'] + change
            if new_quantity >= 0:
                self.selected_items[item_name]['quantity'] = new_quantity
                self.show_cart_page()
    
    def remove_from_cart(self, item_name):
        if item_name in self.selected_items:
            self.selected_items[item_name]['quantity'] = 0
            self.show_cart_page()
    
    def clear_cart(self):
        for item_data in self.selected_items.values():
            item_data['quantity'] = 0
        self.show_cart_page()
    
    def make_order(self):
        ordered_items = []
        total = 0
        
        for item_name, data in self.selected_items.items():
            if data['quantity'] > 0:
                ordered_items.append((item_name, data['quantity'], data['price']))
                total += data['price'] * data['quantity']
        
        if not ordered_items:
            messagebox.showwarning("Пустой заказ", "Выберите хотя бы один товар!")
            return
        
        # Get user discount
        user_info = self.db.get_user_info(self.user_id)
        discount = user_info[3] if user_info else 0
        
        order_id, discount_amount, final_price = self.db.create_order(
            self.user_id, self.username, ordered_items, total, discount
        )
        
        self.show_receipt(order_id, ordered_items, total, discount, discount_amount, final_price)
        self.selected_items = {}
        
    def show_receipt(self, order_id, items, total, discount, discount_amount, final_price):
        receipt_window = tk.Toplevel(self.root)
        receipt_window.title("Чек заказа")
        receipt_window.geometry("500x700")
        receipt_window.configure(bg='white')
        receipt_window.resizable(False, False)
        
        # Receipt header
        header_frame = tk.Frame(receipt_window, bg='white')
        header_frame.pack(fill='x', padx=30, pady=30)
        
        tk.Label(header_frame, text="🐱 Purrfect Cafe 🐱", 
                bg='white', fg='black', font=('Arial', 20, 'bold')).pack()
        tk.Label(header_frame, text="Чек заказа", 
                bg='white', fg='black', font=('Arial', 16, 'bold')).pack(pady=10)
        tk.Label(header_frame, text="=" * 40, 
                bg='white', fg='black', font=('Courier', 10)).pack(pady=5)
        
        # Order info
        info_frame = tk.Frame(receipt_window, bg='white')
        info_frame.pack(fill='x', padx=30, pady=10)
        
        tk.Label(info_frame, text=f"Номер заказа: #{order_id:06d}", 
                bg='white', fg='black', font=('Courier', 12)).pack(anchor='w')
        tk.Label(info_frame, text=f"Клиент: {self.username}", 
                bg='white', fg='black', font=('Courier', 12)).pack(anchor='w')
        tk.Label(info_frame, text=f"Дата: {datetime.now().strftime('%d.%m.%Y %H:%M')}", 
                bg='white', fg='black', font=('Courier', 12)).pack(anchor='w')
        tk.Label(info_frame, text="-" * 40, 
                bg='white', fg='black', font=('Courier', 10)).pack(pady=5)
        
        # Items
        items_frame = tk.Frame(receipt_window, bg='white')
        items_frame.pack(fill='x', padx=30, pady=10)
        
        for item_name, quantity, price in items:
            item_frame = tk.Frame(items_frame, bg='white')
            item_frame.pack(fill='x', pady=2)
            
            tk.Label(item_frame, text=f"{item_name[:25]:25}", 
                    bg='white', fg='black', font=('Courier', 11), anchor='w').pack(side='left')
            
            tk.Label(item_frame, text=f"{quantity} x {price} = {quantity * price}₽", 
                    bg='white', fg='black', font=('Courier', 11)).pack(side='right')
        
        tk.Label(items_frame, text="-" * 40, 
                bg='white', fg='black', font=('Courier', 10)).pack(pady=10)
        
        # Totals
        total_frame = tk.Frame(receipt_window, bg='white')
        total_frame.pack(fill='x', padx=30, pady=10)
        
        tk.Label(total_frame, text=f"Сумма:".ljust(15), 
                bg='white', fg='black', font=('Courier', 12)).pack(anchor='w')
        tk.Label(total_frame, text=f"{total}₽".rjust(25), 
                bg='white', fg='black', font=('Courier', 12)).pack(anchor='e')
        
        if discount > 0:
            tk.Label(total_frame, text=f"Скидка {discount}%:", 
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
        
        # Footer
        footer_frame = tk.Frame(receipt_window, bg='white')
        footer_frame.pack(fill='x', padx=30, pady=20)
        
        tk.Label(footer_frame, text="Спасибо за заказ! 🐱", 
                bg='white', fg='black', font=('Courier', 12)).pack()
        tk.Label(footer_frame, text="Заказ будет готов через 15 минут", 
                bg='white', fg='black', font=('Courier', 11)).pack(pady=5)
        
        close_btn = tk.Button(receipt_window, text="Закрыть чек", 
                            bg='#8b4513', fg='white', font=('Arial', 14, 'bold'),
                            padx=25, pady=12, command=receipt_window.destroy)
        close_btn.pack(pady=20)
        
        messagebox.showinfo("Заказ принят!", f"Заказ #{order_id:06d} успешно оформлен!")
    
    def show_profile_page(self):
        self.clear_content()
        
        profile_label = tk.Label(self.scrollable_frame, text="👤 Ваш профиль", 
                                bg='#f8f3e9', fg='#8b4513', font=('Arial', 30, 'bold'))
        profile_label.pack(pady=30)
        
        user_info = self.db.get_user_info(self.user_id)
        if user_info:
            username, total_orders, total_spent, discount = user_info
            
            # User card
            user_card = tk.Frame(self.scrollable_frame, bg='white', relief=tk.RAISED, borderwidth=3)
            user_card.pack(fill='x', pady=20, padx=100)
            
            user_info_frame = tk.Frame(user_card, bg='white')
            user_info_frame.pack(fill='both', expand=True, padx=40, pady=30)
            
            tk.Label(user_info_frame, text=f"🐱 {username}", 
                    bg='white', fg='#8b4513', font=('Arial', 24, 'bold')).grid(row=0, column=0, sticky='w', pady=10, columnspan=2)
            
            stats = [
                (f"🛍️ Всего заказов: {total_orders}", 1, 0),
                (f"💰 Потрачено всего: {total_spent:.0f}₽", 1, 1),
                (f"🎁 Текущая скидка: {discount}%", 2, 0),
                (f"⭐ Статус: {'💎 Постоянный гость' if total_orders >= 5 else '🌟 Новый гость'}", 2, 1)
            ]
            
            for i, (text, row, col) in enumerate(stats):
                stat_label = tk.Label(user_info_frame, text=text, 
                                     bg='white', fg='#654321', font=('Arial', 14))
                stat_label.grid(row=row, column=col, sticky='w', pady=12, padx=20)
            
            if total_orders < 5:
                tk.Label(user_info_frame, text=f"До скидки 5% осталось: {5 - total_orders} заказ(ов)", 
                        bg='white', fg='#d2691e', font=('Arial', 12, 'bold')).grid(row=3, column=0, columnspan=2, pady=20)
            
            button_frame = tk.Frame(user_info_frame, bg='white')
            button_frame.grid(row=4, column=0, columnspan=2, pady=20)
            
            history_btn = tk.Button(button_frame, text="📜 История заказов", 
                                  bg='#8b4513', fg='white', font=('Arial', 14, 'bold'),
                                  padx=25, pady=12, command=self.show_order_history)
            history_btn.pack(side='left', padx=10)
            
            # Recent orders
            recent_label = tk.Label(self.scrollable_frame, text="📝 Недавние заказы", 
                                   bg='#f8f3e9', fg='#8b4513', font=('Arial', 24, 'bold'))
            recent_label.pack(pady=30)
            
            orders = self.db.get_user_orders(self.user_id, 3)
            
            if orders:
                orders_per_row = 3
                row_frame = tk.Frame(self.scrollable_frame, bg='#f8f3e9')
                row_frame.pack(pady=20)
                
                for i, order in enumerate(orders):
                    if i % orders_per_row == 0 and i > 0:
                        row_frame = tk.Frame(self.scrollable_frame, bg='#f8f3e9')
                        row_frame.pack(pady=20)
                    
                    # Используем методы-хелперы для доступа к данным
                    order_id = order[0] if len(order) > 0 else 0
                    items_str = order[3] if len(order) > 3 else ""
                    final_price = float(order[6]) if len(order) > 6 else 0.0
                    status = order[7] if len(order) > 7 else ""
                    order_time = order[8] if len(order) > 8 else ""
                    
                    items = len(items_str.split(';')) if items_str else 0
                    
                    order_card = tk.Frame(row_frame, bg='white', relief=tk.RIDGE, borderwidth=2, width=350, height=180)
                    order_card.pack(side='left', padx=20)
                    order_card.pack_propagate(False)
                    
                    tk.Label(order_card, text=f"📅 {order_time[:10] if order_time else ''}", 
                            bg='white', fg='#d2691e', font=('Arial', 16, 'bold')).pack(pady=(20, 10))
                    
                    tk.Label(order_card, text=f"Заказ #{order_id:06d}", 
                            bg='white', fg='#8b4513', font=('Arial', 14)).pack(pady=5)
                    
                    tk.Label(order_card, text=f"Позиций: {items}", 
                            bg='white', fg='#654321', font=('Arial', 12)).pack(pady=5)
                    
                    tk.Label(order_card, text=f"Итого: {final_price:.0f}₽", 
                            bg='white', fg='#8b4513', font=('Arial', 16, 'bold')).pack(pady=10)
                    
                    status_text = {
                        'pending': '⏳ В ожидании',
                        'preparing': '👨‍🍳 Готовится',
                        'ready': '✅ Готов',
                        'archived': '📁 В архиве'
                    }.get(status, status)
                    
                    tk.Label(order_card, text=status_text, 
                            bg='white', fg='#654321', font=('Arial', 12)).pack(pady=5)
            else:
                tk.Label(self.scrollable_frame, text="У вас пока нет заказов 😿\nСделайте первый заказ в меню! 🐱", 
                        bg='#f8f3e9', fg='#654321', font=('Arial', 18)).pack(pady=50)
    
    def show_order_history(self):
        history_window = tk.Toplevel(self.root)
        history_window.title("📜 История заказов")
        history_window.geometry("800x600")
        history_window.configure(bg='#f8f3e9')
        
        tk.Label(history_window, text="📜 История заказов", 
                bg='#f8f3e9', fg='#8b4513', font=('Arial', 24, 'bold')).pack(pady=20)
        
        orders = self.db.get_user_orders(self.user_id)
        
        if orders:
            canvas = tk.Canvas(history_window, bg='#f8f3e9', highlightthickness=0)
            scrollbar = ttk.Scrollbar(history_window, orient="vertical", command=canvas.yview)
            scrollable_frame = tk.Frame(canvas, bg='#f8f3e9')
            
            scrollable_frame.bind(
                "<Configure>",
                lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
            )
            
            canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)
            
            for order in orders:
                order_id = order[0] if len(order) > 0 else 0
                items_str = order[3] if len(order) > 3 else ""
                total_price = float(order[4]) if len(order) > 4 else 0.0
                discount_amount = float(order[5]) if len(order) > 5 else 0.0
                final_price = float(order[6]) if len(order) > 6 else 0.0
                status = order[7] if len(order) > 7 else ""
                order_time = order[8] if len(order) > 8 else ""
                
                order_card = tk.Frame(scrollable_frame, bg='white', relief=tk.RIDGE, borderwidth=2)
                order_card.pack(fill='x', padx=50, pady=10)
                
                tk.Label(order_card, text=f"📅 {order_time[:19] if order_time else ''} | Заказ #{order_id:06d}", 
                        bg='white', fg='#d2691e', font=('Arial', 16, 'bold')).pack(anchor='w', padx=20, pady=10)
                
                if items_str:
                    items = items_str.split(';')
                    for item_str in items[:3]:
                        if ':' in item_str:
                            name, quantity, price = item_str.split(':')
                            tk.Label(order_card, text=f"• {name} x{quantity} = {int(quantity) * int(price)}₽", 
                                    bg='white', fg='#654321', font=('Arial', 12)).pack(anchor='w', padx=30)
                    
                    if len(items) > 3:
                        tk.Label(order_card, text=f"• ... и еще {len(items)-3} позиций", 
                                bg='white', fg='#654321', font=('Arial', 12)).pack(anchor='w', padx=30)
                
                tk.Label(order_card, text=f"💰 Итого: {final_price:.0f}₽ (скидка: {discount_amount:.0f}₽)", 
                        bg='white', fg='#8b4513', font=('Arial', 14, 'bold')).pack(anchor='w', padx=20, pady=10)
            
            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
        else:
            tk.Label(history_window, text="У вас пока нет заказов 😿", 
                    bg='#f8f3e9', fg='#654321', font=('Arial', 18)).pack(pady=50)
        
        tk.Button(history_window, text="Закрыть", 
                 bg='#d2691e', fg='white', font=('Arial', 14, 'bold'),
                 padx=25, pady=12, command=history_window.destroy).pack(pady=20)