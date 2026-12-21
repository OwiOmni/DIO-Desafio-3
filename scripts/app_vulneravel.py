"""
ATENÇÃO: CÓDIGO INTENCIONALMENTE VULNERÁVEL (APENAS PARA FINS EDUCACIONAIS)

Este script reproduz o exemplo da aula para testar a análise do DIO Agent (AppSec).
Ele contém uma falha crítica de SQL Injection por concatenar diretamente a entrada
do usuário na consulta SQL. Nunca utilize este padrão em aplicações reais.
"""

import sqlite3


def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()

    # Vulnerabilidade: concatenação direta de strings (SQL Injection)
    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"

    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Acesso Permitido!"
    else:
        return "Acesso Negado."
