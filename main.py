from database.db import iniciar_banco
from models.produto import (
    criar_produto,
    listar_produtos,
    buscar_produto,
    atualizar_produto,
    deletar_produto,
)


def menu():
    print("\n====== CRUD de Produtos ======")
    print("1 - Adicionar produto")
    print("2 - Listar produtos")
    print("3 - Buscar produto por ID")
    print("4 - Atualizar produto")
    print("5 - Deletar produto")
    print("0 - Sair")
    return input("\nEscolha uma opção: ").strip()


def main():
    iniciar_banco()

    while True:
        opcao = menu()

        if opcao == "1":
            nome = input("Nome do produto: ").strip()
            preco = input("Preço: ").strip()
            quantidade = input("Quantidade em estoque: ").strip()
            try:
                criar_produto(nome, float(preco), int(quantidade))
                print("✅ Produto adicionado com sucesso!")
            except ValueError:
                print("❌ Preço ou quantidade inválidos.")

        elif opcao == "2":
            produtos = listar_produtos()
            if not produtos:
                print("Nenhum produto cadastrado.")
            else:
                print(f"\n{'ID':<5} {'Nome':<20} {'Preço':>10} {'Qtd':>8}")
                print("-" * 46)
                for p in produtos:
                    print(f"{p['id']:<5} {p['nome']:<20} R$ {p['preco']:>8.2f} {p['quantidade']:>8}")

        elif opcao == "3":
            id_ = input("ID do produto: ").strip()
            produto = buscar_produto(int(id_))
            if produto:
                print(f"\nID: {produto['id']}")
                print(f"Nome: {produto['nome']}")
                print(f"Preço: R$ {produto['preco']:.2f}")
                print(f"Quantidade: {produto['quantidade']}")
            else:
                print("❌ Produto não encontrado.")

        elif opcao == "4":
            id_ = input("ID do produto a atualizar: ").strip()
            produto = buscar_produto(int(id_))
            if not produto:
                print("❌ Produto não encontrado.")
                continue
            print(f"Deixe em branco para manter o valor atual.")
            nome = input(f"Nome [{produto['nome']}]: ").strip() or produto["nome"]
            preco_input = input(f"Preço [{produto['preco']}]: ").strip()
            qtd_input = input(f"Quantidade [{produto['quantidade']}]: ").strip()
            try:
                preco = float(preco_input) if preco_input else produto["preco"]
                quantidade = int(qtd_input) if qtd_input else produto["quantidade"]
                atualizar_produto(int(id_), nome, preco, quantidade)
                print("✅ Produto atualizado com sucesso!")
            except ValueError:
                print("❌ Valor inválido.")

        elif opcao == "5":
            id_ = input("ID do produto a deletar: ").strip()
            confirmacao = input(f"Confirmar exclusão do produto {id_}? (s/N): ").strip().lower()
            if confirmacao == "s":
                deletar_produto(int(id_))
                print("✅ Produto deletado.")
            else:
                print("Operação cancelada.")

        elif opcao == "0":
            print("Até logo!")
            break

        else:
            print("❌ Opção inválida.")


if __name__ == "__main__":
    main()
