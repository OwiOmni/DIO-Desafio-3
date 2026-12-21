"""
VERSÃO CORRIGIDA E SEGURA (CONSULTA PARAMETRIZADA)

Este script corrige a falha de SQL Injection do arquivo app_vulneravel.py
utilizando placeholders (?) no SQLite, separando o comando SQL dos dados
enviados pelo usuário.
"""

import sqlite3


def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()

    # Correção: uso de consulta parametrizada (Prepared Statement)
    query = "SELECT * FROM usuarios WHERE username = ? AND password = ?"

    cursor.execute(query, (usuario, senha))
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Acesso Permitido!"
    else:
        return "Acesso Negado."
