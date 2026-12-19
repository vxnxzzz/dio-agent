"""Exemplo didático de consulta vulnerável a SQL Injection.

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
        "INSERT INTO usuarios VALUES ('aluno', 'senha123')"
    )
    return conexao


def autenticar(conexao, usuario, senha):
    # PROPOSITALMENTE INSEGURO:
    # os valores recebidos são concatenados diretamente à consulta.
    consulta = (
        "SELECT usuario FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    return conexao.execute(consulta).fetchone()


if __name__ == "__main__":
    banco = criar_banco()
    nome = input("Usuário fictício: ")
    senha = input("Senha fictícia: ")

    try:
        resultado = autenticar(banco, nome, senha)
        print("Acesso concedido." if resultado else "Acesso negado.")
    except sqlite3.Error as erro:
        print(f"Erro no exemplo: {erro}")
    finally:
        banco.close()
