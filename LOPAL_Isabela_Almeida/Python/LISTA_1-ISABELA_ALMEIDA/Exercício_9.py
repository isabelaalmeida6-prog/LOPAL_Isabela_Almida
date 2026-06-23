# Nome: Isabela Almeida - Exercício 09

peso_kg = float(input("Digite o se peso(Kg):"))
altura = float(input("Digite a altura(metros):"))
imc = peso_kg / (altura ** 2)

print (f"Seu IMC é: {imc} ")
       
if imc < 20:
    print("Abaixo do peso!")
elif 20 <= imc < 25:
    print("Peso normal parabéns!")
elif 25 <= imc < 30:
    print("Sobre peso")
elif 30 <= imc < 40:
    print("Obeso!")
else:
    print("Obeso Grave!")