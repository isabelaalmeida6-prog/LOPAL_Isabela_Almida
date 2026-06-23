#Nome: Isabela Almeida - Exercício 13

turma = {
    "Ana": [8.0, 7.5, 9.0],
    "Bruno": [6.0, 5.5, 7.0],
    "Carla": [9.5, 8.0, 10.0]
}

for aluno, notas in turma.items():
    media = sum(notas) / 3
    print(f"{aluno}: média = {media:.2f}")