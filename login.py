import tkinter as tk
from tkinter import messagebox
from dashboard import abrir_dashboard

# ----- Dados em Memória RAM -----
usuarios = {
    "admin": "1234",
    "user": "senha"
}

# Variáveis globais para widgets
janela_login = None
entry_usuario = None
entry_senha = None

def autenticar():
    usuario = entry_usuario.get()
    senha = entry_senha.get()

    if usuario in usuarios and usuarios[usuario] == senha:
        janela_login.destroy()  # Fecha a tela de login
        abrir_dashboard(usuario)
    else:
        messagebox.showerror("Erro", "Usuário ou senha incorretos!")

def tela_login():
    global janela_login, entry_usuario, entry_senha

    janela_login = tk.Tk()
    janela_login.title("Login")
    janela_login.geometry("300x200")
    janela_login.resizable(False,False)

    tk.Label(janela_login, text="Usuário:").place(x=30, y=30)
    entry_usuario = tk.Entry(janela_login)
    entry_usuario.place(x=100, y=30)

    tk.Label(janela_login, text="Senha:").place(x=30, y=70)
    entry_senha = tk.Entry(janela_login, show="*")
    entry_senha.place(x=100, y=70)

    tk.Button(janela_login, text="Entrar", command=autenticar).place(x=120, y=120)

    janela_login.mainloop()
