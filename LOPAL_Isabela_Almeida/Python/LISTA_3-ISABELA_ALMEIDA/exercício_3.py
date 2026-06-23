# Nome: Isabela Almeida - Exercício 03

def reajustar_salario(salarios):
    salario_novo = []

    for salario in salarios:
        novo = salario + (salario * 0.08)
        salario_novo.append(novo)

    return salario_novo


nomes = []
salarios = []

for i in range(0, 20):
    nome = input("Digite o nome: ")
    salario = float(input("Digite o salário: "))

    nomes.append(nome)
    salarios.append(salario)


salario_novo = reajustar_salario(salarios)

for i in range(0, 20):
    print(i + 1, "-", nomes[i], "- Novo salário: R$", salario_novo[i])