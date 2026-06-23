# Nome: Isabela Almeida - Exercício 16

idade = int(input("Informe sua idade: "))

if idade < 2:
    print("Bebê")
elif idade <= 12:
    print("Criança")
elif idade < 23:
    print("Adolecente")
elif idade < 70:
    print("Adulto")
else: 
    print("Idoso")