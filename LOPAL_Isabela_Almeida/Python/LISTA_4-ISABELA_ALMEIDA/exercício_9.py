#Nome: Isabela Almeida - Exercício 09

agenda = {}

while True:
    nome = input("Nome: ")

    if nome.lower() == "sair":
        break

    telefone = input("Telefone: ")
    agenda[nome] = telefone

print("\nAgenda Completa:")
print(agenda)