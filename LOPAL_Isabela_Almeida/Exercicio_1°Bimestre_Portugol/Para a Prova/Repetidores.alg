algoritmo "Repetido"
// Função :
// Autor :
// Data : 24/03/2026
// Seção de Declarações 
var

   //Variavelpara utilizar no PARA
   i: inteiro
   
   //Variavel para utilizar no ENQUANTO
   j: inteiro

   idade: inteiro
   acumula_idade: inteiro
inicio

      acumula_idade <- 0

      para i de 1 ate 3 faca
           escreval("Digite 10 idades e eu vou soma-lás: ")
           leia (idade)
           acumula_idade<- acumula_idade + idade
           escreval (i)
           
           
      fimpara

      escreval ("A soma das idades é igual a: " ,acumula_idade)
      
      enquanto j>=0 faca
        escreval ("Quer sair? (se sim digite um numero negativo")
               leia (j)
      fimenquanto
      
fimalgoritmo
