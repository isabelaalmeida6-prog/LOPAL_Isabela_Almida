valor = 1
soma = 0
quantidade = 0

while valor >= 0:
    valor = int(input("Didite um número e digite um número negativo para sair: "))
    if valor >= 0:
        soma += valor
        quantidade += 1

print("Soma total: ", soma)

if quantidade > 0:
    média = soma/quantidade
print("Média dos números: ", média)