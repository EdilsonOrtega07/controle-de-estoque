"""
Sistema Integrado de Login e Gestão de Produtos
Criado por: Edilson Ortega
"""

import sys
import platform
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
import os
import webbrowser
import shutil
from spellchecker import SpellChecker

print(f"Python version: {sys.version}")
print(f"Python path: {sys.executable}")

class LoginSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Login")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        
        # Variável para controlar se o login foi bem-sucedido
        self.login_successful = False
        
        # Configurar o que acontece quando o usuário clica no X da janela
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        
        # Main frame with thicker black border
        self.frame = tk.Frame(
            self.root,
            bg="#2A0044",  # Dark purple
            highlightbackground="black",
            highlightthickness=20
        )
        self.frame.place(relx=0, rely=0, relwidth=1, relheight=1)
        
        # Title
        self.title_label = tk.Label(
            self.frame, 
            text="Login de Usuário", 
            font=("Helvetica", 16, "bold"),
            bg="#2A0044",
            fg="white"
        )
        self.title_label.pack(pady=20)
        
        # Username field
        self.username_label = tk.Label(
            self.frame, 
            text="Usuário:",
            font=("Helvetica", 10),
            bg="#2A0044",
            fg="white"
        )
        self.username_label.pack()
        self.username_entry = ttk.Entry(self.frame, width=30)
        self.username_entry.pack(pady=5)
        
        # Password field
        self.password_label = tk.Label(
            self.frame, 
            text="Senha:",
            font=("Helvetica", 10),
            bg="#2A0044",
            fg="white"
        )
        self.password_label.pack()
        self.password_entry = ttk.Entry(self.frame, width=30, show="*")
        self.password_entry.pack(pady=5)
        
        # Style for buttons
        style = ttk.Style()
        style.configure('Custom.TButton', padding=5)
        
        # Login button
        self.login_button = ttk.Button(
            self.frame, 
            text="Entrar",
            command=self.verify_login,
            style='Custom.TButton'
        )
        self.login_button.pack(pady=20)
        
        # Register button
        self.register_button = ttk.Button(
            self.frame,
            text="Cadastrar Nova Conta",
            command=self.open_register_window,
            style='Custom.TButton'
        )
        self.register_button.pack()
        
        # Create database
        self.create_db()
    
    def on_close(self):
        """Executado quando o usuário clica no X da janela"""
        if messagebox.askokcancel("Sair", "Deseja realmente sair do sistema?"):
            self.root.destroy()
            sys.exit()  # Encerra completamente o programa
    
    def create_db(self):
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()
        
    def verify_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if username == "" or password == "":
            messagebox.showerror("Erro", "Por favor, preencha todos os campos!")
            return
        
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?",
                      (username, password))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            self.login_successful = True
            messagebox.showinfo("Sucesso", "Login realizado com sucesso!")
            self.root.destroy()  # Fecha a janela de login
        else:
            messagebox.showerror("Erro", "Usuário ou senha inválidos!")
            
    def open_register_window(self):
        register_window = tk.Toplevel(self.root)
        register_window.title("Cadastro de Usuário")
        register_window.geometry("300x400")
        register_window.resizable(False, False)
        
        # Register window frame with thicker border
        frame = tk.Frame(
            register_window,
            bg="#2A0044",
            highlightbackground="black",
            highlightthickness=10
        )
        frame.place(relx=0, rely=0, relwidth=1, relheight=1)
        title_label = tk.Label(
            frame,
            text="Cadastro de Usuário",
            font=("Helvetica", 16, "bold"),
            bg="#2A0044",
            fg="white"
        )
        title_label.pack(pady=20)
        
        username_label = tk.Label(
            frame,
            text="Usuário:",
            font=("Helvetica", 10),
            bg="#2A0044",
            fg="white"
        )
        username_label.pack()
        username_entry = ttk.Entry(frame, width=30)
        username_entry.pack(pady=5)
        
        password_label = tk.Label(
            frame,
            text="Senha:",
            font=("Helvetica", 10),
            bg="#2A0044",
            fg="white"
        )
        password_label.pack()
        password_entry = ttk.Entry(frame, width=30, show="*")
        password_entry.pack(pady=5)
        
        confirm_label = tk.Label(
            frame,
            text="Confirmar Senha:",
            font=("Helvetica", 10),
            bg="#2A0044",
            fg="white"
        )
        confirm_label.pack()
        confirm_entry = ttk.Entry(frame, width=30, show="*")
        confirm_entry.pack(pady=5)
        
        def register_user():
            username = username_entry.get()
            password = password_entry.get()
            confirm = confirm_entry.get()
            
            if not all([username, password, confirm]):
                messagebox.showerror("Erro", "Preencha todos os campos!")
                return
                
            if password != confirm:
                messagebox.showerror("Erro", "As senhas não coincidem!")
                return
                
            conn = sqlite3.connect('users.db')
            cursor = conn.cursor()
            try:
                cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                             (username, password))
                conn.commit()
                messagebox.showinfo("Sucesso", "Usuário cadastrado com sucesso!")
                register_window.destroy()
            except sqlite3.IntegrityError:
                messagebox.showerror("Erro", "Nome de usuário já existe!")
            finally:
                conn.close()
        
        register_button = ttk.Button(
            frame,
            text="Cadastrar",
            command=register_user,
            style='Custom.TButton'
        )
        register_button.pack(pady=20)

