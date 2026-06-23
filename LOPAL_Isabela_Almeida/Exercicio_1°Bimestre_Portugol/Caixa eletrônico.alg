algoritmo "scaixa eletrônico"
// Função :
// Autor :
// Data : 05/03/2026
// Seção de Declarações 
var
saldo_atual : real
valor_saque : real

inicio
escreva ("Informe o saldo atual: ")
leia (saldo_atual)
escreva ("Valor que deseja sacar: ")
leia (valor_saque)
se(valor_saque>saldo_atual) entao
escreval ("Saque negado: Saldo insuficiente")
senao
escreval (saldo_atual-valor_saque)
escreval ("Saque realizado. Saldo restante: R$ ", saldo_atual-valor_saque, ".")
fimse
// Seção de Comandos 
fimalgoritmo
