# database.py
import sqlite3
from datetime import datetime

class Database:
    def __init__(self):
        self.init_database()
    
    def init_database(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Users table - добавляем все нужные колонки
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                email TEXT,
                phone TEXT,
                total_orders INTEGER DEFAULT 0,
                total_spent REAL DEFAULT 0,
                discount INTEGER DEFAULT 0,
                is_admin BOOLEAN DEFAULT 0,
                registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Menu items table - упрощаем, убираем image
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS menu_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                name TEXT NOT NULL,
                description TEXT,
                price INTEGER NOT NULL,
                is_available BOOLEAN DEFAULT 1
            )
        ''')
        
        # Orders table - полная структура
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                username TEXT NOT NULL,
                items TEXT NOT NULL,
                total_price REAL NOT NULL,
                discount_amount REAL DEFAULT 0,
                final_price REAL NOT NULL,
                status TEXT DEFAULT 'pending',
                order_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        # Проверяем существующие таблицы и добавляем недостающие колонки
        try:
            # Добавляем email если нет
            cursor.execute("PRAGMA table_info(users)")
            columns = [col[1] for col in cursor.fetchall()]
            if 'email' not in columns:
                cursor.execute("ALTER TABLE users ADD COLUMN email TEXT")
            if 'phone' not in columns:
                cursor.execute("ALTER TABLE users ADD COLUMN phone TEXT")
            if 'discount' not in columns:
                cursor.execute("ALTER TABLE users ADD COLUMN discount INTEGER DEFAULT 0")
        except:
            pass
        
        # Create default admin if not exists
        cursor.execute("SELECT * FROM users WHERE username='admin'")
        if not cursor.fetchone():
            cursor.execute(
                "INSERT INTO users (username, password, is_admin) VALUES (?, ?, ?)",
                ('admin', 'admin123', 1)
            )
        
        # Вставляем тестового пользователя для демонстрации
        cursor.execute("SELECT * FROM users WHERE username='testuser'")
        if not cursor.fetchone():
            cursor.execute(
                "INSERT INTO users (username, password, email, phone) VALUES (?, ?, ?, ?)",
                ('testuser', 'test123', 'test@example.com', '+79991234567')
            )
        
        # Insert default menu items if empty
        cursor.execute("SELECT COUNT(*) FROM menu_items")
        if cursor.fetchone()[0] == 0:
            default_items = [
                ('☕ Напитки', 'Эспрессо', 'Классический крепкий кофе', 180),
                ('☕ Напитки', 'Капучино', 'Кофе с молочной пенкой', 220),
                ('☕ Напитки', 'Латте', 'Нежный кофе с молоком', 240),
                ('☕ Напитки', 'Вкусненький американо', 'Только для Иванова Егора', 10),
                ('☕ Напитки', 'Чай черный', 'Ароматный черный чай', 150),
                ('☕ Напитки', 'Какао', 'Густой шоколадный напиток', 200),
                ('☕ Напитки', 'Лимонад', 'Ягодный освежающий', 250),
                ('🍰 Десерты', 'Тирамису', 'Итальянский с кофе', 320),
                ('🍰 Десерты', 'Чизкейк', 'Нью-Йорк классический', 280),
                ('🍰 Десерты', 'Макарон', 'Ассорти французское', 180),
                ('🍰 Десерты', 'Круассан', 'Шоколадный слоеный', 190),
                ('🍰 Десерты', 'Медовик', 'Торт с медовыми коржами', 250),
                ('🍰 Десерты', 'Панна котта', 'Итальянский сливочный', 220),
                ('🥪 Еда', 'Сэндвич', 'С индейкой и овощами', 320),
                ('🥪 Еда', 'Брускетта', 'С авокадо и томатами', 280),
                ('🥪 Еда', 'Сырная тарелка', 'Ассорти с орехами', 450),
                ('🥪 Еда', 'Салат Цезарь', 'Классический с курицей', 350),
                ('🥪 Еда', 'Паста', 'Карбонара с беконом', 420),
                ('🍱 Комбо', 'Завтрак кошатника', 'Кофе + круассан', 550),
                ('🍱 Комбо', 'Обед у камина', 'Паста + салат', 750),
                ('🍱 Комбо', 'Сладкий перерыв', 'Кофе + десерт', 450)
            ]
            cursor.executemany(
                "INSERT INTO menu_items (category, name, description, price) VALUES (?, ?, ?, ?)",
                default_items
            )
        
        conn.commit()
        conn.close()
        
        # Отладочный вывод
        self.debug_tables()
    
    def debug_tables(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        print("\n=== ОТЛАДКА БАЗЫ ДАННЫХ ===")
        
        for table in ['users', 'menu_items', 'orders']:
            cursor.execute(f"PRAGMA table_info({table})")
            columns = cursor.fetchall()
            print(f"\nСтруктура таблицы {table}:")
            for col in columns:
                print(f"  {col[1]} ({col[2]})")
            
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            count = cursor.fetchone()[0]
            print(f"  Записей: {count}")
            
            if count > 0:
                cursor.execute(f"SELECT * FROM {table} LIMIT 1")
                sample = cursor.fetchone()
                print(f"  Пример записи: {sample}")
                print(f"  Количество полей: {len(sample)}")
        
        conn.close()
        print("==========================\n")
    
    def get_connection(self):
        return sqlite3.connect('cat_cafe.db')
    
    def authenticate_user(self, username, password):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, is_admin FROM users WHERE username=? AND password=?",
            (username, password)
        )
        result = cursor.fetchone()
        conn.close()
        return result
    
    def register_user(self, username, password, email=None, phone=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO users (username, password, email, phone) VALUES (?, ?, ?, ?)",
                (username, password, email, phone)
            )
            user_id = cursor.lastrowid
            conn.commit()
            conn.close()
            return user_id, True
        except sqlite3.IntegrityError:
            conn.close()
            return None, False
    
    def get_user_info(self, user_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT username, total_orders, total_spent, discount FROM users WHERE id=?",
            (user_id,)
        )
        result = cursor.fetchone()
        conn.close()
        return result
    
    def get_user_full_info(self, user_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT username, email, phone, total_orders, total_spent, discount FROM users WHERE id=?",
            (user_id,)
        )
        result = cursor.fetchone()
        conn.close()
        return result
    
    def update_user_discount(self, user_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT total_orders FROM users WHERE id=?", (user_id,))
        total_orders = cursor.fetchone()[0]
        
        discount = 5 if total_orders >= 5 else 0
        
        cursor.execute(
            "UPDATE users SET discount=? WHERE id=?",
            (discount, user_id)
        )
        conn.commit()
        conn.close()
        return discount
    
    def get_menu_items(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, category, name, description, price FROM menu_items WHERE is_available=1 ORDER BY category, name")
        items = cursor.fetchall()
        conn.close()
        return items
    
    def create_order(self, user_id, username, items, total_price, discount):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        items_str = ";".join([f"{name}:{quantity}:{price}" for name, quantity, price in items])
        discount_amount = total_price * (discount / 100)
        final_price = total_price - discount_amount
        
        cursor.execute(
            """INSERT INTO orders (user_id, username, items, total_price, discount_amount, final_price, status) 
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (user_id, username, items_str, total_price, discount_amount, final_price, 'pending')
        )
        order_id = cursor.lastrowid
        
        cursor.execute(
            "UPDATE users SET total_orders = total_orders + 1, total_spent = total_spent + ? WHERE id=?",
            (final_price, user_id)
        )
        
        conn.commit()
        conn.close()
        
        self.update_user_discount(user_id)
        
        return order_id, discount_amount, final_price
    
    def get_user_orders(self, user_id, limit=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        query = "SELECT * FROM orders WHERE user_id=? ORDER BY order_time DESC"
        if limit:
            query += f" LIMIT {limit}"
        cursor.execute(query, (user_id,))
        orders = cursor.fetchall()
        conn.close()
        return orders
    
    def get_all_orders(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM orders ORDER BY order_time DESC")
        orders = cursor.fetchall()
        conn.close()
        return orders
    
    def update_order_status(self, order_id, status):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE orders SET status=? WHERE id=?",
            (status, order_id)
        )
        conn.commit()
        conn.close()
    
    def archive_order(self, order_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE orders SET status='archived' WHERE id=?",
            (order_id,)
        )
        conn.commit()
        conn.close()
    
    def get_order_details(self, order_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM orders WHERE id=?", (order_id,))
        order = cursor.fetchone()
        conn.close()
        return order


    def get_all_users(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, username, email, phone, total_orders, total_spent, discount, is_admin, registration_date FROM users ORDER BY registration_date DESC"
        )
        users = cursor.fetchall()
        conn.close()
        return users