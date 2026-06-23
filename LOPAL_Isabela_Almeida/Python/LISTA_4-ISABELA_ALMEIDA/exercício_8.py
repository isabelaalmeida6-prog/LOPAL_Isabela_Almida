#Nome: Isabela Almeida - Exercício 08

notas = {
    "Ana": 8.5,
    "Bruno": 7.0,
    "Carla": 9.2,
    "Diego": 6.8
}

for aluno, nota in notas.items():
    if nota >= 7.0:
        situacao = "Aprovado"
    else:
        situacao = "Recuperação"

    print(f"{aluno}: {nota} - {situacao}")