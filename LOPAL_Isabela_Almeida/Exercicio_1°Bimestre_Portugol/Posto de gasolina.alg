algoritmo "Posto de gasolina"
// Função :
// Autor :
// Data : 05/03/2026
// Seção de Declarações 
var
litros : real
preco_litro : real
desconto : real
inicio
preco_litro <- 5
escreva ("informe a quantidade da gasolina:")
leia (litros)
se (litros> 40) entao
desconto <- litros * 0.05
escreval  ("Total com desconto: R$",litros-desconto, "." )
senao
escreval ("Total a pagar:", preco_litro*litros, "." )
// Seção de Comandos
fimse
fimalgoritmo
