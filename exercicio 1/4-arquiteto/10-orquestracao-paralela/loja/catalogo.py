import sqlite3

DB = "loja.db"


def buscar_por_categoria(categoria):
    con = sqlite3.connect(DB)
    rows = con.execute(f"SELECT id, nome, preco FROM produtos WHERE categoria = '{categoria}'").fetchall()
    return rows


def produtos_com_estoque(ids):
    con = sqlite3.connect(DB)
    resultado = []
    for pid in ids:
        row = con.execute("SELECT id, nome, estoque FROM produtos WHERE id = ?", (pid,)).fetchone()
        if row and row[2] > 0:
            resultado.append(row)
    return resultado


def nomes_unicos(produtos):
    unicos = []
    for p in produtos:
        if p["nome"] not in unicos:
            unicos.append(p["nome"])
    return unicos
