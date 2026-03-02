import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
from datetime import datetime

# ------------------------
# BANCO DE DADOS
# ------------------------
conn = sqlite3.connect("clinica.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS pacientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    idade INTEGER,
    telefone TEXT,
    cpf TEXT,
    endereco TEXT,
    historico TEXT,
    data_atendimento TEXT,
    hora_atendimento TEXT,
    mes_atendimento TEXT
)
""")
conn.commit()

# ------------------------
# FUNÇÃO: SALVAR PACIENTE
# ------------------------
def salvar_paciente():
    nome = entry_nome.get()
    idade = entry_idade.get()
    telefone = entry_telefone.get()
    cpf = entry_cpf.get()
    endereco = entry_endereco.get()
    historico = entry_historico.get()

    # DATA / HORA AUTOMÁTICAS
    agora = datetime.now()
    data_atendimento = agora.strftime("%d/%m/%Y")
    hora_atendimento = agora.strftime("%H:%M")
    mes_atendimento = agora.strftime("%m")

    if nome.strip() == "":
        messagebox.showerror("Erro", "O nome é obrigatório!")
        return

    cursor.execute("""
        INSERT INTO pacientes (
            nome, idade, telefone, cpf, endereco, historico,
            data_atendimento, hora_atendimento, mes_atendimento
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (nome, idade, telefone, cpf, endereco, historico,
          data_atendimento, hora_atendimento, mes_atendimento))

    conn.commit()

    messagebox.showinfo("Sucesso", "Paciente cadastrado com data e hora!")

    entry_nome.delete(0, tk.END)
    entry_idade.delete(0, tk.END)
    entry_telefone.delete(0, tk.END)
    entry_cpf.delete(0, tk.END)
    entry_endereco.delete(0, tk.END)
    entry_historico.delete(0, tk.END)


# ------------------------
# FUNÇÃO: VER PACIENTES
# ------------------------
def ver_pacientes():
    janela = tk.Toplevel(root)
    janela.title("Pacientes cadastrados")
    janela.geometry("900x450")

    tree = ttk.Treeview(janela, columns=(
        "nome", "idade", "telefone", "cpf", "endereco", "historico",
        "data_atendimento", "hora_atendimento", "mes_atendimento"
    ), show="headings")

    tree.heading("nome", text="Nome")
    tree.heading("idade", text="Idade")
    tree.heading("telefone", text="Telefone")
    tree.heading("cpf", text="CPF")
    tree.heading("endereco", text="Endereço")
    tree.heading("historico", text="Histórico")
    tree.heading("data_atendimento", text="Data")
    tree.heading("hora_atendimento", text="Hora")
    tree.heading("mes_atendimento", text="Mês")

    tree.pack(fill=tk.BOTH, expand=True)

    cursor.execute("""
        SELECT nome, idade, telefone, cpf, endereco, historico,
               data_atendimento, hora_atendimento, mes_atendimento
        FROM pacientes
    """)
    registros = cursor.fetchall()

    for r in registros:
        tree.insert("", tk.END, values=r)


# ------------------------
# INTERFACE GRÁFICA
# ------------------------
root = tk.Tk()
root.title("Cadastro de Pacientes - Clínica de Fisioterapia")
root.geometry("450x650")

tk.Label(root, text="Nome:").pack()
entry_nome = tk.Entry(root, width=40)
entry_nome.pack()

tk.Label(root, text="Idade:").pack()
entry_idade = tk.Entry(root, width=40)
entry_idade.pack()

tk.Label(root, text="Telefone:").pack()
entry_telefone = tk.Entry(root, width=40)
entry_telefone.pack()

tk.Label(root, text="CPF:").pack()
entry_cpf = tk.Entry(root, width=40)
entry_cpf.pack()

tk.Label(root, text="Endereço:").pack()
entry_endereco = tk.Entry(root, width=40)
entry_endereco.pack()

tk.Label(root, text="Histórico médico:").pack()
entry_historico = tk.Entry(root, width=40)
entry_historico.pack()

tk.Label(root, text="(Data, hora e mês serão adicionados automaticamente)").pack(pady=5)

tk.Button(root, text="Salvar Paciente", command=salvar_paciente).pack(pady=10)
tk.Button(root, text="Ver Pacientes", command=ver_pacientes).pack(pady=10)

root.mainloop()


# Criar tabela
cursor.execute("""
CREATE TABLE IF NOT EXISTS pacientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    idade INTEGER,
    telefone TEXT,
    cpf TEXT,
    endereco TEXT,
    historico TEXT
)
""")

# ADICIONAR NOVAS COLUNAS SE NÃO EXISTIREM
try:
    cursor.execute("ALTER TABLE pacientes ADD COLUMN data_atendimento TEXT")
except:
    pass

try:
    cursor.execute("ALTER TABLE pacientes ADD COLUMN hora_atendimento TEXT")
except:
    pass

try:
    cursor.execute("ALTER TABLE pacientes ADD COLUMN mes_atendimento TEXT")
except:
    pass

conn.commit()
