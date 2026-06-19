import os
import sys
import unittest

# Garante que o diretório raiz do projeto está no path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# Usa um banco de dados temporário para testes
os.environ["TESTING"] = "1"
import database.db as db_module
db_module.DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "test_produtos.db")

from database.db import iniciar_banco
from models.produto import (
    criar_produto,
    listar_produtos,
    buscar_produto,
    atualizar_produto,
    deletar_produto,
)


class TestCRUDProdutos(unittest.TestCase):

    def setUp(self):
        """Reinicia o banco antes de cada teste."""
        db_path = db_module.DB_PATH
        if os.path.exists(db_path):
            os.remove(db_path)
        iniciar_banco()

    def test_criar_produto(self):
        id_ = criar_produto("Caneta", 2.50, 100)
        self.assertIsNotNone(id_)
        self.assertGreater(id_, 0)

    def test_listar_produtos(self):
        criar_produto("Caneta", 2.50, 100)
        criar_produto("Caderno", 15.00, 50)
        produtos = listar_produtos()
        self.assertEqual(len(produtos), 2)

    def test_buscar_produto(self):
        id_ = criar_produto("Borracha", 1.00, 200)
        produto = buscar_produto(id_)
        self.assertIsNotNone(produto)
        self.assertEqual(produto["nome"], "Borracha")

    def test_buscar_produto_inexistente(self):
        produto = buscar_produto(9999)
        self.assertIsNone(produto)

    def test_atualizar_produto(self):
        id_ = criar_produto("Lápis", 0.75, 300)
        atualizar_produto(id_, "Lápis HB", 1.50, 250)
        produto = buscar_produto(id_)
        self.assertEqual(produto["nome"], "Lápis HB")
        self.assertEqual(produto["preco"], 1.50)

    def test_deletar_produto(self):
        id_ = criar_produto("Régua", 3.00, 80)
        deletado = deletar_produto(id_)
        self.assertTrue(deletado)
        self.assertIsNone(buscar_produto(id_))

    def tearDown(self):
        db_path = db_module.DB_PATH
        if os.path.exists(db_path):
            os.remove(db_path)


if __name__ == "__main__":
    unittest.main()
