# Nome: Isabela Almeida - Exercício 01 

vetor_pares = []
def par_impar(vetor):
    
    for num in range (2,21,2):
        vetor.append(num)
    return vetor

resultado = par_impar(vetor_pares)
print(resultado)