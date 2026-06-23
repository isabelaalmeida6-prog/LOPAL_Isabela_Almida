#Nome: Isabela Almeida - Exercício 14

funcionarios = {}

while True:
    nome = input("Nome do funcionário: ")

    if nome.lower() == "sair":
        break

    salario = float(input("Salário: "))
    setor = input("Setor: ")

    funcionarios[nome] = {
        "salario": salario,
        "setor": setor
    }

print("\nFuncionários cadastrados:")

for nome, dados in funcionarios.items():
    print(f"Nome: {nome}")
    print(f"Setor: {dados['setor']}")
    print(f"Salário: R$ {dados['salario']:.2f}")
    print("-" * 20)

maior_salario = max(funcionarios, key=lambda x: funcionarios[x]["salario"])

print("Funcionário com maior salário:", maior_salario)