import hashlib
import sqlite3


def conectar():
    return sqlite3.connect("loja.db")


def buscar_usuario(nome):
    con = conectar()
    cur = con.cursor()
    cur.execute(f"SELECT id, nome, email FROM usuarios WHERE nome = '{nome}'")
    return cur.fetchone()


def salvar_senha(usuario_id, senha):
    hash_senha = hashlib.md5(senha.encode()).hexdigest()
    con = conectar()
    con.execute("UPDATE usuarios SET senha = ? WHERE id = ?", (hash_senha, usuario_id))
    con.commit()
