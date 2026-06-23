nota = float (input("Digite uma nota: "))


if nota >= 0 and nota <=4:
    print ("Reprovado")
elif nota <= 6:
    print("Recuperação!")
elif nota <= 9: 
    # f string: cheves paravariavel
    print("Aprovado!")
elif nota == 10:
    print("Aprovado com louvor, parabéns!")
else:
    print("Nota inválida")