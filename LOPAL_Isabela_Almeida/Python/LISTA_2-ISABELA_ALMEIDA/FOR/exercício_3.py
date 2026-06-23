# Nome: Isabela Almeida - Exercício 03

num = int(input("Coloque um numero para fatorar: "))
fatoracao = 1

for n in range (num, 0,-1):
    fatoracao = fatoracao * n

print(fatoracao)