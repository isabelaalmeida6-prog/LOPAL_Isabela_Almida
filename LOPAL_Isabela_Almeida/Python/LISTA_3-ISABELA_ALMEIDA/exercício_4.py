# Nome: Isabela Almeida - Exercício 04

def Pesquisa(vetor, numero):
    encontrado = False

    for i in range(len(vetor)):
        if vetor[i] == numero:
            print(f"O número {numero} existe na posição {i}.")
            encontrado = True

    if not encontrado:
        print("O número não existe no vetor.")

vetor = []

for i in range(8):
    valor = int(input(f"Digite o {i+1}º número: ")) 
    vetor.append(valor)

num = int(input("Digite um número para pesquisar: "))

Pesquisa(vetor, num)
