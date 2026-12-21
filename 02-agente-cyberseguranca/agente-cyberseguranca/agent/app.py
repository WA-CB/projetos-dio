import sqlite3


def fazer_login(usuario, senha):
    query = "SELECT 1 FROM usuario WHERE username = ? AND password = ? LIMIT 1"

    with sqlite3.connect("banco_de_dados.db") as conexao:
        resultado = conexao.execute(query, (usuario, senha)).fetchone()

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."

