#Nome: Isabela Almeida - Exercício 10

estoque = {
    "Notebook": {"preco": 3500.00, "quantidade": 5},
    "Mouse": {"preco": 89.90, "quantidade": 20},
    "Teclado": {"preco": 129.00, "quantidade": 15}
}

total = 0

for produto, dados in estoque.items():
    total += dados["preco"] * dados["quantidade"]

print("Valor total do estoque: R$", total)