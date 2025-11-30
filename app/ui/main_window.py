import sys
import pathlib

# Quando executar o arquivo diretamente, garante que a raiz do projeto esteja no PYTHONPATH
project_root = pathlib.Path(__file__).resolve().parents[2]  # .../controle de estoque
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

import customtkinter as ctk
from tkinter import ttk, messagebox
from app.data.database import Database
from datetime import datetime
import webbrowser
import urllib.parse
import os
import tempfile
import csv
from tkinter import simpledialog, filedialog

class MainWindow(ctk.CTk):
    def __init__(self, user_data):
        super().__init__()
        
        self.user_data = user_data
        self.db = Database()
        
        # Configuração do ícone
        try:
            icon_path = project_root / "app" / "assets" / "icon.ico"
            if icon_path.exists():
                self.iconbitmap(str(icon_path))
        except Exception as e:
            print(f"Erro ao carregar ícone: {e}")
        
        # Configuração Janela
        self.title(f"Controle de Estoque - Logado como: {user_data['username']}")
        self.geometry("1100x700")
        self.after(0, lambda: self.state('zoomed')) # Maximizar janela
        
        # Layout Principal (Grid)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        self.create_header()
        self.create_sidebar()
        self.create_main_area()
        
        # Iniciar em Produtos
        self.show_products()

    def create_header(self):
        """Cria área de cabeçalho com relógio"""
        self.header = ctk.CTkFrame(self, height=50, corner_radius=0, fg_color="#1a1a1a")
        self.header.grid(row=0, column=0, columnspan=2, sticky="ew")
        self.header.grid_propagate(False)
        
        # Relógio no header
        self.clock_label = ctk.CTkLabel(
            self.header,
            text="",
            font=("Roboto Medium", 14),
            text_color="#BDC3C7"
        )
        self.clock_label.pack(side="right", padx=20, pady=10)
        
        # Botão Calendário
        self.btn_calendar = ctk.CTkButton(
            self.header,
            text="📅",
            width=40,
            height=30,
            fg_color="transparent",
            hover_color="#333333",
            font=("Roboto Medium", 20),
            command=self.open_calendar
        )
        self.btn_calendar.pack(side="right", padx=(0, 10), pady=10)
        
        self.update_clock()

    def update_clock(self):
        now = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        self.clock_label.configure(text=now)
        self.after(1000, self.update_clock)

    def open_calendar(self):
        from app.ui.calendar_widget import CalendarPopup
        CalendarPopup(self)

    def create_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar.grid(row=1, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(4, weight=1)
        
        # Logo / Título
        self.logo_label = ctk.CTkLabel(
            self.sidebar, 
            text="Gestão\nEstoque", 
            font=("Roboto Medium", 20)
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=20)
        
        # Botões Menu - ORDEM ALTERADA: Produtos primeiro
        self.btn_prod = ctk.CTkButton(self.sidebar, text="Produtos", command=self.show_products)
        self.btn_prod.grid(row=1, column=0, padx=20, pady=10)
        
        self.btn_dash = ctk.CTkButton(self.sidebar, text="Dashboard", command=self.show_dashboard)
        self.btn_dash.grid(row=2, column=0, padx=20, pady=10)

        self.btn_reports = ctk.CTkButton(self.sidebar, text="Relatórios", command=self.show_reports)
        self.btn_reports.grid(row=3, column=0, padx=20, pady=10)

        self.btn_history = ctk.CTkButton(self.sidebar, text="Histórico", command=self.show_history)
        self.btn_history.grid(row=4, column=0, padx=20, pady=10)
        
        # Botão Sair
        self.btn_exit = ctk.CTkButton(
            self.sidebar, 
            text="Sair", 
            fg_color="transparent", 
            border_width=2, 
            text_color=("gray10", "#DCE4EE"),
            command=self.quit
        )
        self.btn_exit.grid(row=5, column=0, padx=20, pady=20)

    def create_main_area(self):
        self.main_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.main_frame.grid(row=1, column=1, sticky="nsew", padx=20, pady=20)

    def clear_main_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    # --- DASHBOARD ---
    def show_dashboard(self):
        self.clear_main_frame()
        
        stats = self.db.get_dashboard_stats()
        
        # Cards de Estatísticas
        self.create_stat_card("Total Produtos", f"{stats['total_items']}", 0, 0)
        self.create_stat_card("Valor em Estoque", f"R$ {stats['total_value']:,.2f}", 0, 1)
        self.create_stat_card("Estoque Baixo", f"{stats['low_stock_count']}", 0, 2, alert=stats['low_stock_count']>0)
        
        # Dados para gráficos
        annual_data = self.db.get_annual_movements()
        monthly_data = self.db.get_monthly_movements_by_week()
        weekly_data = self.db.get_weekly_movements_by_day()
        
        # Frame para os gráficos
        chart_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        chart_frame.grid(row=1, column=0, columnspan=3, padx=10, pady=20, sticky="nsew")
        self.main_frame.grid_rowconfigure(1, weight=1)
        
        try:
            import matplotlib.pyplot as plt
            from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
            import numpy as np

            # Estilo Dark
            plt.style.use('dark_background')
            
            # Layout: 
            # Row 0: Anual (Full Width)
            # Row 1: Mensal (Left) | Semanal (Right)
            
            # Criar Figura
            fig = plt.figure(figsize=(12, 8), dpi=100)
            fig.patch.set_facecolor('#2b2b2b') # Match app background
            
            # GridSpec para layout customizado
            gs = fig.add_gridspec(2, 2, height_ratios=[1, 1], hspace=0.4, wspace=0.2)
            
            # --- Gráfico Anual (Topo) ---
            ax_annual = fig.add_subplot(gs[0, :])
            months = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez']
            
            # Gradiente ou cor moderna (Cyan/Blue)
            bars_annual = ax_annual.bar(months, annual_data, color='#00d2ff', alpha=0.8, width=0.6)
            
            ax_annual.set_title('Movimentação Anual (Jan-Dez)', fontsize=12, color='white', pad=10, fontweight='bold')
            ax_annual.grid(axis='y', linestyle='--', alpha=0.3, color='gray')
            ax_annual.spines['top'].set_visible(False)
            ax_annual.spines['right'].set_visible(False)
            ax_annual.spines['left'].set_visible(False)
            ax_annual.spines['bottom'].set_color('#555555')
            
            # Labels
            for bar in bars_annual:
                h = bar.get_height()
                if h > 0:
                    ax_annual.text(bar.get_x() + bar.get_width()/2., h + 0.5, f'{int(h)}', ha='center', va='bottom', color='white', fontsize=9)

            # --- Gráfico Mensal (Semana 1-5) (Inferior Esquerdo) ---
            ax_monthly = fig.add_subplot(gs[1, 0])
            weeks_labels = ['Sem 1', 'Sem 2', 'Sem 3', 'Sem 4', 'Sem 5']
            
            # Cor: Roxo/Violeta
            bars_monthly = ax_monthly.bar(weeks_labels, monthly_data, color='#9b59b6', alpha=0.8, width=0.6)
            
            ax_monthly.set_title('Mês Atual (Por Semana)', fontsize=12, color='white', pad=10, fontweight='bold')
            ax_monthly.grid(axis='y', linestyle='--', alpha=0.3, color='gray')
            ax_monthly.spines['top'].set_visible(False)
            ax_monthly.spines['right'].set_visible(False)
            ax_monthly.spines['left'].set_visible(False)
            ax_monthly.spines['bottom'].set_color('#555555')
            
            for bar in bars_monthly:
                h = bar.get_height()
                if h > 0:
                    ax_monthly.text(bar.get_x() + bar.get_width()/2., h + 0.5, f'{int(h)}', ha='center', va='bottom', color='white', fontsize=9)

            # --- Gráfico Semanal (Seg-Dom) (Inferior Direito) ---
            ax_weekly = fig.add_subplot(gs[1, 1])
            days_labels = ['Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb', 'Dom']
            
            # Cor: Verde/Esmeralda
            bars_weekly = ax_weekly.bar(days_labels, weekly_data, color='#2ecc71', alpha=0.8, width=0.6)
            
            ax_weekly.set_title('Semana Atual (Por Dia)', fontsize=12, color='white', pad=10, fontweight='bold')
            ax_weekly.grid(axis='y', linestyle='--', alpha=0.3, color='gray')
            ax_weekly.spines['top'].set_visible(False)
            ax_weekly.spines['right'].set_visible(False)
            ax_weekly.spines['left'].set_visible(False)
            ax_weekly.spines['bottom'].set_color('#555555')
            
            for bar in bars_weekly:
                h = bar.get_height()
                if h > 0:
                    ax_weekly.text(bar.get_x() + bar.get_width()/2., h + 0.5, f'{int(h)}', ha='center', va='bottom', color='white', fontsize=9)

            # Renderizar
            canvas = FigureCanvasTkAgg(fig, master=chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)

        except Exception as e:
            # Se matplotlib/numpy der erro
            chart_frame_children = chart_frame.winfo_children()
            for w in chart_frame_children:
                w.destroy()
            msg = (
                "Gráfico indisponível: biblioteca matplotlib/numpy não pôde ser carregada.\n\n"
                "Para habilitar gráficos, instale versões compatíveis:\n"
                "(.venv) pip install numpy==1.26.4 matplotlib\n\n"
                f"Detalhe técnico: {str(e)}"
            )
            ctk.CTkLabel(chart_frame, text=msg, wraplength=700, justify="left").pack(fill="both", expand=True, padx=10, pady=10)
        
    def create_stat_card(self, title, value, row, col, alert=False):
        color = "#C0392B" if alert else "#2980B9"
        
        card = ctk.CTkFrame(self.main_frame, fg_color=color)
        card.grid(row=row, column=col, padx=10, pady=10, sticky="ew")
        
        ctk.CTkLabel(card, text=title, font=("Arial", 14, "bold"), text_color="white").pack(pady=(10,5))
        ctk.CTkLabel(card, text=value, font=("Arial", 24, "bold"), text_color="white").pack(pady=(0,10))
        
        self.main_frame.grid_columnconfigure(col, weight=1)

    # --- RELATÓRIOS ---
    def show_reports(self):
        self.clear_main_frame()
        from app.utils.reports import ReportGenerator
        from tkinter import filedialog
        import os
        
        # Título
        ctk.CTkLabel(self.main_frame, text="Relatórios e Exportação", font=("Roboto Medium", 24)).pack(pady=20, anchor="w")
        
        # Container
        container = ctk.CTkFrame(self.main_frame)
        container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Opção: Relatório Geral de Estoque
        frame_stock = ctk.CTkFrame(container)
        frame_stock.pack(fill="x", pady=10, padx=10)
        
        ctk.CTkLabel(frame_stock, text="Relatório Geral de Estoque", font=("Roboto Medium", 16)).pack(pady=10)
        ctk.CTkLabel(frame_stock, text="Exporta a lista completa de produtos com quantidades e valores atuais.").pack(pady=(0,10))
        
        btn_frame = ctk.CTkFrame(frame_stock, fg_color="transparent")
        btn_frame.pack(pady=10)
        
        def export_csv():
            filename = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV Files", "*.csv")],
                initialfile=f"estoque_{datetime.now().strftime('%Y%m%d_%H%M')}.csv"
            )
            if filename:
                data = self.db.get_all_products()
                success, msg = ReportGenerator.generate_csv(data, filename)
                if success:
                    messagebox.showinfo("Sucesso", msg)
                    os.startfile(filename) if os.name == 'nt' else None
                else:
                    messagebox.showerror("Erro", msg)

        def export_pdf():
            filename = filedialog.asksaveasfilename(
                defaultextension=".pdf",
                filetypes=[("PDF Files", "*.pdf")],
                initialfile=f"estoque_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf"
            )
            if filename:
                data = self.db.get_all_products()
                success, msg = ReportGenerator.generate_pdf(data, filename)
                if success:
                    messagebox.showinfo("Sucesso", msg)
                    os.startfile(filename) if os.name == 'nt' else None
                else:
                    messagebox.showerror("Erro", msg)
        
        def open_send_window():
            SendReportWindow(self)
        
        ctk.CTkButton(btn_frame, text="📤 Enviar", command=open_send_window, fg_color="#3498DB", width=150, height=40, font=("Roboto Medium", 14)).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="📄 Exportar PDF", command=export_pdf, fg_color="#C0392B", width=150, height=40, font=("Roboto Medium", 14)).pack(side="left", padx=10)

    # --- HISTÓRICO ---
    def show_history(self):
        self.clear_main_frame()
        
        # Título
        ctk.CTkLabel(self.main_frame, text="Histórico de Movimentações", font=("Roboto Medium", 24)).pack(pady=20, anchor="w")
        
        # Tabela
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", 
                        background="#2b2b2b", 
                        foreground="white", 
                        fieldbackground="#2b2b2b", 
                        rowheight=30)
        style.map("Treeview", background=[("selected", "#1f538d")])
        
        columns = ("Data/Hora", "Produto", "Tipo", "Qtd", "Usuário")
        tree = ttk.Treeview(self.main_frame, columns=columns, show="headings")
        
        # Configurar colunas
        tree.heading("Data/Hora", text="Data/Hora")
        tree.column("Data/Hora", width=150)
        
        tree.heading("Produto", text="Produto")
        tree.column("Produto", width=200)
        
        tree.heading("Tipo", text="Tipo")
        tree.column("Tipo", width=150)
        
        tree.heading("Qtd", text="Qtd")
        tree.column("Qtd", width=80)
        
        tree.heading("Usuário", text="Usuário")
        tree.column("Usuário", width=100)
        
        tree.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Carregar dados
        history = self.db.get_history()
        for item in history:
            # item = (timestamp, product_name, type, quantity, username)
            # Tratar produto deletado (nome pode ser None se deletado e left join falhar ou retornar null)
            prod_name = item[1] if item[1] else "Produto Removido"
            
            # Formatar data se necessário (já vem como string do banco)
            
            tree.insert("", "end", values=(item[0], prod_name, item[2], item[3], item[4]))

    # --- PRODUTOS ---
    def show_products(self):
        self.clear_main_frame()
        
        # Barra de Ferramentas
        toolbar = ctk.CTkFrame(self.main_frame)
        toolbar.pack(fill="x", pady=(0, 10))
        
        self.search_entry = ctk.CTkEntry(toolbar, placeholder_text="Pesquisar...", width=300)
        self.search_entry.pack(side="left", padx=10, pady=10)
        
        ctk.CTkButton(toolbar, text="Buscar", command=self.refresh_table).pack(side="left", padx=5)
        
        ctk.CTkButton(toolbar, text="+ Novo Produto", command=self.open_add_product).pack(side="right", padx=10)
        
        # Tabela (Treeview com estilo customizado)
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", 
                        background="#2b2b2b", 
                        foreground="white", 
                        fieldbackground="#2b2b2b", 
                        rowheight=30)
        style.map("Treeview", background=[("selected", "#1f538d")])
        
        columns = ("ID", "Nome", "Categoria", "Qtd", "Preço", "Total")
        self.tree = ttk.Treeview(self.main_frame, columns=columns, show="headings")
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        
        self.tree.column("Nome", width=250)
        
        self.tree.pack(fill="both", expand=True)
        
        # Botões de Ação
        actions = ctk.CTkFrame(self.main_frame)
        actions.pack(fill="x", pady=10)
        
        ctk.CTkButton(actions, text="Excluir", fg_color="gray", command=self.action_delete).pack(side="right", padx=5)
        
        self.refresh_table()

    def refresh_table(self):
        # Limpar
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        term = self.search_entry.get()
        products = self.db.get_all_products(term)
        
        for p in products:
            # p = (id, name, desc, qty, price, cat, updated)
            total = p[3] * p[4]
            self.tree.insert("", "end", values=(p[0], p[1], p[5], p[3], f"R$ {p[4]:.2f}", f"R$ {total:.2f}"))

    def open_add_product(self):
        AddProductWindow(self)

    def action_entry(self):
        sel = self.tree.selection()
        if not sel: return
        item = self.tree.item(sel[0])
        # Implementar lógica de entrada rápida
        pass

    def action_exit(self):
        sel = self.tree.selection()
        if not sel: return
        item = self.tree.item(sel[0])
        # Implementar lógica de saída rápida
        pass

    def action_delete(self):
        sel = self.tree.selection()
        if not sel: return
        if messagebox.askyesno("Confirmar", "Deseja excluir este produto?"):
            pid = self.tree.item(sel[0])['values'][0]
            self.db.delete_product(pid, self.user_data['id'])
            self.refresh_table()

class AddProductWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        
        # Configurações da Janela
        self.title("Novo Produto")
        self.geometry("450x600")
        self.resizable(False, False)
        
        # Tornar a janela modal e sempre no topo
        self.transient(parent)
        self.grab_set()
        self.lift()
        self.attributes('-topmost', True)
        
        # Centralizar em relação à janela pai
        self.update_idletasks()
        parent_x = parent.winfo_x()
        parent_y = parent.winfo_y()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()
        
        window_width = 450
        window_height = 600
        
        x = parent_x + (parent_width - window_width) // 2
        y = parent_y + (parent_height - window_height) // 2
        
        self.geometry(f"{window_width}x{window_height}+{x}+{y}")
        
        # Remover topmost após posicionar
        self.after(100, lambda: self.attributes('-topmost', False))
        
        self.create_form()
        
    def create_form(self):
        f = ctk.CTkFrame(self)
        f.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Título
        ctk.CTkLabel(f, text="Cadastro de Produto", font=("Roboto Medium", 20)).pack(pady=(10, 20))
        
        ctk.CTkLabel(f, text="Nome do Produto", font=("Roboto", 12)).pack(anchor="w", pady=(5, 0))
        self.entry_name = ctk.CTkEntry(f, height=35)
        self.entry_name.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(f, text="Categoria", font=("Roboto", 12)).pack(anchor="w", pady=(5, 0))
        self.combo_cat = ctk.CTkComboBox(f, values=self.parent.db.get_categories(), height=35)
        self.combo_cat.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(f, text="Quantidade", font=("Roboto", 12)).pack(anchor="w", pady=(5, 0))
        self.entry_qty = ctk.CTkEntry(f, height=35, placeholder_text="Ex: 100")
        self.entry_qty.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(f, text="Preço Unitário (R$)", font=("Roboto", 12)).pack(anchor="w", pady=(5, 0))
        self.entry_price = ctk.CTkEntry(f, height=35, placeholder_text="Ex: 25.90")
        self.entry_price.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(f, text="Descrição (Opcional)", font=("Roboto", 12)).pack(anchor="w", pady=(5, 0))
        self.entry_desc = ctk.CTkEntry(f, height=35, placeholder_text="Detalhes do produto")
        self.entry_desc.pack(fill="x", pady=(0, 20))
        
        # Botões
        btn_frame = ctk.CTkFrame(f, fg_color="transparent")
        btn_frame.pack(fill="x", pady=10)
        
        ctk.CTkButton(
            btn_frame, 
            text="Cancelar", 
            command=self.destroy,
            fg_color="gray",
            height=50,
            width=210,
            font=("Roboto Medium", 13)
        ).pack(side="left", padx=(0, 5))
        
        ctk.CTkButton(
            btn_frame, 
            text="Salvar Produto", 
            command=self.save,
            height=50,
            width=210,
            font=("Roboto Medium", 13)
        ).pack(side="right", padx=(5, 0))
        
        # Bind Enter em todos os campos para salvar
        for entry in [self.entry_name, self.entry_qty, self.entry_price, self.entry_desc]:
            entry.bind("<Return>", lambda e: self.save())
        
        # Focar no primeiro campo
        self.after(100, lambda: self.entry_name.focus())
        
    def save(self):
        try:
            name = self.entry_name.get()
            cat = self.combo_cat.get()
            qty = int(self.entry_qty.get())
            price = float(self.entry_price.get())
            desc = self.entry_desc.get()
            
            success, msg = self.parent.db.add_product(name, desc, qty, price, cat, self.parent.user_data['id'])
            
            if success:
                messagebox.showinfo("Sucesso", msg)
                self.parent.refresh_table()
                self.destroy()
            else:
                messagebox.showerror("Erro", msg)
        except ValueError:
            messagebox.showerror("Erro", "Verifique os valores numéricos.")

