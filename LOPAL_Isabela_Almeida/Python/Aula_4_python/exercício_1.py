print("Este programa calculara o volume do cilindro!")

altura_cilindro = float(input("Digite o valor da altura do cilindro: "))
raio_cilindro = float(input("Digite o valor do raio: "))

import math

def volume_cilindro(altura_cilindro, raio_cilindro):
    volume = math.pi * raio_cilindro**2 * altura_cilindro
    return

resposta = volume_cilindro(altura_cilindro, raio_cilindro)

print(resposta)

print(f"Valor só com duas casas decimais, ${resposta:.2f}")