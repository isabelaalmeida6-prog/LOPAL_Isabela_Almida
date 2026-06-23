algoritmo "Exemplo_Para"
// Função :
// Autor :
// Data : 10/03/2026
// Seção de Declarações 
var
idade, contador : inteiro
inicio
// Seção de Comandos

   escreval ("Este programa valida sua idade sua opção de voto!")
   
   para contador de 1 ate 5 faca
   
   escreval ("Digite sua idade:")
   leia (idade)
   
   se (idade<16) entao
      escreval ("Você não pode votar")
   senao
    se (idade>=18) e (idade <60) entao
       escreval ("Voto obrigatório")
    senao
          escreval ("Voto opcional")
    fimse
   fimse
   fimpara
fimalgoritmo
