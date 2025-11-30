import customtkinter as ctk
from tkinter import messagebox
from app.data.database import Database
import pathlib

class LoginWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.db = Database()
        self.user_data = None
        
        # Configuração do ícone
        try:
            project_root = pathlib.Path(__file__).resolve().parents[2]
            icon_path = project_root / "app" / "assets" / "icon.ico"
            if icon_path.exists():
                self.iconbitmap(str(icon_path))
        except Exception as e:
            print(f"Erro ao carregar ícone: {e}")
        
        # Configuração da Janela
        self.title("Sistema de Login - Controle de Estoque")
        self.geometry("400x500")
        self.resizable(False, False)
        
        # Tema
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("dark-blue")
        
        self.create_widgets()
        
    def create_widgets(self):
        # Frame Principal
        self.frame = ctk.CTkFrame(self, corner_radius=15)
        self.frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # Título
        self.label_title = ctk.CTkLabel(
            self.frame, 
            text="Bem-vindo", 
            font=("Roboto Medium", 24)
        )
        self.label_title.pack(pady=(40, 20))
        
        
        # Campo de Usuário com Autocomplete
        self.entry_user = ctk.CTkEntry(
            self.frame, 
            placeholder_text="Usuário",
            width=250,
            height=40
        )
        self.entry_user.pack(pady=10)
        self.entry_user.bind("<Return>", lambda e: self.login())
        
        # Criar dropdown de sugestões (inicialmente oculto)
        self.suggestions_frame = ctk.CTkFrame(self.frame, corner_radius=10, fg_color="#2b2b2b")
        self.suggestions_listbox = None
        self.all_usernames = self.db.get_all_usernames()
        
        # Bind para mostrar sugestões enquanto digita
        self.entry_user.bind("<KeyRelease>", self.on_username_keyrelease)
        self.entry_user.bind("<FocusOut>", lambda e: self.after(200, self.hide_suggestions))

        
        self.entry_pass = ctk.CTkEntry(
            self.frame, 
            placeholder_text="Senha",
            show="*",
            width=250,
            height=40
        )
        self.entry_pass.pack(pady=10)
        self.entry_pass.bind("<Return>", lambda e: self.login())
        
        # Botão Login
        self.btn_login = ctk.CTkButton(
            self.frame,
            text="Entrar",
            command=self.login,
            width=250,
            height=40,
            font=("Roboto Medium", 14)
        )
        self.btn_login.pack(pady=20)
        
        # Link Cadastro
        self.btn_register = ctk.CTkButton(
            self.frame,
            text="Criar nova conta",
            command=self.open_register,
            fg_color="transparent",
            border_width=1,
            width=250
        )
        self.btn_register.pack(pady=10)
    
    def on_username_keyrelease(self, event):
        """Mostra sugestões de usuários enquanto digita"""
        typed = self.entry_user.get().strip()
        
        # Se campo vazio ou tecla especial, esconder sugestões
        if not typed or event.keysym in ['Return', 'Escape', 'Tab']:
            self.hide_suggestions()
            return
        
        # Filtrar usernames que começam com o texto digitado
        matches = [u for u in self.all_usernames if u.lower().startswith(typed.lower())]
        
        if matches:
            self.show_suggestions(matches)
        else:
            self.hide_suggestions()
    
    def show_suggestions(self, usernames):
        """Mostra dropdown com sugestões de usuários"""
        # Limpar sugestões anteriores
        for widget in self.suggestions_frame.winfo_children():
            widget.destroy()
        
        # Mostrar frame de sugestões
        self.suggestions_frame.pack(pady=(0, 10), padx=20)
        
        # Criar botões para cada sugestão (máximo 5)
        for username in usernames[:5]:
            btn = ctk.CTkButton(
                self.suggestions_frame,
                text=username,
                command=lambda u=username: self.select_username(u),
                fg_color="transparent",
                hover_color="#404040",
                anchor="w",
                height=30,
                font=("Roboto", 12)
            )
            btn.pack(fill="x", padx=5, pady=2)
    
    def hide_suggestions(self):
        """Esconde dropdown de sugestões"""
        self.suggestions_frame.pack_forget()
    
    def select_username(self, username):
        """Preenche o campo com o username selecionado"""
        self.entry_user.delete(0, 'end')
        self.entry_user.insert(0, username)
        self.hide_suggestions()
        self.entry_pass.focus()  # Move foco para senha
        
    def login(self):
        user = self.entry_user.get()
        password = self.entry_pass.get()
        
        if not user or not password:
            messagebox.showwarning("Aviso", "Preencha todos os campos!")
            return
            
        success, data = self.db.verify_login(user, password)
        
        if success:
            self.user_data = data
            self.destroy() # Fecha login para abrir main
        else:
            messagebox.showerror("Erro", "Usuário ou senha incorretos.")
            
    def open_register(self):
        RegisterWindow(self)

class RegisterWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.db = Database()
        
        # Configurações da Janela
        self.title("Cadastro")
        self.geometry("350x450")
        self.resizable(False, False)
        
        # Tornar a janela modal e sempre no topo
        self.transient(parent)  # Define a janela pai
        self.grab_set()  # Torna modal (bloqueia interação com a janela pai)
        self.lift()  # Traz para frente
        self.attributes('-topmost', True)  # Sempre no topo
        
        # Centralizar em relação à janela pai
        self.update_idletasks()
        parent_x = parent.winfo_x()
        parent_y = parent.winfo_y()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()
        
        window_width = 350
        window_height = 450
        
        x = parent_x + (parent_width - window_width) // 2
        y = parent_y + (parent_height - window_height) // 2
        
        self.geometry(f"{window_width}x{window_height}+{x}+{y}")
        
        # Remover topmost após posicionar para não interferir com messageboxes
        self.after(100, lambda: self.attributes('-topmost', False))
        
        self.frame = ctk.CTkFrame(self, corner_radius=15)
        self.frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        ctk.CTkLabel(self.frame, text="Novo Usuário", font=("Roboto Medium", 20)).pack(pady=20)
        
        self.entry_user = ctk.CTkEntry(self.frame, placeholder_text="Usuário", width=220)
        self.entry_user.pack(pady=10)
        self.entry_user.bind("<Return>", lambda e: self.register())
        
        self.entry_pass = ctk.CTkEntry(self.frame, placeholder_text="Senha", show="*", width=220)
        self.entry_pass.pack(pady=10)
        self.entry_pass.bind("<Return>", lambda e: self.register())
        
        self.entry_confirm = ctk.CTkEntry(self.frame, placeholder_text="Confirmar Senha", show="*", width=220)
        self.entry_confirm.pack(pady=10)
        self.entry_confirm.bind("<Return>", lambda e: self.register())
        
        ctk.CTkButton(self.frame, text="Cadastrar", command=self.register).pack(pady=20)
        
        # Focar no primeiro campo automaticamente
        self.after(100, lambda: self.entry_user.focus())
        
    def register(self):
        user = self.entry_user.get()
        pwd = self.entry_pass.get()
        confirm = self.entry_confirm.get()
        
        if not all([user, pwd, confirm]):
            messagebox.showwarning("Aviso", "Preencha todos os campos!")
            return
            
        if pwd != confirm:
            messagebox.showerror("Erro", "As senhas não coincidem!")
            return
            
        success, msg = self.db.register_user(user, pwd)
        if success:
            messagebox.showinfo("Sucesso", msg)
            self.destroy()
        else:
            messagebox.showerror("Erro", msg)
