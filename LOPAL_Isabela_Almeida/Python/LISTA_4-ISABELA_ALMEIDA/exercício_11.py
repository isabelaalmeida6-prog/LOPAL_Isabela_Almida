#Nome: Isabela Almeida - Exercício 11

def maior_nota(notas):
    return max(notas, key=notas.get)

notas = {
    "Ana": 8.5,
    "Bruno": 7.0,
    "Carla": 9.2,
    "Diego": 6.8
}

aluno = maior_nota(notas)

print("Maior nota:", aluno)