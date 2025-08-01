import tkinter as tk
from tkinter import messagebox
import json
import os

ARQUIVO_CLIENTES = "clientes.json"

def gerar_novo_id(clientes):
    if not clientes:
        return 1
    else:
        return max(c["id"] for c in clientes) + 1

def salvar_cliente(nome, cpf, email, telefone, endereco, janela):
    if not nome.strip():
        messagebox.showerror("Erro", "O campo Nome não pode estar vazio!")
        return
    elif not cpf.strip():
        messagebox.showerror("Erro", "O campo CPF não pode estar vazio!")
        return
    elif not email.strip():
        messagebox.showerror("Erro", "O campo E-mail não pode estar vazio!")
        return
    elif not telefone.strip():
        messagebox.showerror("Erro", "O campo Telefone não pode estar vazio!")
        return
    elif not endereco.strip():
        messagebox.showerror("Erro", "O campo Endereço não pode estar vazio!")
        return

    if os.path.exists(ARQUIVO_CLIENTES):
        with open(ARQUIVO_CLIENTES, "r", encoding="utf-8") as f:
            try:
                clientes = json.load(f)
            except json.JSONDecodeError:
                clientes = []
    else:
        clientes = []

    novo_id = gerar_novo_id(clientes)

    cliente = {
        "id": novo_id,
        "nome": nome.strip(),
        "cpf": cpf.strip(),
        "email": email.strip(),
        "telefone": telefone.strip(),
        "endereco": endereco.strip()
    }

    clientes.append(cliente)
    with open(ARQUIVO_CLIENTES, "w", encoding="utf-8") as f:
        json.dump(clientes, f, ensure_ascii=False, indent=4)

    messagebox.showinfo("Sucesso", f"Cliente ID {novo_id} cadastrado com sucesso!")
    janela.destroy()

def abrir_cadastro(master=None):
    """Abre a janela de cadastro de clientes como Toplevel"""
    cadastro = tk.Toplevel(master)
    cadastro.title("Cadastro de Cliente")
    cadastro.geometry("350x300")
    cadastro.resizable(False, False)

    tk.Label(cadastro, text="Nome:").place(x=20, y=20)
    entry_nome = tk.Entry(cadastro, width=30)
    entry_nome.place(x=100, y=20)

    tk.Label(cadastro, text="CPF:").place(x=20, y=60)
    entry_cpf = tk.Entry(cadastro, width=30)
    entry_cpf.place(x=100, y=60)

    tk.Label(cadastro, text="E-mail:").place(x=20, y=100)
    entry_email = tk.Entry(cadastro, width=30)
    entry_email.place(x=100, y=100)

    tk.Label(cadastro, text="Telefone:").place(x=20, y=140)
    entry_telefone = tk.Entry(cadastro, width=30)
    entry_telefone.place(x=100, y=140)

    tk.Label(cadastro, text="Endereço:").place(x=20, y=180)
    entry_endereco = tk.Entry(cadastro, width=30)
    entry_endereco.place(x=100, y=180)

    tk.Button(
        cadastro,
        text="Salvar",
        command=lambda: salvar_cliente(
            entry_nome.get(),
            entry_cpf.get(),
            entry_email.get(),
            entry_telefone.get(),
            entry_endereco.get(),
            cadastro
        )
    ).place(x=140, y=230)

    return cadastro