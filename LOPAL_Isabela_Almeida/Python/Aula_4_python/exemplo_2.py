def gerar_tabuada(num):
    for i in range(1, 11):
        resultado = num * i
        print(f"{num} x {i} = {resultado}")

numero = int(input("Digite um número para ver a tabuada: "))
gerar_tabuada(numero)