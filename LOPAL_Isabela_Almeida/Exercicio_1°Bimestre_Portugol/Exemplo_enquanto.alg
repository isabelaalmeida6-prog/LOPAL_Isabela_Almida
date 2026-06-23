algoritmo "Exemplo_enquanto"
// Função :
// Autor :
// Data : 10/03/2026
// Seção de Declarações 
var

   idade:inteiro

inicio
// Seção de Comandos

   escreval ("Digite sua idade e eu direi sua faixa etária!")
   
   enquanto (idade >= 0) e (<= 200) faca
   
            escreval ("Digite sua idade:")
            leia (idade)
            
            se (idade >=0) e (idade<=12) entao
               escreval ("Você é uma criança!")
            senao
                 se (idade >12) e (idade<24) entao
                    escreval("Você é um adolecente!")
                 senao
                      se (idade> 24) e (idade<=59) entao
                         escreval ("Você é um adulto!")
                      senao
                           se  (idade>59) e (idade<200) entao
                               escreval ("Você é um idoso!")
                           senao
                                escreval ("Idade inexistente!")
                           fimse
                      fimse
                 fimse
            fimse
   fimenquanto
 
fimalgoritmo
