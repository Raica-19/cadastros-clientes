import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from cadastro import abrir_cadastro

ARQUIVO_CLIENTES = "clientes.json"

def carregar_clientes(tree):
    """Carrega os clientes do JSON e popula a Treeview"""
    # Limpa a Treeview antes
    for item in tree.get_children():
        tree.delete(item)

    # Carrega dados do arquivo
    if os.path.exists(ARQUIVO_CLIENTES):
        with open(ARQUIVO_CLIENTES, "r", encoding="utf-8") as f:
            try:
                clientes = json.load(f)
            except json.JSONDecodeError:
                clientes = []
    else:
        clientes = []

    # Popula a Treeview
    for cliente in clientes:
        tree.insert("", "end", values=(
            cliente["id"],
            cliente["nome"],
            cliente["cpf"],
            cliente["email"],
            cliente["telefone"]
        ))


def excluir_cliente(tree):
    """Exclui o cliente selecionado do JSON e da Treeview"""
    selecionado = tree.selection()
    if not selecionado:
        messagebox.showwarning("Aviso", "Selecione um cliente para excluir.")
        return

    item = tree.item(selecionado)
    cliente_id = item["values"][0]

    # Lê os clientes do JSON
    if os.path.exists(ARQUIVO_CLIENTES):
        with open(ARQUIVO_CLIENTES, "r", encoding="utf-8") as f:
            try:
                clientes = json.load(f)
            except json.JSONDecodeError:
                clientes = []
    else:
        clientes = []

    # Remove da lista e salva novamente
    clientes = [c for c in clientes if c["id"] != cliente_id]
    with open(ARQUIVO_CLIENTES, "w", encoding="utf-8") as f:
        json.dump(clientes, f, ensure_ascii=False, indent=4)

    carregar_clientes(tree)  # Atualiza a Treeview
    messagebox.showinfo("Sucesso", "Cliente excluído com sucesso!")


def editar_cliente(tree):
    """Função placeholder (ainda não implementada)"""
    messagebox.showinfo("Editar", "Função de edição será implementada depois.")


def adicionar_cliente(tree, master):
    """Abre a tela de cadastro e atualiza Treeview após fechamento"""
    janela_cadastro = abrir_cadastro(master)
    master.wait_window(janela_cadastro)  # Aguarda a janela ser fechada
    carregar_clientes(tree)              # Atualiza a Treeview


def abrir_dashboard(usuario):
    janela = tk.Tk()
    janela.title("Cadastro de Clientes")
    janela.geometry("650x400")

    tk.Label(janela, text=f"Bem-vindo, {usuario}!", font=("Arial", 14)).place(x=20, y=10)

    # Treeview
    colunas = ("id", "nome", "cpf", "email", "telefone")
    tree = ttk.Treeview(janela, columns=colunas, show="headings", height=10)

    for coluna in colunas:
        tree.heading(coluna, text=coluna.upper())

    tree.column("id", width=50)
    tree.column("nome", width=150)
    tree.column("cpf", width=120)
    tree.column("email", width=180)
    tree.column("telefone", width=120)

    tree.place(x=20, y=50)

    # Botões
    tk.Button(janela, text="Adicionar", command=lambda: adicionar_cliente(tree, janela)).place(x=422, y=10)
    tk.Button(janela, text="Editar", command=lambda: editar_cliente(tree)).place(x=510, y=10)
    tk.Button(janela, text="Excluir", command=lambda: excluir_cliente(tree)).place(x=575, y=10)

    # Carregar dados iniciais
    carregar_clientes(tree)

    janela.mainloop()


if __name__ == "__main__":
    abrir_dashboard("Nunes")