#Nome: Isabela Almeida - Exercício 05

estoque = {"Mouse": 89.90, "Teclado":129.00, "Monitor": 899.00}

confere_produto = input("Digite o nome do produto: ")

if confere_produto in estoque:
    print("Preço:", estoque[confere_produto])
else:
    print("Produto não encontrado.")