import customtkinter as ctk
from app.ui.login import LoginWindow
from app.ui.main_window import MainWindow
import ctypes
import sys

def main():
    # Configurar AppUserModelID para Windows (ícone na barra de tarefas)
    if sys.platform == 'win32':
        try:
            myappid = 'controleestoque.app.v1.0'
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
        except Exception as e:
            print(f"Erro ao configurar AppUserModelID: {e}")
    
    # Configuração Global
    ctk.set_appearance_mode("Dark")
    ctk.set_default_color_theme("dark-blue")
    
    # Iniciar Login
    app = LoginWindow()
    app.mainloop()
    
    # Se login bem sucedido (user_data definido), abrir Main
    if app.user_data:
        main_app = MainWindow(app.user_data)
        main_app.mainloop()

if __name__ == "__main__":
    main()