class SistemaGestaoProdutos:
    def __init__(self, root):
        try:
            self.root = root
            self.root.title("Sistema de Gestão de Produtos")
            self.root.geometry("800x600")
            
            # Configurar cores
            self.root.configure(bg='black')
            
            # Frame com borda preta
            self.frame_borda = tk.Frame(self.root, bg='black', padx=20, pady=20)
            self.frame_borda.pack(expand=True, fill='both', padx=30, pady=30)

            # Frame principal com fundo roxo escuro
            self.frame_principal = tk.Frame(self.frame_borda, bg='#663399')  # Rebecca Purple
            self.frame_principal.pack(expand=True, fill='both')

            # Frame para data e hora
            self.frame_data_hora = tk.Frame(self.frame_principal, bg='black')
            self.frame_data_hora.pack(pady=10, padx=10, fill='x')

            # Label para data
            self.label_data = ttk.Label(
                self.frame_data_hora,
                text="Data: DD/MM/YYYY",
                style='TLabel',
                font=('Arial', 10, 'bold')
            )
            self.label_data.pack(side='left', padx=10)

            # Frame para o título
            frame_titulo = tk.Frame(self.frame_data_hora, bg='#0000FF', padx=50, pady=5)
            frame_titulo.pack(side='left', expand=True)

            # Título
            ttk.Label(
                frame_titulo,
                text="Controle de Produtos",
                style='TLabel',
                font=('Arial', 20, 'bold')
            ).pack()

            # Label para hora
            self.label_hora = ttk.Label(
                self.frame_data_hora,
                text="Hora: HH:MM:SS",
                style='TLabel',
                font=('Arial', 10, 'bold')
            )
            self.label_hora.pack(side='right', padx=10)

            # Iniciar atualização de data e hora
            self.atualizar_data_hora()
            
            # Frame para campos de entrada
            self.frame_campos = tk.Frame(self.frame_principal, bg='black')
            self.frame_campos.pack(pady=20, padx=10)
            
            # Estilo para widgets
            style = ttk.Style()
            style.configure('TLabel', background='black', foreground='white')
            style.configure('TEntry', fieldbackground='#FFE4E1')
            style.configure('TButton', background='#C71585')
            
            # Estilo especial para botões
            style.configure('Entrada.TButton', background='#2E8B57')  # Verde
            style.configure('Saida.TButton', background='#DC143C')    # Vermelho
            
            # Configurar estilo da tabela com fundo preto e texto branco
            style.configure('Treeview', 
                background='black',
                fieldbackground='black',
                foreground='white'
            )
            style.configure('Treeview.Heading',
                background='#00FFFF',  # Cyan color
                foreground='black',    # Black text for better contrast
                relief='flat'
            )
            style.map('Treeview',
                background=[('selected', '#404040')],
                foreground=[('selected', 'white')]
            )
            style.map('Treeview.Heading',
                background=[('active', '#00CCCC')],  # Darker cyan for hover
                foreground=[('active', 'black')]
            )

            # Estilo para linhas de entrada e saída
            style.configure('Treeview.Entrada',
                background='#2E8B57',  # Verde
                foreground='white'
            )
            style.configure('Treeview.Saida',
                background='#DC143C',  # Vermelho
                foreground='white'
            )

            # Estilo especial para a coluna ID
            style.configure('Treeview.ID',
                background='#00FFFF',  # Cyan
                foreground='black'     # Black text for better contrast
            )

            # Configurar grid do frame_campos
            self.frame_campos.grid_columnconfigure(1, weight=1)
            self.frame_campos.grid_columnconfigure(3, weight=1)

            # Initialize spell checker
            self.spell = SpellChecker(language='pt')
            
            # Create overlay window for spell suggestions
            self.overlay_window = None
            self.current_entry = None
            self.suggestion_buttons = []

            # Campos de entrada com texto branco - Primeira coluna
            ttk.Label(self.frame_campos, text="Nome do Produto:", style='TLabel').grid(row=0, column=0, padx=10, pady=5, sticky='e')
            self.nome_produto = ttk.Entry(self.frame_campos, width=30)
            self.nome_produto.grid(row=0, column=1, padx=10, pady=5, sticky='w')
            
            # Bind spell check to all entry fields
            self.nome_produto.bind('<KeyRelease>', self.verificar_ortografia)
            self.nome_produto.bind('<FocusOut>', self.fechar_overlay)
            
            ttk.Label(self.frame_campos, text="Quantidade:", style='TLabel').grid(row=0, column=2, padx=10, pady=5, sticky='e')
            self.quantidade = ttk.Entry(self.frame_campos, width=30)
            self.quantidade.grid(row=0, column=3, padx=10, pady=5, sticky='w')
            self.quantidade.bind('<FocusOut>', self.fechar_overlay)

            # Segunda linha
            ttk.Label(self.frame_campos, text="Descrição:", style='TLabel').grid(row=1, column=0, padx=10, pady=5, sticky='e')
            self.descricao = ttk.Entry(self.frame_campos, width=30)
            self.descricao.grid(row=1, column=1, padx=10, pady=5, sticky='w')
            self.descricao.bind('<KeyRelease>', self.verificar_ortografia)
            self.descricao.bind('<FocusOut>', self.fechar_overlay)

            ttk.Label(self.frame_campos, text="Preço:", style='TLabel').grid(row=1, column=2, padx=10, pady=5, sticky='e')
            self.preco = ttk.Entry(self.frame_campos, width=30)
            self.preco.grid(row=1, column=3, padx=10, pady=5, sticky='w')
            self.preco.bind('<FocusOut>', self.fechar_overlay)

            # Frame para botões
            self.frame_botoes = tk.Frame(self.frame_principal, bg='#663399')
            self.frame_botoes.pack(pady=10)

            # Botões
            ttk.Button(
                self.frame_botoes, 
                text="Adicionar Entrada", 
                command=self.adicionar_entrada,
                style='Entrada.TButton'
            ).grid(row=0, column=0, padx=10)
            
            ttk.Button(
                self.frame_botoes, 
                text="Registrar Saída", 
                command=self.registrar_saida,
                style='Saida.TButton'
            ).grid(row=0, column=1, padx=10)

            ttk.Button(
                self.frame_botoes,
                text="Deletar Produto",
                command=self.deletar_produto,
                style='Saida.TButton'
            ).grid(row=0, column=2, padx=10)

            # Frame para tabela
            self.frame_tabela = tk.Frame(self.frame_principal, bg='#663399')
            self.frame_tabela.pack(pady=10, padx=10, fill='both', expand=True)

            # Frame para pesquisa
            self.frame_pesquisa = tk.Frame(self.frame_tabela, bg='#663399')
            self.frame_pesquisa.pack(fill='x', pady=(0, 10))

            # Campo de pesquisa
            ttk.Label(
                self.frame_pesquisa,
                text="Pesquisar Produto:",
                style='TLabel',
                font=('Arial', 10, 'bold')
            ).pack(side='left', padx=5)

            self.campo_pesquisa = ttk.Entry(self.frame_pesquisa, width=30)
            self.campo_pesquisa.pack(side='left', padx=5)
            self.campo_pesquisa.bind('<KeyRelease>', self.pesquisar_produto)
            self.campo_pesquisa.bind('<KeyRelease>', self.verificar_ortografia)
            self.campo_pesquisa.bind('<FocusOut>', self.fechar_overlay)

            # Botão de limpar pesquisa
            ttk.Button(
                self.frame_pesquisa,
                text="Limpar",
                command=self.limpar_pesquisa,
                style='TButton'
            ).pack(side='left', padx=5)

            # Botão de baixar relatório
            ttk.Button(
                self.frame_pesquisa,
                text="Baixar Relatório",
                command=self.gerar_relatorio,
                style='TButton'
            ).pack(side='right', padx=5)

            # Tabela de produtos
            self.tree = ttk.Treeview(self.frame_tabela, columns=("ID", "Nome", "Descrição", "Quantidade", "Preço", "Data Cadastro", "Hora Cadastro", "Tipo"), show="headings")
            self.tree.pack(side='left', fill='both', expand=True)

            # Adicionar evento de seleção na tabela
            self.tree.bind('<<TreeviewSelect>>', self.preencher_campos_produto)

            # Configurar colunas
            self.tree.heading("ID", text="ID")
            self.tree.heading("Nome", text="Nome")
            self.tree.heading("Descrição", text="Descrição")
            self.tree.heading("Quantidade", text="Quantidade")
            self.tree.heading("Preço", text="Preço")
            self.tree.heading("Data Cadastro", text="Data Cadastro")
            self.tree.heading("Hora Cadastro", text="Hora Cadastro")
            self.tree.heading("Tipo", text="Tipo")

            # Configurar largura das colunas
            self.tree.column("ID", width=50)
            self.tree.column("Nome", width=150)
            self.tree.column("Descrição", width=200)
            self.tree.column("Quantidade", width=100)
            self.tree.column("Preço", width=100)
            self.tree.column("Data Cadastro", width=150)
            self.tree.column("Hora Cadastro", width=150)
            self.tree.column("Tipo", width=100)

            # Adicionar scrollbar
            scrollbar = ttk.Scrollbar(self.frame_tabela, orient=tk.VERTICAL, command=self.tree.yview)
            scrollbar.pack(side='right', fill='y')
            self.tree.configure(yscrollcommand=scrollbar.set)

            # Frame para calculadora de totais
            self.frame_calculadora = tk.Frame(self.frame_principal, bg='black')
            self.frame_calculadora.pack(pady=10, padx=10, fill='x')

            # Frame para total de produtos
            frame_total_produtos = tk.Frame(self.frame_calculadora, bg='black', padx=15, pady=10)
            frame_total_produtos.pack(side='left', padx=10)

            # Label para total de produtos
            self.label_total_quantidade = ttk.Label(
                frame_total_produtos, 
                text="Total de Produtos: 0",
                style='TLabel',
                font=('Arial', 12, 'bold')
            )
            self.label_total_quantidade.pack()

            # Frame para valor total
            frame_valor_total = tk.Frame(self.frame_calculadora, bg='black', padx=15, pady=10)
            frame_valor_total.pack(side='right', padx=10)

            # Label para valor total
            self.label_total_valor = ttk.Label(
                frame_valor_total, 
                text="Valor Total: R$ 0,00",
                style='TLabel',
                font=('Arial', 12, 'bold')
            )
            self.label_total_valor.pack()

            # Criar banco de dados
            self.criar_banco_dados()
            
            # Atualizar tabela
            self.atualizar_tabela()
            
            print("Programa iniciado com sucesso!")
            
        except Exception as e:
            print(f"Erro ao inicializar o programa: {str(e)}")
            raise

    def criar_banco_dados(self):
        conn = sqlite3.connect('produtos.db')
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                descricao TEXT,
                quantidade INTEGER NOT NULL,
                preco REAL NOT NULL,
                data_cadastro TEXT,
                hora_cadastro TEXT,
                tipo_movimentacao TEXT
            )
        ''')
        conn.commit()
        conn.close()

    def adicionar_entrada(self):
        try:
            nome = self.nome_produto.get()
            descricao = self.descricao.get()
            quantidade = int(self.quantidade.get())
            preco = float(self.preco.get())
            data_atual = datetime.now().strftime('%Y-%m-%d')
            hora_atual = datetime.now().strftime('%H:%M:%S')

            if not nome or quantidade <= 0 or preco <= 0:
                messagebox.showerror("Erro", "Por favor, preencha todos os campos obrigatórios corretamente.")
                return

            conn = sqlite3.connect('produtos.db')
            cursor = conn.cursor()
            
            # Verificar se o produto já existe
            cursor.execute("SELECT quantidade FROM produtos WHERE nome=?", (nome,))
            resultado = cursor.fetchone()
            
            if resultado:
                # Atualizar quantidade existente
                nova_quantidade = resultado[0] + quantidade
                cursor.execute("""
                    UPDATE produtos 
                    SET quantidade=?, preco=?, descricao=?, data_cadastro=?, hora_cadastro=?, tipo_movimentacao=?
                    WHERE nome=?
                """, (nova_quantidade, preco, descricao, data_atual, hora_atual, "Entrada", nome))
            else:
                # Inserir novo produto
                cursor.execute("""
                    INSERT INTO produtos (nome, descricao, quantidade, preco, data_cadastro, hora_cadastro, tipo_movimentacao)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (nome, descricao, quantidade, preco, data_atual, hora_atual, "Entrada"))

            conn.commit()
            conn.close()
            
            self.limpar_campos()
            self.atualizar_tabela()
            messagebox.showinfo("Sucesso", "Produto adicionado com sucesso!")

        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira valores numéricos válidos para quantidade e preço.")
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro: {str(e)}")

    def registrar_saida(self):
        try:
            nome = self.nome_produto.get()
            quantidade = int(self.quantidade.get())
            data_atual = datetime.now().strftime('%Y-%m-%d')
            hora_atual = datetime.now().strftime('%H:%M:%S')

            if not nome or quantidade <= 0:
                messagebox.showerror("Erro", "Por favor, preencha o nome do produto e quantidade corretamente.")
                return

            conn = sqlite3.connect('produtos.db')
            cursor = conn.cursor()
            
            # Verificar se o produto existe e tem quantidade suficiente
            cursor.execute("SELECT quantidade FROM produtos WHERE nome=?", (nome,))
            resultado = cursor.fetchone()
            
            if not resultado:
                messagebox.showerror("Erro", "Produto não encontrado.")
                return
            
            if resultado[0] < quantidade:
                messagebox.showerror("Erro", "Quantidade insuficiente em estoque.")
                return

            nova_quantidade = resultado[0] - quantidade
            cursor.execute("""
                UPDATE produtos 
                SET quantidade=?, data_cadastro=?, hora_cadastro=?, tipo_movimentacao=?
                WHERE nome=?
            """, (nova_quantidade, data_atual, hora_atual, "Saída", nome))

            conn.commit()
            conn.close()
            
            self.limpar_campos()
            self.atualizar_tabela()
            messagebox.showinfo("Sucesso", "Saída registrada com sucesso!")

        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira uma quantidade válida.")
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro: {str(e)}")

    def atualizar_tabela(self):
        # Limpar tabela
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Atualizar com dados do banco
        conn = sqlite3.connect('produtos.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM produtos ORDER BY data_cadastro DESC, hora_cadastro DESC")
        
        for row in cursor.fetchall():
            # Formatar preço
            preco = f"R$ {row[4]:.2f}"
            # Formatar data e hora
            data = datetime.strptime(row[5], '%Y-%m-%d').strftime('%d/%m/%Y')
            hora = row[6]
            # Determinar o estilo baseado no tipo de movimentação
            tag = 'Entrada' if row[7] == 'Entrada' else 'Saida'
            item = self.tree.insert("", "end", values=(row[0], row[1], row[2], row[3], preco, data, hora, row[7]), tags=(tag,))

        conn.close()
        
        # Atualizar totais
        self.calcular_totais()

    def limpar_campos(self):
        self.nome_produto.delete(0, tk.END)
        self.descricao.delete(0, tk.END)
        self.quantidade.delete(0, tk.END)
        self.preco.delete(0, tk.END)

    def atualizar_data_hora(self):
        # Atualizar data e hora
        data_atual = datetime.now().strftime("%d/%m/%Y")
        hora_atual = datetime.now().strftime("%H:%M:%S")
        self.label_data.config(text=f"Data: {data_atual}")
        self.label_hora.config(text=f"Hora: {hora_atual}")
        # Atualizar a cada segundo
        self.root.after(1000, self.atualizar_data_hora)

    def calcular_totais(self):
        try:
            conn = sqlite3.connect('produtos.db')
            cursor = conn.cursor()
            
            # Calcular total de quantidade
            cursor.execute("SELECT SUM(quantidade) FROM produtos")
            total_quantidade = cursor.fetchone()[0] or 0
            
            # Calcular valor total (quantidade * preço)
            cursor.execute("SELECT SUM(quantidade * preco) FROM produtos")
            valor_total = cursor.fetchone()[0] or 0
            
            # Atualizar labels
            self.label_total_quantidade.config(text=f"Total de Produtos: {total_quantidade:,}")
            self.label_total_valor.config(text=f"Valor Total: R$ {valor_total:,.2f}")
            
            conn.close()
        except Exception as e:
            print(f"Erro ao calcular totais: {str(e)}")

    def pesquisar_produto(self, event=None):
        # Obter termo de pesquisa
        termo = self.campo_pesquisa.get().lower()

        # Limpar seleção atual
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Conectar ao banco
        conn = sqlite3.connect('produtos.db')
        cursor = conn.cursor()

        # Se houver termo de pesquisa, filtrar resultados
        if termo:
            cursor.execute("""
                SELECT * FROM produtos 
                WHERE LOWER(nome) LIKE ? OR LOWER(descricao) LIKE ?
                ORDER BY data_cadastro DESC, hora_cadastro DESC
            """, (f'%{termo}%', f'%{termo}%'))
        else:
            cursor.execute("SELECT * FROM produtos ORDER BY data_cadastro DESC, hora_cadastro DESC")

        # Preencher tabela com resultados
        for row in cursor.fetchall():
            preco = f"R$ {row[4]:.2f}"
            data = datetime.strptime(row[5], '%Y-%m-%d').strftime('%d/%m/%Y')
            hora = row[6]
            tag = 'Entrada' if row[7] == 'Entrada' else 'Saida'
            self.tree.insert("", "end", values=(row[0], row[1], row[2], row[3], preco, data, hora, row[7]), tags=(tag,))

        conn.close()
        
        # Atualizar totais
        self.calcular_totais()

    def limpar_pesquisa(self):
        self.campo_pesquisa.delete(0, tk.END)
        self.pesquisar_produto()

    def preencher_campos_produto(self, event=None):
        # Obter item selecionado
        selecao = self.tree.selection()
        if not selecao:
            return
        
        # Obter valores do item selecionado
        item = self.tree.item(selecao[0])
        valores = item['values']
        
        # Limpar campos atuais
        self.limpar_campos()
        
        # Preencher campos com os valores do produto selecionado
        self.nome_produto.insert(0, valores[1])  # Nome
        self.descricao.insert(0, valores[2])     # Descrição
        self.quantidade.insert(0, valores[3])     # Quantidade
        # Remover R$ e converter para número
        preco = valores[4].replace('R$ ', '').replace(',', '.')
        self.preco.insert(0, preco)              # Preço

    def gerar_relatorio(self):
        try:
            # Criar janela de seleção de data
            janela_data = tk.Toplevel(self.root)
            janela_data.title("Gerar Relatório")
            janela_data.geometry("500x400")
            janela_data.configure(bg='black')  # Fundo preto
            
            # Frame com borda preta
            frame_borda = tk.Frame(janela_data, bg='black', padx=10, pady=10)
            frame_borda.pack(expand=True, fill='both')
            
            # Frame principal com padding
            frame_principal = tk.Frame(frame_borda, bg='#663399', padx=30, pady=20)
            frame_principal.pack(expand=True, fill='both')
            
            # Título
            ttk.Label(
                frame_principal,
                text="Selecione a Data do Relatório",
                style='TLabel',
                font=('Arial', 14, 'bold')
            ).pack(pady=(0, 20))
            
            # Frame para datas
            frame_datas = tk.Frame(frame_principal, bg='#663399')
            frame_datas.pack(fill='x', pady=10)
            
            # Frame para data inicial
            frame_data_inicial = tk.Frame(frame_datas, bg='#663399')
            frame_data_inicial.pack(side='left', expand=True, padx=10)
            
            # Título da data inicial
            ttk.Label(
                frame_data_inicial,
                text="Data Inicial:",
                style='TLabel',
                font=('Arial', 10, 'bold')
            ).pack(side='left', pady=5)
            
            # Campo de data inicial
            data_inicial = ttk.Entry(frame_data_inicial, width=15)
            data_inicial.pack(side='left', padx=5)
            data_inicial.insert(0, datetime.now().strftime('%d/%m/%Y'))
            data_inicial.bind('<KeyRelease>', self.verificar_ortografia)
            data_inicial.bind('<FocusOut>', self.fechar_overlay)
            
            # Frame para data final
            frame_data_final = tk.Frame(frame_datas, bg='#663399')
            frame_data_final.pack(side='right', expand=True, padx=10)
            
            # Título da data final
            ttk.Label(
                frame_data_final,
                text="Data Final:",
                style='TLabel',
                font=('Arial', 10, 'bold')
            ).pack(side='left', pady=5)
            
            # Campo de data final
            data_final = ttk.Entry(frame_data_final, width=15)
            data_final.pack(side='left', padx=5)
            data_final.insert(0, datetime.now().strftime('%d/%m/%Y'))
            data_final.bind('<KeyRelease>', self.verificar_ortografia)
            data_final.bind('<FocusOut>', self.fechar_overlay)
            
            # Frame para botões
            frame_botoes = tk.Frame(frame_principal, bg='#663399')
            frame_botoes.pack(pady=30)
            
            def gerar():
                try:
                    # Validar e formatar as datas
                    try:
                        data_inicial_dt = datetime.strptime(data_inicial.get(), '%d/%m/%Y')
                        data_final_dt = datetime.strptime(data_final.get(), '%d/%m/%Y')
                    except ValueError:
                        messagebox.showerror("Erro", "Data inválida! Use o formato DD/MM/AAAA.")
                        return
                    
                    if data_final_dt < data_inicial_dt:
                        messagebox.showerror("Erro", "A data final não pode ser anterior à data inicial!")
                        return
                    
                    # Converter para formato do banco de dados
                    data_inicial_db = data_inicial_dt.strftime('%Y-%m-%d')
                    data_final_db = data_final_dt.strftime('%Y-%m-%d')
                    
                    # Gerar nome do arquivo
                    data_arquivo = datetime.now().strftime("%d-%m-%Y_%H-%M-%S")
                    nome_arquivo = f"relatorio_produtos_{data_arquivo}.csv"
                    
                    # Conectar ao banco de dados
                    conn = sqlite3.connect('produtos.db')
                    cursor = conn.cursor()
                    
                    # Buscar dados entre as datas selecionadas
                    cursor.execute("""
                        SELECT * FROM produtos 
                        WHERE data_cadastro BETWEEN ? AND ?
                        ORDER BY data_cadastro DESC, hora_cadastro DESC
                    """, (data_inicial_db, data_final_db))
                    
                    dados = cursor.fetchall()
                    
                    if not dados:
                        messagebox.showwarning("Aviso", "Não há dados para o período selecionado.")
                        return
                    
                    # Criar arquivo CSV com formatação melhorada
                    with open(nome_arquivo, 'w', encoding='utf-8') as f:
                        # Cabeçalho do relatório
                        f.write("=" * 100 + "\n")
                        f.write("RELATÓRIO DE PRODUTOS\n")
                        f.write("=" * 100 + "\n\n")
                        
                        # Informações do relatório
                        f.write("INFORMAÇÕES DO RELATÓRIO\n")
                        f.write("-" * 50 + "\n")
                        f.write(f"Data de geração: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
                        f.write(f"Período: De {data_inicial_db} até {data_final_db}\n\n")
                        
                        # Lista de produtos
                        f.write("LISTA DE PRODUTOS\n")
                        f.write("-" * 50 + "\n")
                        
                        # Dados organizados
                        total_quantidade = 0
                        total_valor = 0
                        produtos_entrada = []
                        produtos_saida = []
                        
                        # Separar produtos por tipo de movimentação
                        for row in dados:
                            if row[7] == "Entrada":
                                produtos_entrada.append(row)
                            else:
                                produtos_saida.append(row)
                        
                        # Seção de Entradas
                        if produtos_entrada:
                            f.write("\nENTRADAS DE PRODUTOS\n")
                            f.write("=" * 50 + "\n")
                            for row in produtos_entrada:
                                preco = f"R$ {row[4]:.2f}"
                                data = datetime.strptime(row[5], '%Y-%m-%d').strftime('%d/%m/%Y')
                                total_quantidade += row[3]
                                total_valor += row[3] * row[4]
                                
                                f.write(f"ID: {row[0]}\n")
                                f.write(f"Nome: {row[1]}\n")
                                f.write(f"Descrição: {row[2]}\n")
                                f.write(f"Quantidade: {row[3]:,}\n")
                                f.write(f"Preço: {preco}\n")
                                f.write(f"Data: {data}\n")
                                f.write(f"Hora: {row[6]}\n")
                                f.write("-" * 50 + "\n")
                        
                        # Seção de Saídas
                        if produtos_saida:
                            f.write("\nSAÍDAS DE PRODUTOS\n")
                            f.write("=" * 50 + "\n")
                            for row in produtos_saida:
                                preco = f"R$ {row[4]:.2f}"
                                data = datetime.strptime(row[5], '%Y-%m-%d').strftime('%d/%m/%Y')
                                
                                f.write(f"ID: {row[0]}\n")
                                f.write(f"Nome: {row[1]}\n")
                                f.write(f"Descrição: {row[2]}\n")
                                f.write(f"Quantidade: {row[3]:,}\n")
                                f.write(f"Preço: {preco}\n")
                                f.write(f"Data: {data}\n")
                                f.write(f"Hora: {row[6]}\n")
                                f.write("-" * 50 + "\n")
                        
                        # Resumo do relatório
                        f.write("\nRESUMO DO RELATÓRIO\n")
                        f.write("=" * 50 + "\n")
                        f.write(f"Total de Produtos em Estoque: {total_quantidade:,}\n")
                        f.write(f"Valor Total em Estoque: R$ {total_valor:,.2f}\n")
                        f.write(f"Total de Entradas: {len(produtos_entrada)}\n")
                        f.write(f"Total de Saídas: {len(produtos_saida)}\n")
                        f.write("=" * 50 + "\n")
                    
                    conn.close()
                    janela_data.destroy()
                    
                    messagebox.showinfo("Sucesso", f"Relatório gerado com sucesso!\nArquivo: {nome_arquivo}")
                    
                    # Abrir o arquivo com o programa padrão
                    os.startfile(nome_arquivo) if os.name == 'nt' else os.system(f'xdg-open {nome_arquivo}')
                    
                except ValueError:
                    messagebox.showerror("Erro", "Data inválida! Use o formato DD/MM/AAAA.")
                except Exception as e:
                    messagebox.showerror("Erro", f"Erro ao gerar relatório: {str(e)}")
            
            def compartilhar():
                try:
                    # Obter o arquivo mais recente gerado
                    arquivos = [f for f in os.listdir('.') if f.startswith('relatorio_produtos_') and f.endswith('.csv')]
                    if not arquivos:
                        messagebox.showwarning("Aviso", "Nenhum relatório encontrado para compartilhar.")
                        return
                    
                    arquivo_mais_recente = max(arquivos, key=os.path.getctime)
                    
                    # Criar janela de compartilhamento
                    janela_compartilhar = tk.Toplevel(janela_data)
                    janela_compartilhar.title("Compartilhar Relatório")
                    janela_compartilhar.geometry("400x300")
                    janela_compartilhar.configure(bg='black')
                    
                    # Frame com borda preta
                    frame_borda_comp = tk.Frame(janela_compartilhar, bg='black', padx=10, pady=10)
                    frame_borda_comp.pack(expand=True, fill='both')
                    
                    # Frame principal
                    frame_principal_comp = tk.Frame(frame_borda_comp, bg='#663399', padx=20, pady=20)
                    frame_principal_comp.pack(expand=True, fill='both')
                    
                    # Título
                    ttk.Label(
                        frame_principal_comp,
                        text="Compartilhar Relatório",
                        style='TLabel',
                        font=('Arial', 14, 'bold')
                    ).pack(pady=(0, 20))
                    
                    # Frame para opções de compartilhamento
                    frame_opcoes = tk.Frame(frame_principal_comp, bg='#663399')
                    frame_opcoes.pack(fill='x', pady=10)
                    
                    def compartilhar_email():
                        try:
                            import webbrowser
                            email = "mailto:?subject=Relatório de Produtos&body=Segue em anexo o relatório de produtos."
                            webbrowser.open(email)
                        except Exception as e:
                            messagebox.showerror("Erro", f"Erro ao abrir cliente de email: {str(e)}")
                    
                    def compartilhar_whatsapp():
                        try:
                            import webbrowser
                            whatsapp = "https://wa.me/?text=Segue o relatório de produtos."
                            webbrowser.open(whatsapp)
                        except Exception as e:
                            messagebox.showerror("Erro", f"Erro ao abrir WhatsApp: {str(e)}")
                    
                    def copiar_arquivo():
                        try:
                            import shutil
                            pasta_destino = os.path.expanduser("~/Downloads")
                            shutil.copy2(arquivo_mais_recente, pasta_destino)
                            messagebox.showinfo("Sucesso", f"Arquivo copiado para a pasta Downloads:\n{arquivo_mais_recente}")
                        except Exception as e:
                            messagebox.showerror("Erro", f"Erro ao copiar arquivo: {str(e)}")
                    
                    # Botões de compartilhamento
                    ttk.Button(
                        frame_opcoes,
                        text="Compartilhar por Email",
                        command=compartilhar_email,
                        style='TButton',
                        width=25
                    ).pack(pady=5)
                    
                    ttk.Button(
                        frame_opcoes,
                        text="Compartilhar por WhatsApp",
                        command=compartilhar_whatsapp,
                        style='TButton',
                        width=25
                    ).pack(pady=5)
                    
                    ttk.Button(
                        frame_opcoes,
                        text="Copiar para Downloads",
                        command=copiar_arquivo,
                        style='TButton',
                        width=25
                    ).pack(pady=5)
                    
                    # Botão fechar
                    ttk.Button(
                        frame_principal_comp,
                        text="Fechar",
                        command=janela_compartilhar.destroy,
                        style='TButton',
                        width=20
                    ).pack(pady=20)
                    
                    # Centralizar janela
                    janela_compartilhar.transient(janela_data)
                    janela_compartilhar.grab_set()
                    janela_compartilhar.focus_set()
                    
                except Exception as e:
                    messagebox.showerror("Erro", f"Erro ao abrir janela de compartilhamento: {str(e)}")
            
            # Botão para gerar relatório
            ttk.Button(
                frame_botoes,
                text="Gerar Relatório",
                command=gerar,
                style='TButton',
                width=20
            ).pack(side='left', padx=10)
            
            # Botão para compartilhar
            ttk.Button(
                frame_botoes,
                text="Compartilhar",
                command=compartilhar,
                style='TButton',
                width=20
            ).pack(side='left', padx=10)
            
            # Botão para cancelar
            ttk.Button(
                frame_botoes,
                text="Cancelar",
                command=janela_data.destroy,
                style='TButton',
                width=20
            ).pack(side='right', padx=10)
            
            # Frame para informações
            frame_info = tk.Frame(frame_principal, bg='#663399')
            frame_info.pack(fill='x', pady=20)
            
            # Informações sobre o relatório
            ttk.Label(
                frame_info,
                text="O relatório será gerado em formato CSV",
                style='TLabel',
                font=('Arial', 9)
            ).pack()
            
            ttk.Label(
                frame_info,
                text="e será aberto automaticamente após a geração.",
                style='TLabel',
                font=('Arial', 9)
            ).pack()
            
            # Centralizar janela
            janela_data.transient(self.root)
            janela_data.grab_set()
            janela_data.focus_set()
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao abrir janela de seleção: {str(e)}")

    def deletar_produto(self):
        try:
            # Obter item selecionado
            selecao = self.tree.selection()
            if not selecao:
                messagebox.showwarning("Aviso", "Por favor, selecione um produto para deletar.")
                return
            
            # Obter valores do item selecionado
            item = self.tree.item(selecao[0])
            valores = item['values']
            
            # Confirmar exclusão
            if not messagebox.askyesno("Confirmar Exclusão", 
                f"Tem certeza que deseja excluir o produto:\n\n"
                f"Nome: {valores[1]}\n"
                f"Quantidade: {valores[3]}\n"
                f"Preço: {valores[4]}\n\n"
                "Esta ação não pode ser desfeita!"):
                return
            
            # Conectar ao banco de dados
            conn = sqlite3.connect('produtos.db')
            cursor = conn.cursor()
            
            # Deletar o produto
            cursor.execute("DELETE FROM produtos WHERE id=?", (valores[0],))
            
            conn.commit()
            conn.close()
            
            # Limpar campos e atualizar tabela
            self.limpar_campos()
            self.atualizar_tabela()
            
            messagebox.showinfo("Sucesso", "Produto deletado com sucesso!")
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao deletar produto: {str(e)}")

    def verificar_ortografia(self, event=None):
        """Check spelling of text and show suggestions in overlay window"""
        try:
            # Get the widget that triggered the event
            widget = event.widget
            self.current_entry = widget
            
            # Skip spell checking for numeric fields
            if widget in [self.quantidade, self.preco]:
                return
                
            texto = widget.get()
            if not texto:
                self.fechar_overlay()
                return
                
            # Split text into words and check each word
            palavras = texto.split()
            palavras_incorretas = []
            
            for palavra in palavras:
                if not self.spell.correction(palavra) == palavra:
                    palavras_incorretas.append(palavra)
            
            if palavras_incorretas:
                # Create or update overlay window
                self.criar_overlay(widget, palavras_incorretas)
            else:
                self.fechar_overlay()
                
        except Exception as e:
            print(f"Erro na verificação ortográfica: {str(e)}")
            self.fechar_overlay()
    
    def criar_overlay(self, widget, palavras_incorretas):
        """Create overlay window with spelling suggestions"""
        # Close existing overlay if any
        self.fechar_overlay()
        
        # Get widget position
        x = widget.winfo_rootx()
        y = widget.winfo_rooty() + widget.winfo_height()
        
        # Create overlay window
        self.overlay_window = tk.Toplevel(self.root)
        self.overlay_window.overrideredirect(True)  # No window decorations
        self.overlay_window.attributes('-topmost', True)  # Always on top
        self.overlay_window.configure(bg='#663399')  # Purple background
        
        # Position overlay below the widget
        self.overlay_window.geometry(f"+{x}+{y}")
        
        # Create frame for suggestions
        frame = tk.Frame(self.overlay_window, bg='#663399', padx=10, pady=5)
        frame.pack(fill='both', expand=True)
        
        # Add title
        tk.Label(
            frame, 
            text="Sugestões de Correção:", 
            bg='#663399', 
            fg='white',
            font=('Arial', 10, 'bold')
        ).pack(anchor='w')
        
        # Add suggestions for each misspelled word
        self.suggestion_buttons = []
        for palavra in palavras_incorretas:
            # Create frame for this word
            word_frame = tk.Frame(frame, bg='#663399')
            word_frame.pack(fill='x', pady=2)
            
            # Show the misspelled word
            tk.Label(
                word_frame, 
                text=f"{palavra}:", 
                bg='#663399', 
                fg='yellow',
                font=('Arial', 9)
            ).pack(side='left', padx=(0, 5))
            
            # Get correction candidates
            correcoes = self.spell.candidates(palavra)
            if correcoes:
                # Add buttons for each suggestion (up to 3)
                for i, correcao in enumerate(list(correcoes)[:3]):
                    # Capitalize the first letter of the correction
                    correcao_capitalizada = correcao.capitalize()
                    
                    btn = tk.Button(
                        word_frame,
                        text=correcao_capitalizada,
                        bg='#00FF00',  # Lime green
                        fg='black',
                        font=('Arial', 9),
                        relief='flat',
                        command=lambda w=widget, p=palavra, c=correcao: self.aplicar_correcao(w, p, c)
                    )
                    btn.pack(side='left', padx=2)
                    self.suggestion_buttons.append(btn)
                    
                    # Add hover effect
                    btn.bind('<Enter>', lambda e, b=btn: b.config(bg='#32CD32'))
                    btn.bind('<Leave>', lambda e, b=btn: b.config(bg='#00FF00'))
    
    def aplicar_correcao(self, widget, palavra_errada, palavra_correta):
        """Apply the selected correction to the text"""
        try:
            texto = widget.get()
            texto_corrigido = texto.replace(palavra_errada, palavra_correta)
            widget.delete(0, tk.END)
            widget.insert(0, texto_corrigido)
            self.fechar_overlay()
        except Exception as e:
            print(f"Erro ao aplicar correção: {str(e)}")
    
    def fechar_overlay(self, event=None):
        """Close the overlay window"""
        if self.overlay_window:
            self.overlay_window.destroy()
            self.overlay_window = None
            self.suggestion_buttons = []

def main():
    # Primeiro cria e roda a janela de login
    login_root = tk.Tk()
    login_app = LoginSystem(login_root)
    login_root.mainloop()
    
    # Se a janela de login foi fechada sem login bem-sucedido, encerra o programa
    if not hasattr(login_app, 'login_successful') or not login_app.login_successful:
        print("Login não realizado. Encerrando o programa.")
        return
    
    # Se chegou aqui, o login foi bem-sucedido, inicia o sistema principal
    print("Iniciando sistema principal...")
    main_root = tk.Tk()
    app = SistemaGestaoProdutos(main_root)
    main_root.mainloop()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Erro fatal: {str(e)}")
        input("Pressione Enter para sair...")