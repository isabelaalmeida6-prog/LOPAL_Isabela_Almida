algoritmo "Loja online"
// Função :
// Autor :
// Data : 05/03/2026
// Seção de Declarações 
var
valor_produto_total : real
valor_frete : real
inicio
escreva ("Valor total dos produtos: ")
leia (valor_produto_total)
escreva ("Valor total do fret:")
leia (valor_frete)
se (valor_produto_total>=200)  entao
escreval ("Frete grátis!Total: R$", valor_produto_total, ".")
senao
escreval ("Total com frete: R$",valor_produto_total+valor_frete, ".")
fimse
// Seção de Comandos 
fimalgoritmo
