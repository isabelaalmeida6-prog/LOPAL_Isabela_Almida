algoritmo "Pescaria"
// Função :
// Autor :
// Data : 05/03/2026
// Seção de Declarações 
var
peso_peixe : real
peso : real
quantia_peixe : inteiro
por_kilo : real
preco : real
inicio
escreva ("Informe o peso do seu peixe:")
leia (peso_peixe)
escreva ("Quantos peixes:")
leia (quantia_peixe)
por_kilo <-quantia_peixe*peso
preco <- 10* por_kilo

se (peso_peixe>50) entao
escreval ("excedeu o limite!",preco+4)

senao
escreva ("Peso está dentro do limite!",preco)
// Seção de Comandos
fimse
fimalgoritmo
