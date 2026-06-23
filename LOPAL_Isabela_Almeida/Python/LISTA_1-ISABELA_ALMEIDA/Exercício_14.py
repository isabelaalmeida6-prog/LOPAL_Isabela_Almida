# Nome: Isabela Almeida - Exercício 14

valor_compra = float(input("Valor da compra: "))

if valor_compra < 20.00:
    valor_venda = valor_compra * 1.45
else:
    valor_venda = valor_compra * 1.30

print(f"Valor de venda: R$ {valor_venda}")