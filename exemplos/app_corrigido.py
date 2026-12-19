"""Exemplo didático de autenticação com consulta parametrizada.

Use somente como demonstração local, com dados fictícios.
Este arquivo não se conecta a serviços externos.
"""

import sqlite3


def criar_banco():
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios (usuario TEXT, senha TEXT)"
    )
    conexao.execute(
        "INSERT INTO usuarios VALUES (?, ?)",
        ("aluno", "senha123"),
    )
    return conexao


def autenticar(conexao, usuario, senha):
    # CORREÇÃO:
    # os valores são enviados separadamente da instrução SQL.
    consulta = (
        "SELECT usuario FROM usuarios "
        "WHERE usuario = ? AND senha = ?"
    )
    return conexao.execute(consulta, (usuario, senha)).fetchone()


if __name__ == "__main__":
    banco = criar_banco()
    nome = input("Usuário fictício: ")
    senha = input("Senha fictícia: ")

    resultado = autenticar(banco, nome, senha)
    print("Acesso concedido." if resultado else "Acesso negado.")
    banco.close()
