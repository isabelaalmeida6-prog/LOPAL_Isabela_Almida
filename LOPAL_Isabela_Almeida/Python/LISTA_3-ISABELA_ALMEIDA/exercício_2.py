# Nome: Isabela Almeida - Exercício 02

NUM = []
def numero(vetor):
    for N in range (0,3):
        num = int(input("Digite um valor: "))
        vetor.append(num)
    return vetor

resultado = numero(NUM)


for i in range(len(resultado)):
    if resultado[i] % 2 == 0:
        print("Valor par: ", resultado[i])
    else: 
        print("Valor impar: ", resultado[i])