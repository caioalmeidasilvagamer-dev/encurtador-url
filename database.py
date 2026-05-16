import sqlite3
import secrets

def criar_tabela():
    with sqlite3.connect("links.db") as criar_banco:
        criar_banco.execute("""
            CREATE TABLE IF NOT EXISTS links (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                codinome_url    TEXT NOT NULL,
                url_longa TEXT NOT NULL,
                criado_em TEXT DEFAULT (datetime('now', '-3 hours'))
            )
        """)

def cria_codinome(url_longa):
    codinome_url = secrets.token_urlsafe(6)
    with sqlite3.connect("links.db") as criar_banco:
        criar_banco.execute("""
            INSERT INTO links (codinome_url, url_longa) VALUES (?, ?)
        """, (codinome_url, url_longa))
    return codinome_url 

def buscar_link(codinome_url):
    with sqlite3.connect("links.db") as criar_banco:
        cursor = criar_banco.execute("""
            SELECT url_longa FROM links WHERE codinome_url = ?
        """, (codinome_url,))
        resultado = cursor.fetchone()
        return resultado[0] if resultado else None
    
def listar_links():
    with sqlite3.connect("links.db") as criar_banco:
        cursor = criar_banco.execute("""
            SELECT codinome_url, url_longa, criado_em FROM links ORDER BY criado_em DESC
        """)
        return cursor.fetchall()