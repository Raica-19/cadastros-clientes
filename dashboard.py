import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from cadastro import abrir_cadastro

ARQUIVO_CLIENTES = "clientes.json"

def carregar_clientes(tree):
    """Carrega os clientes do JSON e popula a Treeview"""
    for item in tree.get_children():
        tree.delete(item)

    if os.path.exists(ARQUIVO_CLIENTES):
        with open(ARQUIVO_CLIENTES, "r", encoding="utf-8") as f:
            try:
                clientes = json.load(f)
            except json.JSONDecodeError:
                clientes = []
    else:
        clientes = []

    for cliente in clientes:
        tree.insert("", "end", values=(
            cliente["id"],
            cliente["nome"],
            cliente["cpf"],
            cliente["email"],
            cliente["telefone"],
            cliente["endereco"],
        ))

def excluir_cliente(tree):
    """Exclui o cliente selecionado do JSON e da Treeview"""
    selecionado = tree.selection()
    if not selecionado:
        messagebox.showwarning("Aviso", "Selecione um cliente para excluir.")
        return

    item = tree.item(selecionado)
    cliente_id = item["values"][0]

    if os.path.exists(ARQUIVO_CLIENTES):
        with open(ARQUIVO_CLIENTES, "r", encoding="utf-8") as f:
            try:
                clientes = json.load(f)
            except json.JSONDecodeError:
                clientes = []
    else:
        clientes = []

    clientes = [c for c in clientes if c["id"] != cliente_id]
    with open(ARQUIVO_CLIENTES, "w", encoding="utf-8") as f:
        json.dump(clientes, f, ensure_ascii=False, indent=4)

    carregar_clientes(tree)
    messagebox.showinfo("Sucesso", "Cliente excluído com sucesso!")

def editar_cliente(tree):
    """Permite editar os dados de um cliente selecionado"""
    selecionado = tree.selection()
    if not selecionado:
        messagebox.showwarning("Aviso", "Selecione um cliente para editar.")
        return

    item = tree.item(selecionado)
    cliente_id = item["values"][0]

    # Carregar clientes do JSON
    with open(ARQUIVO_CLIENTES, "r", encoding="utf-8") as f:
        clientes = json.load(f)

    cliente = next((c for c in clientes if c["id"] == cliente_id), None)
    if not cliente:
        messagebox.showerror("Erro", "Cliente não encontrado!")
        return

    # Criar janela de edição
    janela_editar = tk.Toplevel()
    janela_editar.title(f"Editar Cliente ID {cliente_id}")
    janela_editar.geometry("350x300")
    janela_editar.resizable(False, False)

    # Campos
    tk.Label(janela_editar, text="Nome:").place(x=20, y=20)
    entry_nome = tk.Entry(janela_editar, width=30)
    entry_nome.place(x=100, y=20)
    entry_nome.insert(0, cliente["nome"])

    tk.Label(janela_editar, text="CPF:").place(x=20, y=60)
    entry_cpf = tk.Entry(janela_editar, width=30)
    entry_cpf.place(x=100, y=60)
    entry_cpf.insert(0, cliente["cpf"])

    tk.Label(janela_editar, text="E-mail:").place(x=20, y=100)
    entry_email = tk.Entry(janela_editar, width=30)
    entry_email.place(x=100, y=100)
    entry_email.insert(0, cliente["email"])

    tk.Label(janela_editar, text="Telefone:").place(x=20, y=140)
    entry_telefone = tk.Entry(janela_editar, width=30)
    entry_telefone.place(x=100, y=140)
    entry_telefone.insert(0, cliente["telefone"])

    tk.Label(janela_editar, text="Endereço:").place(x=20, y=180)
    entry_endereco = tk.Entry(janela_editar, width=30)
    entry_endereco.place(x=100, y=180)
    entry_endereco.insert(0, cliente["endereco"])

    def salvar_edicao():
        cliente["nome"] = entry_nome.get().strip()
        cliente["cpf"] = entry_cpf.get().strip()
        cliente["email"] = entry_email.get().strip()
        cliente["telefone"] = entry_telefone.get().strip()
        cliente["endereco"] = entry_endereco.get().strip()

        # Validações simples
        if not all([cliente["nome"], cliente["cpf"], cliente["email"], cliente["telefone"], cliente["endereco"]]):
            messagebox.showerror("Erro", "Todos os campos devem ser preenchidos!")
            return

        # Salvar alterações no JSON
        with open(ARQUIVO_CLIENTES, "w", encoding="utf-8") as f:
            json.dump(clientes, f, ensure_ascii=False, indent=4)

        carregar_clientes(tree)
        messagebox.showinfo("Sucesso", "Cliente atualizado com sucesso!")
        janela_editar.destroy()

    tk.Button(janela_editar, text="Salvar", command=salvar_edicao).place(x=140, y=230)

def adicionar_cliente(tree, master):
    """Abre a tela de cadastro e atualiza Treeview após fechamento"""
    janela_cadastro = abrir_cadastro(master)
    master.wait_window(janela_cadastro)
    carregar_clientes(tree)

def abrir_dashboard(usuario):
    janela = tk.Tk()
    janela.title("Cadastro de Clientes")
    janela.geometry("650x400")

    tk.Label(janela, text=f"Bem-vindo, {usuario}!", font=("Arial", 14)).place(x=20, y=10)

    frame_tree = tk.Frame(janela)
    frame_tree.place(x=20, y=50, width=610, height=250)

    colunas = ("id", "nome", "cpf", "email", "telefone", "endereco")
    tree = ttk.Treeview(frame_tree, columns=colunas, show="headings", height=10)

    for coluna in colunas:
        tree.heading(coluna, text=coluna.upper())

    tree.column("id", width=50)
    tree.column("nome", width=150)
    tree.column("cpf", width=120)
    tree.column("email", width=180)
    tree.column("telefone", width=120)
    tree.column("endereco", width=200)

    scrollbar_x = tk.Scrollbar(frame_tree, orient="horizontal", command=tree.xview)
    tree.configure(xscrollcommand=scrollbar_x.set)

    scrollbar_y = tk.Scrollbar(frame_tree, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar_y.set)

    tree.grid(row=0, column=0, sticky="nsew")
    scrollbar_x.grid(row=1, column=0, sticky="ew")
    scrollbar_y.grid(row=0, column=1, sticky="ns")

    frame_tree.grid_rowconfigure(0, weight=1)
    frame_tree.grid_columnconfigure(0, weight=1)

    tk.Button(janela, text="Adicionar", command=lambda: adicionar_cliente(tree, janela)).place(x=422, y=10)
    tk.Button(janela, text="Editar", command=lambda: editar_cliente(tree)).place(x=510, y=10)
    tk.Button(janela, text="Excluir", command=lambda: excluir_cliente(tree)).place(x=575, y=10)

    carregar_clientes(tree)
    janela.mainloop()

if __name__ == "__main__":
    abrir_dashboard("Nunes")


