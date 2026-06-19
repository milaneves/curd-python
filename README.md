# 🗃️ CRUD de Produtos em Python

CRUD simples de produtos usando Python puro e SQLite. Sem dependências externas.

## 📁 Estrutura

```
crud_python/
├── main.py               # Ponto de entrada (menu interativo)
├── database/
│   └── db.py             # Conexão e criação do banco SQLite
├── models/
│   └── produto.py        # Funções CRUD (criar, listar, buscar, atualizar, deletar)
├── tests/
│   └── test_produto.py   # Testes unitários
└── data/                 # Criado automaticamente (arquivo .db)
```

## 🚀 Como usar

### Pré-requisitos
- Python 3.10+

### Executar o programa
```bash
python main.py
```

### Executar os testes
```bash
python -m pytest tests/ -v
# ou sem pytest:
python -m unittest discover tests
```

## ✅ Funcionalidades

| Operação   | Descrição                          |
|------------|------------------------------------|
| **Create** | Adiciona um novo produto           |
| **Read**   | Lista todos ou busca por ID        |
| **Update** | Atualiza nome, preço e quantidade  |
| **Delete** | Remove um produto pelo ID          |

## 🗄️ Banco de dados

O banco SQLite é criado automaticamente em `data/produtos.db` ao iniciar o programa.

**Schema da tabela `produtos`:**

```sql
CREATE TABLE produtos (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    nome       TEXT    NOT NULL,
    preco      REAL    NOT NULL,
    quantidade INTEGER NOT NULL DEFAULT 0
);
```
