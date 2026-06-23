# Nome: Isabela Almeida - Exercício 13

nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))
nota3 = float(input("Nota 3: "))
faltas = int(input("Números de falta: "))

media = (nota1 + nota2 + nota3) / 3
percentual_faltas = (faltas / 80) * 100

if percentual_faltas > 25:
    print("Reprovado por Falta")
elif media >= 7.0:
    print("Aprovado")
else:
    print("Reprovado por Média")