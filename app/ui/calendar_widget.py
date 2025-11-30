import customtkinter as ctk
import calendar
import holidays
from datetime import datetime, date

class CalendarPopup(ctk.CTkToplevel):
    def __init__(self, parent, current_date=None):
        super().__init__(parent)
        self.parent = parent
        
        # Data inicial
        self.current_date = current_date if current_date else datetime.now()
        self.year = self.current_date.year
        self.month = self.current_date.month
        
        # Feriados BR
        self.br_holidays = holidays.BR(language='pt_BR')
        
        # Configurações da Janela
        self.title("Calendário")
        self.geometry("400x450")
        self.resizable(False, False)
        
        # Tornar modal
        self.transient(parent)
        self.grab_set()
        self.lift()
        self.attributes('-topmost', True)
        
        # Centralizar
        self.update_idletasks()
        try:
            parent_x = parent.winfo_x()
            parent_y = parent.winfo_y()
            parent_width = parent.winfo_width()
            parent_height = parent.winfo_height()
            
            window_width = 400
            window_height = 450
            
            x = parent_x + (parent_width - window_width) // 2
            y = parent_y + (parent_height - window_height) // 2
            self.geometry(f"{window_width}x{window_height}+{x}+{y}")
        except:
            self.center_window()
            
        self.after(100, lambda: self.attributes('-topmost', False))
        
        self.create_widgets()
        self.update_calendar()
        
    def center_window(self):
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width - 400) // 2
        y = (screen_height - 450) // 2
        self.geometry(f"400x450+{x}+{y}")

    def create_widgets(self):
        # Frame Principal
        self.main_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Header (Mês/Ano e Navegação)
        self.header_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.header_frame.pack(fill="x", pady=(0, 10))
        
        self.btn_prev = ctk.CTkButton(
            self.header_frame, 
            text="<", 
            width=40, 
            command=self.prev_month,
            fg_color="#2C3E50",
            hover_color="#34495E"
        )
        self.btn_prev.pack(side="left")
        
        self.lbl_month_year = ctk.CTkLabel(
            self.header_frame, 
            text="", 
            font=("Roboto Medium", 18)
        )
        self.lbl_month_year.pack(side="left", expand=True)
        
        self.btn_next = ctk.CTkButton(
            self.header_frame, 
            text=">", 
            width=40, 
            command=self.next_month,
            fg_color="#2C3E50",
            hover_color="#34495E"
        )
        self.btn_next.pack(side="right")
        
        # Dias da Semana
        self.week_header = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.week_header.pack(fill="x")
        
        days = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"]
        for i, day in enumerate(days):
            lbl = ctk.CTkLabel(
                self.week_header, 
                text=day, 
                width=50, 
                font=("Roboto", 12, "bold"),
                text_color="#BDC3C7"
            )
            lbl.grid(row=0, column=i, padx=2, pady=5)
            self.week_header.grid_columnconfigure(i, weight=1)
            
        # Grid do Calendário
        self.calendar_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.calendar_frame.pack(fill="both", expand=True)
        
        # Legenda Feriados
        self.footer_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.footer_frame.pack(fill="x", pady=(10, 0))
        
        ctk.CTkLabel(self.footer_frame, text="■ Hoje", text_color="#3498DB", font=("Arial", 10)).pack(side="left", padx=5)
        ctk.CTkLabel(self.footer_frame, text="■ Feriado", text_color="#E74C3C", font=("Arial", 10)).pack(side="left", padx=5)
        
        # Área para nomes dos feriados
        self.holiday_list_frame = ctk.CTkFrame(self.main_frame, fg_color="#2C3E50", corner_radius=5)
        self.holiday_list_frame.pack(fill="x", pady=(10, 0), padx=5)
        
        self.lbl_holidays = ctk.CTkLabel(
            self.holiday_list_frame, 
            text="", 
            font=("Roboto", 11), 
            text_color="#ECF0F1",
            justify="left",
            anchor="w"
        )
        self.lbl_holidays.pack(fill="both", expand=True, padx=10, pady=5)
        
    def update_calendar(self):
        # Limpar grid anterior
        for widget in self.calendar_frame.winfo_children():
            widget.destroy()
            
        # Atualizar Título
        month_name = calendar.month_name[self.month]
        # Tradução simples dos meses
        pt_months = {
            "January": "Janeiro", "February": "Fevereiro", "March": "Março",
            "April": "Abril", "May": "Maio", "June": "Junho",
            "July": "Julho", "August": "Agosto", "September": "Setembro",
            "October": "Outubro", "November": "Novembro", "December": "Dezembro"
        }
        display_month = pt_months.get(month_name, month_name)
        
        self.lbl_month_year.configure(text=f"{display_month} {self.year}")
        
        # Obter dias do mês
        cal = calendar.monthcalendar(self.year, self.month)
        
        today = date.today()
        month_holidays = [] # Lista para armazenar feriados do mês
        
        for r, week in enumerate(cal):
            for c, day in enumerate(week):
                if day == 0:
                    continue
                    
                current_date_obj = date(self.year, self.month, day)
                is_today = (current_date_obj == today)
                is_holiday = current_date_obj in self.br_holidays
                holiday_name = self.br_holidays.get(current_date_obj)
                
                if is_holiday:
                    month_holidays.append(f"{day:02d}/{self.month:02d}: {holiday_name}")
                
                # Cores
                fg_color = "transparent"
                border_color = "transparent"
                border_width = 0
                text_color = "white"
                
                if is_today:
                    fg_color = "#3498DB" # Azul
                elif is_holiday:
                    fg_color = "#E74C3C" # Vermelho
                    
                btn = ctk.CTkButton(
                    self.calendar_frame,
                    text=str(day),
                    width=40,
                    height=40,
                    fg_color=fg_color,
                    text_color=text_color,
                    hover_color="#2980B9" if is_today else ("#C0392B" if is_holiday else "#2C3E50"),
                    command=lambda d=day, h=holiday_name: self.on_day_click(d, h)
                )
                btn.grid(row=r, column=c, padx=2, pady=2, sticky="nsew")
        
        # Atualizar lista de feriados no rodapé
        if month_holidays:
            self.lbl_holidays.configure(text="\n".join(month_holidays))
            self.holiday_list_frame.pack(fill="x", pady=(10, 0), padx=5) # Mostrar se tiver feriados
        else:
            self.lbl_holidays.configure(text="Nenhum feriado neste mês")
            self.holiday_list_frame.pack_forget() # Opcional: esconder se não tiver
            # Ou manter visível: self.holiday_list_frame.pack(fill="x", pady=(10, 0), padx=5)

        # Configurar peso das colunas
        for i in range(7):
            self.calendar_frame.grid_columnconfigure(i, weight=1)

    def prev_month(self):
        self.month -= 1
        if self.month < 1:
            self.month = 12
            self.year -= 1
        self.update_calendar()
        
    def next_month(self):
        self.month += 1
        if self.month > 12:
            self.month = 1
            self.year += 1
        self.update_calendar()
        
    def on_day_click(self, day, holiday_name=None):
        if holiday_name:
             self.lbl_holidays.configure(text=f"{day:02d}/{self.month:02d}: {holiday_name}")
             self.holiday_list_frame.pack(fill="x", pady=(10, 0), padx=5)

