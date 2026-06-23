quantidade = int(input("Quantos números você deseja inserir? "))
numeros = []

for i in range(quantidade):
    num = float(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

media = sum(numeros) / len(numeros)
print(f"A média dos {quantidade} números é: {media}")