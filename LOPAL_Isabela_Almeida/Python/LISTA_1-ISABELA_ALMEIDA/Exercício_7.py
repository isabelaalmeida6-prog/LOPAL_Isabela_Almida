# Nome: Isabela Almeida - Exercício 07

horas = float(input("Horas trabalhadas: "))
salario_bruto = horas * 19.50

if salario_bruto > 1500:
    imposto = salario_bruto * 0,10
else:
    imposto = 0
    salario_liquido = salario_bruto - imposto
    print(f"Salário Líquido: R$ {salario_liquido}")


print(f"Salário Bruto: R$ {salario_bruto}")
print(f"Imposto: R$ {imposto}")