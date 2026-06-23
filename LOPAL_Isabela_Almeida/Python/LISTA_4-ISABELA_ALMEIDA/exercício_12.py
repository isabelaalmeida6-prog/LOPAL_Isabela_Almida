#Nome: Isabela Almeida - Exercício 12

precos = {
    "Arroz": 6.50,
    "Feijão": 8.20,
    "Óleo": 9.90,
    "Macarrão": 4.30
}

print("Antes:")
print(precos)

for produto in precos:
    precos[produto] *= 1.10

print("\nDepois:")
print(precos)