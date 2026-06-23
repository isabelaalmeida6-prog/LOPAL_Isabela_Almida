# Nome: Isabela Almeida - Exercício 05

def num_vetor(vetor):
    qnt_maior_30 = 0
    soma_maior_30 = 0

    print("\n Números digitados: ")
    for num in vetor:
        print(num)
        if num > 30:
            qnt_maior_30 += 1
            soma_maior_30 += num

    print("Quantidade de números maiores que 30: ", qnt_maior_30)
    print("Soma dos números maiores que 30: ", soma_maior_30)

vetor = []

for i in range(8):
    valor = int(input(f"Digite o {i+1}º número: "))
    vetor.append(valor) 

num_vetor(vetor)