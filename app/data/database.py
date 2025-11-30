import sqlite3
import hashlib
import os
from datetime import datetime

class Database:
    def __init__(self, db_name="data/sistema_estoque.db"):
        self.db_name = db_name
        self.create_tables()

    def get_connection(self):
        return sqlite3.connect(self.db_name)

    def create_tables(self):
        conn = self.get_connection()
        cursor = conn.cursor()

        # Tabela de Usuários
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                salt TEXT NOT NULL,
                role TEXT DEFAULT 'user',
                created_at TEXT
            )
        ''')

        # Tabela de Categorias
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE
            )
        ''')

        # Tabela de Produtos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT,
                quantity INTEGER NOT NULL DEFAULT 0,
                price REAL NOT NULL DEFAULT 0.0,
                category_id INTEGER,
                min_stock INTEGER DEFAULT 5,
                created_at TEXT,
                updated_at TEXT,
                FOREIGN KEY (category_id) REFERENCES categories (id)
            )
        ''')

        # Tabela de Histórico de Movimentação
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS movement_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER,
                product_name TEXT, -- Snapshot do nome do produto
                type TEXT NOT NULL, -- 'ENTRADA', 'SAIDA', 'AJUSTE', 'EXCLUSAO'
                quantity INTEGER NOT NULL,
                user_id INTEGER,
                timestamp TEXT,
                FOREIGN KEY (product_id) REFERENCES products (id),
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        # Migração: Adicionar coluna product_name se não existir (para bancos existentes)
        try:
            cursor.execute('ALTER TABLE movement_history ADD COLUMN product_name TEXT')
        except sqlite3.OperationalError:
            pass # Coluna já existe

        # Inserir categorias padrão se não existirem
        default_categories = ['Geral', 'Eletrônicos', 'Móveis', 'Limpeza', 'Alimentos']
        for cat in default_categories:
            cursor.execute('INSERT OR IGNORE INTO categories (name) VALUES (?)', (cat,))

        conn.commit()
        conn.close()

    def hash_password(self, password, salt=None):
        if salt is None:
            salt = os.urandom(32).hex()
        
        # Usando PBKDF2 para hash seguro
        key = hashlib.pbkdf2_hmac(
            'sha256',
            password.encode('utf-8'),
            bytes.fromhex(salt),
            100000
        )
        return key.hex(), salt

    def register_user(self, username, password, role='user'):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            password_hash, salt = self.hash_password(password)
            created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            cursor.execute('''
                INSERT INTO users (username, password_hash, salt, role, created_at)
                VALUES (?, ?, ?, ?, ?)
            ''', (username, password_hash, salt, role, created_at))
            
            conn.commit()
            return True, "Usuário cadastrado com sucesso!"
        except sqlite3.IntegrityError:
            return False, "Nome de usuário já existe."
        except Exception as e:
            return False, f"Erro ao cadastrar: {str(e)}"
        finally:
            conn.close()

    def verify_login(self, username, password):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, password_hash, salt, role FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            stored_hash = user[1]
            salt = user[2]
            calculated_hash, _ = self.hash_password(password, salt)
            
            if calculated_hash == stored_hash:
                return True, {"id": user[0], "username": username, "role": user[3]}
        
        return False, None

    def get_all_usernames(self):
        """Retorna lista de todos os usernames cadastrados"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT username FROM users ORDER BY username')
        usernames = [row[0] for row in cursor.fetchall()]
        conn.close()
        return usernames

    # --- Métodos de Produto ---

    def add_product(self, name, description, quantity, price, category_name, user_id=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            # Buscar ID da categoria
            cursor.execute('SELECT id FROM categories WHERE name = ?', (category_name,))
            cat_result = cursor.fetchone()
            category_id = cat_result[0] if cat_result else 1 # 1 = Geral
            
            # Verificar se produto já existe
            cursor.execute('SELECT id, quantity FROM products WHERE name = ?', (name,))
            existing = cursor.fetchone()
            
            if existing:
                # Atualizar existente
                new_qty = existing[1] + int(quantity)
                cursor.execute('''
                    UPDATE products 
                    SET quantity = ?, price = ?, description = ?, updated_at = ?
                    WHERE id = ?
                ''', (new_qty, price, description, now, existing[0]))
                product_id = existing[0]
                action = "ENTRADA (ATUALIZACAO)"
            else:
                # Inserir novo
                cursor.execute('''
                    INSERT INTO products (name, description, quantity, price, category_id, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                ''', (name, description, quantity, price, category_id, now, now))
                product_id = cursor.lastrowid
                action = "ENTRADA (NOVO)"
            
            # Registrar histórico
            if user_id:
                cursor.execute('''
                    INSERT INTO movement_history (product_id, product_name, type, quantity, user_id, timestamp)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (product_id, name, action, quantity, user_id, now))
            
            conn.commit()
            return True, "Produto salvo com sucesso!"
        except Exception as e:
            return False, f"Erro ao salvar produto: {str(e)}"
        finally:
            conn.close()

    def get_all_products(self, search_term=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        query = '''
            SELECT p.id, p.name, p.description, p.quantity, p.price, c.name as category, p.updated_at
            FROM products p
            LEFT JOIN categories c ON p.category_id = c.id
        '''
        
        if search_term:
            query += " WHERE p.name LIKE ? OR p.description LIKE ?"
            params = (f'%{search_term}%', f'%{search_term}%')
            cursor.execute(query, params)
        else:
            cursor.execute(query)
            
        products = cursor.fetchall()
        conn.close()
        return products

    def get_categories(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT name FROM categories')
        cats = [row[0] for row in cursor.fetchall()]
        conn.close()
        return cats

    def register_exit(self, product_id, quantity, user_id=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT name, quantity FROM products WHERE id = ?', (product_id,))
            product = cursor.fetchone()
            
            if not product:
                return False, "Produto não encontrado!"

            name, current_qty = product
            
            if current_qty < quantity:
                return False, "Quantidade insuficiente em estoque!"
            
            new_qty = current_qty - quantity
            now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            cursor.execute('UPDATE products SET quantity = ?, updated_at = ? WHERE id = ?', (new_qty, now, product_id))
            
            if user_id:
                cursor.execute('''
                    INSERT INTO movement_history (product_id, product_name, type, quantity, user_id, timestamp)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (product_id, name, 'SAIDA', quantity, user_id, now))
                
            conn.commit()
            return True, "Saída registrada com sucesso!"
        except Exception as e:
            return False, f"Erro: {str(e)}"
        finally:
            conn.close()

    def delete_product(self, product_id, user_id=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            # Get product info before deleting for history
            cursor.execute('SELECT name, quantity FROM products WHERE id = ?', (product_id,))
            product = cursor.fetchone()
            
            if product:
                name, quantity = product
                now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                
                if user_id:
                     cursor.execute('''
                        INSERT INTO movement_history (product_id, product_name, type, quantity, user_id, timestamp)
                        VALUES (?, ?, ?, ?, ?, ?)
                    ''', (product_id, name, 'EXCLUSAO', quantity, user_id, now))

            cursor.execute('DELETE FROM products WHERE id = ?', (product_id,))
            conn.commit()
            return True, "Produto excluído."
        except Exception as e:
            return False, str(e)
        finally:
            conn.close()

    def get_history(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Agora usamos COALESCE para pegar o nome salvo no histórico se o join falhar ou se tivermos salvo
        # Preferência para o nome salvo no histórico (h.product_name)
        query = '''
            SELECT h.timestamp, COALESCE(h.product_name, p.name), h.type, h.quantity, u.username
            FROM movement_history h
            LEFT JOIN products p ON h.product_id = p.id
            LEFT JOIN users u ON h.user_id = u.id
            ORDER BY h.timestamp DESC
        '''
        
        cursor.execute(query)
        history = cursor.fetchall()
        conn.close()
        return history
            
    def get_dashboard_stats(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        stats = {}
        
        # Total Produtos
        cursor.execute('SELECT SUM(quantity) FROM products')
        stats['total_items'] = cursor.fetchone()[0] or 0
        
        # Valor Total
        cursor.execute('SELECT SUM(quantity * price) FROM products')
        stats['total_value'] = cursor.fetchone()[0] or 0.0
        
        # Produtos com estoque baixo (< 10)
        cursor.execute('SELECT COUNT(*) FROM products WHERE quantity < min_stock')
        stats['low_stock_count'] = cursor.fetchone()[0] or 0
        
        conn.close()
        return stats

    def get_annual_movements(self):
        """Retorna movimentações por mês do ano atual (Jan-Dez)"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # SQLite strftime %m retorna 01-12
        query = '''
            SELECT strftime('%m', timestamp) as month, COUNT(*) as count
            FROM movement_history
            WHERE timestamp IS NOT NULL
            AND strftime('%Y', timestamp) = strftime('%Y', 'now')
            GROUP BY month
            ORDER BY month ASC
        '''
        cursor.execute(query)
        data = cursor.fetchall() # [(01, 10), (02, 5)...]
        conn.close()
        
        # Preencher meses faltantes com 0
        result = [0] * 12
        for row in data:
            idx = int(row[0]) - 1
            if 0 <= idx < 12:
                result[idx] = row[1]
        return result

    def get_monthly_movements_by_week(self):
        """Retorna movimentações por semana do mês atual (Semana 1-5)"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Calcular semana dentro do mês é complexo em SQLite puro.
        # Vamos pegar todos do mês e processar no Python.
        query = '''
            SELECT timestamp
            FROM movement_history
            WHERE timestamp IS NOT NULL
            AND strftime('%Y-%m', timestamp) = strftime('%Y-%m', 'now')
        '''
        cursor.execute(query)
        timestamps = [row[0] for row in cursor.fetchall()]
        conn.close()
        
        # Agrupar por semana (1 a 5 aprox)
        # Assumindo semana começando no dia 1
        weeks = [0] * 5
        for ts_str in timestamps:
            try:
                dt = datetime.strptime(ts_str, '%Y-%m-%d %H:%M:%S')
                day = dt.day
                week_idx = (day - 1) // 7
                if week_idx > 4: week_idx = 4
                weeks[week_idx] += 1
            except:
                pass
                
        return weeks

    def get_weekly_movements_by_day(self):
        """Retorna movimentações por dia da semana atual (Seg-Dom)"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # SQLite strftime %w: 0=Domingo, 1=Segunda... 6=Sábado
        # Queremos Seg(0) a Dom(6)
        query = '''
            SELECT strftime('%w', timestamp) as weekday, COUNT(*) as count
            FROM movement_history
            WHERE timestamp IS NOT NULL
            AND timestamp >= date('now', 'weekday 0', '-7 days') -- Início da semana (domingo passado)
            AND timestamp < date('now', 'weekday 0', '+1 days') -- Até próximo domingo
            GROUP BY weekday
        '''
        cursor.execute(query)
        data = cursor.fetchall()
        conn.close()
        
        # Mapear SQLite (0=Dom, 1=Seg...) para Lista (0=Seg, ... 6=Dom)
        # SQLite: 0(Dom), 1(Seg), 2(Ter), 3(Qua), 4(Qui), 5(Sex), 6(Sab)
        # Target: 0(Seg), 1(Ter), 2(Qua), 3(Qui), 4(Sex), 5(Sab), 6(Dom)
        
        result = [0] * 7
        for row in data:
            sqlite_day = int(row[0])
            # Converter: Se 0(Dom) -> 6. Se 1(Seg) -> 0. Se 2(Ter) -> 1...
            target_idx = (sqlite_day - 1) % 7
            result[target_idx] = row[1]
            
        return result
