#Nome: Isabela Almeida - Exercício 14

catalogo = {
    "Notebook": 3500.00,
    "Mouse": 89.90,
    "Teclado": 129.00
}

while True:
    print("\n1 - Consultar produto")
    print("2 - Adicionar produto")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        produto = input("Produto: ")

        if produto in catalogo:
            print("Preço: R$", catalogo[produto])
        else:
            print("Produto não encontrado.")

    elif opcao == "2":
        produto = input("Nome do produto: ")
        preco = float(input("Preço: "))
        catalogo[produto] = preco

    elif opcao == "0":
        break

    else:
        print("Opção inválida.")