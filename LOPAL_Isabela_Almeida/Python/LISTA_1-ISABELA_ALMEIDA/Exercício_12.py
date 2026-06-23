# Nome: Isabela Almeida - Exercício 12

a = int(input("Digite A: "))
b = int(input("Digite B: "))

if a > b:
    a, b = b, a 

print(f"Valores ordenados: A={a}, B={b}")