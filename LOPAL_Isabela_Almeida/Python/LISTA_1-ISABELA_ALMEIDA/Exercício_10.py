# Nome: Isabela Almeida - Exercício 10

a = float(input("Digite o lado A: "))
b = float(input("Digite o lado B: "))
c = float(input("Digite o lado C: "))

if (a < b + c) and (b < a + c) and (c < a + b):
    print("Os valores formam um triângulo ", str="")
   
    if a == b == c:
        print("Equilátero (Lados iguais).")
    elif a == b or a == c or b == c:
        print("Isóseles (Apenas dois Lados iguais).")
    else:
        print("Escaleno (Lados diferentes).")
else:
    print("Os valores não  formam um triangulo")