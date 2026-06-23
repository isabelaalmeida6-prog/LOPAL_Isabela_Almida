algoritmo "condicionais"
// Função :
// Autor :
// Data : 24/03/2026
// Seção de Declarações 
var
   idade: inteiro
inicio

      escreval ("Digite sua idade: ")
      leia (idade)

      // Esc=trutura de condição (condicional) SIMPLES
      se (idade >=18) entao
         escreval ("Você é maior de idade!")
      senao
           escreval("Você é menor de idade!")
      fimse
      
      

      // Estrutura de condição (condicional) ENCADEADA
      se (idade < 16) entao
        escreval ("Você não vota!")
      senao
           se (idade >= 16) e (idade< 18) ou (idade >=60) entao
           escreval ("Voto Opicional!")
      fimse
fimse
fimalgoritmo
