import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "produtos.db")


def get_conexao():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def iniciar_banco():
    conn = get_conexao()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            nome        TEXT    NOT NULL,
            preco       REAL    NOT NULL,
            quantidade  INTEGER NOT NULL DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()
