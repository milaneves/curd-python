from database.db import get_conexao


def criar_produto(nome: str, preco: float, quantidade: int) -> int:
    conn = get_conexao()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO produtos (nome, preco, quantidade) VALUES (?, ?, ?)",
        (nome, preco, quantidade),
    )
    conn.commit()
    produto_id = cursor.lastrowid
    conn.close()
    return produto_id


def listar_produtos() -> list[dict]:
    conn = get_conexao()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM produtos ORDER BY id")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def buscar_produto(produto_id: int) -> dict | None:
    conn = get_conexao()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM produtos WHERE id = ?", (produto_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None


def atualizar_produto(produto_id: int, nome: str, preco: float, quantidade: int) -> bool:
    conn = get_conexao()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE produtos SET nome = ?, preco = ?, quantidade = ? WHERE id = ?",
        (nome, preco, quantidade, produto_id),
    )
    conn.commit()
    atualizado = cursor.rowcount > 0
    conn.close()
    return atualizado


def deletar_produto(produto_id: int) -> bool:
    conn = get_conexao()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM produtos WHERE id = ?", (produto_id,))
    conn.commit()
    deletado = cursor.rowcount > 0
    conn.close()
    return deletado
