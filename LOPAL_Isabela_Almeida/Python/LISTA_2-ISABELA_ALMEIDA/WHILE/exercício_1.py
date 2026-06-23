# Nome: Isabela Almeida - Exercício 01 

soma = 0
contador = 0
num = 0

while num >=0:
    num = float(input("Número: "))
    if num >= 0:
        soma = soma + num
        contador += 1

if contador > 0:
    print(f"Soma: {soma} e a Média: {soma / contador}")