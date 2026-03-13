import sqlite3
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

# banco
conn = sqlite3.connect("mensagens.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS mensagens (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    texto TEXT
)
""")

conn.commit()

# salvar
def salvar():
    texto = caixa.get("1.0", tk.END).strip()

    if texto == "":
        messagebox.showwarning("Aviso", "Digite uma mensagem")
        return

    cursor.execute("INSERT INTO mensagens (texto) VALUES (?)", (texto,))
    conn.commit()

    caixa.delete("1.0", tk.END)
    carregar()

# carregar tabela
def carregar():

    for item in tabela.get_children():
        tabela.delete(item)

    cursor.execute("SELECT id, texto FROM mensagens ORDER BY id DESC")

    for row in cursor.fetchall():
        tabela.insert("", "end", values=row)

# selecionar
def selecionar(event):

    item = tabela.focus()

    if not item:
        return

    dados = tabela.item(item, "values")

    global id_selecionado
    id_selecionado = dados[0]

    caixa.delete("1.0", tk.END)
    caixa.insert(tk.END, dados[1])

# editar
def editar():

    texto = caixa.get("1.0", tk.END).strip()

    cursor.execute("UPDATE mensagens SET texto=? WHERE id=?", (texto, id_selecionado))
    conn.commit()

    carregar()

# apagar
def apagar():

    cursor.execute("DELETE FROM mensagens WHERE id=?", (id_selecionado,))
    conn.commit()

    caixa.delete("1.0", tk.END)
    carregar()

# copiar
def copiar():

    texto = caixa.get("1.0", tk.END).strip()

    janela.clipboard_clear()
    janela.clipboard_append(texto)

    messagebox.showinfo("Copiado", "Mensagem copiada")

# interface
janela = tk.Tk()
janela.title("Banco de Mensagens")
janela.geometry("700x500")

# caixa texto
caixa = tk.Text(janela, height=5)
caixa.pack(fill="x", padx=10, pady=10)

# botões
frame = tk.Frame(janela)
frame.pack(pady=5)

tk.Button(frame, text="Salvar", command=salvar).pack(side="left", padx=5)
tk.Button(frame, text="Editar", command=editar).pack(side="left", padx=5)
tk.Button(frame, text="Apagar", command=apagar).pack(side="left", padx=5)
tk.Button(frame, text="Copiar", command=copiar).pack(side="left", padx=5)

# tabela
tabela = ttk.Treeview(janela, columns=("ID","Mensagem"), show="headings")

tabela.heading("ID", text="ID")
tabela.heading("Mensagem", text="Mensagem")

tabela.column("ID", width=50)
tabela.column("Mensagem", width=600)

tabela.pack(fill="both", expand=True, padx=10, pady=10)

tabela.bind("<<TreeviewSelect>>", selecionar)

carregar()

janela.mainloop()