class SendReportWindow(ctk.CTkToplevel):
    """Janela modal para enviar relatórios via Email ou WhatsApp"""
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        
        # Configurações da Janela
        self.title("Enviar Relatório")
        self.geometry("500x500")
        self.resizable(False, False)
        
        # Tornar a janela modal e sempre no topo
        self.transient(parent)
        self.grab_set()
        self.lift()
        self.attributes('-topmost', True)
        
        # Centralizar em relação à janela pai
        self.update_idletasks()
        parent_x = parent.winfo_x()
        parent_y = parent.winfo_y()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()
        
        window_width = 500
        window_height = 500
        
        x = parent_x + (parent_width - window_width) // 2
        y = parent_y + (parent_height - window_height) // 2
        
        self.geometry(f"{window_width}x{window_height}+{x}+{y}")
        
        # Remover topmost após posicionar
        self.after(100, lambda: self.attributes('-topmost', False))
        
        self.create_content()
    
    def create_content(self):
        # Frame principal
        main_frame = ctk.CTkFrame(self)
        main_frame.pack(fill="both", expand=True, padx=30, pady=30)
        
        # Título
        ctk.CTkLabel(
            main_frame, 
            text="Escolha como enviar o relatório", 
            font=("Roboto Medium", 20)
        ).pack(pady=(10, 30))
        
        # Opção 1: Email
        email_frame = ctk.CTkFrame(main_frame, fg_color="#2C3E50", corner_radius=10)
        email_frame.pack(fill="x", pady=10, padx=10)
        
        email_content = ctk.CTkFrame(email_frame, fg_color="transparent")
        email_content.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            email_content, 
            text="📧 Email", 
            font=("Roboto Medium", 18),
            anchor="w"
        ).pack(anchor="w")
        
        ctk.CTkLabel(
            email_content, 
            text="Envie o relatório de estoque por email",
            font=("Roboto", 12),
            text_color="#BDC3C7",
            anchor="w"
        ).pack(anchor="w", pady=(5, 15))
        
        ctk.CTkButton(
            email_content,
            text="Enviar por Email",
            command=self.send_via_email,
            fg_color="#3498DB",
            hover_color="#2980B9",
            height=40,
            font=("Roboto Medium", 13)
        ).pack(fill="x")
        
        # Opção 2: WhatsApp
        whatsapp_frame = ctk.CTkFrame(main_frame, fg_color="#2C3E50", corner_radius=10)
        whatsapp_frame.pack(fill="x", pady=10, padx=10)
        
        whatsapp_content = ctk.CTkFrame(whatsapp_frame, fg_color="transparent")
        whatsapp_content.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            whatsapp_content, 
            text="💬 WhatsApp", 
            font=("Roboto Medium", 18),
            anchor="w"
        ).pack(anchor="w")
        
        ctk.CTkLabel(
            whatsapp_content, 
            text="Compartilhe o relatório via WhatsApp",
            font=("Roboto", 12),
            text_color="#BDC3C7",
            anchor="w"
        ).pack(anchor="w", pady=(5, 15))
        
        ctk.CTkButton(
            whatsapp_content,
            text="Enviar por WhatsApp",
            command=self.send_via_whatsapp,
            fg_color="#25D366",
            hover_color="#1EBE57",
            height=40,
            font=("Roboto Medium", 13)
        ).pack(fill="x")
        
        # Botão Cancelar
        ctk.CTkButton(
            main_frame,
            text="Cancelar",
            command=self.destroy,
            fg_color="gray",
            hover_color="#555555",
            height=40,
            font=("Roboto Medium", 13)
        ).pack(pady=(20, 10), fill="x", padx=10)
    
    def send_via_email(self):
        """Gera PDF do relatório e abre Outlook com anexo."""
        try:
            from app.utils.reports import ReportGenerator
            import subprocess
            
            # Gerar PDF temporário
            temp_dir = tempfile.gettempdir()
            pdf_filename = os.path.join(temp_dir, f"relatorio_estoque_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf")
            
            data = self.parent.db.get_all_products() if hasattr(self.parent, "db") else []
            if not data:
                messagebox.showinfo("Email", "Não há produtos para exportar.")
                return
            
            success, msg = ReportGenerator.generate_pdf(data, pdf_filename)
            
            if not success:
                messagebox.showerror("Erro", f"Erro ao gerar PDF: {msg}")
                return
            
            # Verificar se o arquivo foi criado
            if not os.path.exists(pdf_filename):
                messagebox.showerror("Erro", "PDF não foi gerado corretamente.")
                return
            
            # Tentar usar win32com para integração nativa com Outlook
            try:
                import win32com.client
                
                outlook = win32com.client.Dispatch("Outlook.Application")
                mail = outlook.CreateItem(0)  # 0 = olMailItem
                
                mail.Subject = f"Relatório de Estoque - {datetime.now().strftime('%d/%m/%Y')}"
                mail.Body = "Segue em anexo o relatório de estoque atualizado."
                mail.Attachments.Add(pdf_filename)
                
                mail.Display() # Mostrar janela do email
                
                messagebox.showinfo("Sucesso", "Outlook aberto com o relatório anexado!")
                self.destroy()
                return

            except Exception as e_com:
                print(f"Erro ao usar win32com: {e_com}")
                # Fallback para subprocess/startfile se win32com falhar
            
            # Abrir Outlook com anexo - método fallback via linha de comando
            try:
                # Usar caminho absoluto e aspas para lidar com espaços
                outlook_cmd = ['outlook.exe', '/c', 'ipm.note', '/a', pdf_filename]
                
                # Tentar abrir o Outlook
                process = subprocess.Popen(outlook_cmd, shell=True)
                
                # Aguardar um momento para verificar se iniciou
                import time
                time.sleep(1.0)
                
                # Verificar se o processo ainda está rodando (não falhou imediatamente)
                if process.poll() is None or process.poll() == 0:
                    messagebox.showinfo("Sucesso", "Outlook aberto com o relatório em PDF anexado!\n\nAdicione o destinatário e envie.")
                    self.destroy()
                else:
                    raise Exception("Outlook não iniciou corretamente via comando")
                    
            except Exception as e_sub:
                # Se falhar, tentar método alternativo simples (abrir o PDF)
                try:
                    os.startfile(pdf_filename)
                    messagebox.showinfo("PDF Gerado", f"O PDF foi gerado com sucesso!\n\nLocalização: {pdf_filename}\n\nO arquivo foi aberto. Você pode anexá-lo manualmente no Outlook.")
                    self.destroy()
                except:
                    messagebox.showerror("Erro", f"Não foi possível abrir o Outlook automaticamente.\n\nO PDF foi salvo em:\n{pdf_filename}\n\nAnexe-o manualmente no Outlook.")
        except Exception as e:
            messagebox.showerror("Erro ao enviar email", f"Ocorreu um erro: {e}")

    def send_via_whatsapp(self):
        """Abre WhatsApp Web diretamente."""
        try:
            # Abrir WhatsApp Web diretamente
            url = "https://web.whatsapp.com/"
            webbrowser.open_new_tab(url)
            messagebox.showinfo("WhatsApp Web", "WhatsApp Web foi aberto no navegador.\n\nVocê pode compartilhar o relatório manualmente.")
            self.destroy()  # Fechar janela após abrir
        except Exception as e:
            messagebox.showerror("Erro WhatsApp", f"Não foi possível abrir o WhatsApp Web.\n\nErro: {e}")
