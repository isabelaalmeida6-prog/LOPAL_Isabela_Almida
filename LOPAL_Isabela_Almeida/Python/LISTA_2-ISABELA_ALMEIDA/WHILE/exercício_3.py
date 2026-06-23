# Nome: Isabela Almeida - Exercício 03

menor_21 = 0
maior_50 = 0

while True:
    idade = int(input("Digite sua idade: "))
    
    if idade == -99:
        break
    
        if idade <= 21:
            menor_21 += 1
        elif idade >= 50:
            maior_50 += 1
print(f"Total de pessoas com menos de 21 anos é: {menor_21}")
print(f"Total de pessoas com mais de 50 anos é de: {maior_50}")