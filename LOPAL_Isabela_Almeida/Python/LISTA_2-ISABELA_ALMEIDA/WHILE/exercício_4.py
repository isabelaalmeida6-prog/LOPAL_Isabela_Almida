# Nome: Isabela Almeida - Exercício 04

par = 0
impar = 0

while True:
    num = int(input("Digite um número: "))
    
    if num > 1000:
        break
    
    if num >= 0:
        if num % 2 == 0:
            par += num
        else:
            impar += num

print(f"Soma dos números pares é: {par}")
print(f"Soma dos números impares é: {impar}")