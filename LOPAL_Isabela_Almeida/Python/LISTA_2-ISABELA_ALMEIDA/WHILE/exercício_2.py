# Nome: Isabela Almeida - Exercício 02

num1 = 0
num2 = 0
numero = True

while True:
    num = float(input("Digite um número: "))
    
    if num <0:
        break
    
    if numero:
        num1 = num
        num2 = num
        numero = False
    
    else:
        if num > num1:
            num1 = num
        if num < num2:
            num2 = num

print(f"Maior: {num1}")
print(f"Menor: {num2}")
