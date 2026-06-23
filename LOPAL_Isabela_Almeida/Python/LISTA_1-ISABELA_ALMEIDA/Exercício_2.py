# Nome: Isabela Almeida - Exercício 02

import math

numero = float(input('Informe um número para a realização da raiz quadrada: '))

if numero < 0:
    print("Não é possivel calcular raiz de número negativo")
else:
    resultado = math.sqrt(numero)
    print(int(resultado))