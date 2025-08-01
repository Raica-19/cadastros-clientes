import tkinter as tk
from tkinter import messagebox
from dashboard import abrir_dashboard

# ----- Dados em Memória RAM -----
usuarios = {
    "admin": "1234",
    "user": "senha",
    "Raica": "xyz",
}

# Variáveis globais para widgets
janela_login = None
entry_usuario = None
entry_senha = None


def autenticar():
    usuario = entry_usuario.get()
    senha = entry_senha.get()

    # Validação básica
    if not usuario or not senha:
        messagebox.showwarning("Aviso", "Preencha todos os campos!")
        return

    # Verificar usuário e senha
    if usuario in usuarios and usuarios[usuario] == senha:
        confirmar_senha(usuario, senha)  # Abre a janela de confirmação
    else:
        messagebox.showerror("Erro", "Usuário ou senha incorretos!")


def confirmar_senha(usuario, senha):
    """Abre uma janela para confirmar a senha antes de abrir o dashboard"""
    janela_confirma = tk.Toplevel(janela_login)
    janela_confirma.title("Confirmação de Senha")
    janela_confirma.geometry("300x150")
    janela_confirma.resizable(False, False)

    tk.Label(janela_confirma, text="Confirme sua senha:").place(x=30, y=30)
    entry_confirma = tk.Entry(janela_confirma, show="*")
    entry_confirma.place(x=150, y=30)

    def verificar_confirmacao():
        if entry_confirma.get() == senha:
            messagebox.showinfo("Sucesso", "Login confirmado!")
            janela_confirma.destroy()
            janela_login.destroy()
            abrir_dashboard(usuario)
        else:
            messagebox.showerror("Erro", "A confirmação de senha não coincide!")

    tk.Button(janela_confirma, text="Confirmar", command=verificar_confirmacao).place(x=110, y=80)


def tela_login():
    global janela_login, entry_usuario, entry_senha

    janela_login = tk.Tk()
    janela_login.title("Login")
    janela_login.geometry("300x200")
    janela_login.resizable(False, False)

    tk.Label(janela_login, text="Usuário:").place(x=30, y=30)
    entry_usuario = tk.Entry(janela_login)
    entry_usuario.place(x=130, y=30)

    tk.Label(janela_login, text="Senha:").place(x=30, y=70)
    entry_senha = tk.Entry(janela_login, show="*")
    entry_senha.place(x=130, y=70)

    tk.Button(janela_login, text="Entrar", command=autenticar).place(x=120, y=120)

    janela_login.mainloop()


if __name__ == "__main__":
    tela_login()

