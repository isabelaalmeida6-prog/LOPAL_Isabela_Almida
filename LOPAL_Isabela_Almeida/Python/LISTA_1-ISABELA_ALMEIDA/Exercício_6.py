# Nome: Isabela Almeida - Exercício 06

a = int(input("Escreva o valor de A: "))
b = int(input("Escreva o valor de B: "))

if b != 0:
    if a % b == 0:
        print(f"{a} é divisível por {b}")
    else:
        print(f"{a} não é divisível por {b}")