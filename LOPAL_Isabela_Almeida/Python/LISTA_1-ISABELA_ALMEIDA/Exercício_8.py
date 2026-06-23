# Nome: Isabela Almeida - Exercício 08

salario = float(input("Salário bruto: "))
prestacao = float(input("valor da prestação: "))

limite = salario * 0.3

if prestacao <= limite:
    print("Empréstimo concedido")
else: 
    print("Empréstimo não pode ser concedido.")