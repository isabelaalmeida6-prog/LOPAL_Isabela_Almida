algoritmo "Exemplo_enquanto2"
// Função :
// Autor :
// Data : 10/03/2026
// Seção de Declarações 
var

   saida, hora : inteiro

inicio
// Seção de Comandos

   escreval ("Usuário, para encerrar a repetição . Digite : 1 ")
   
   enquanto saida <> 1 faca
            escreval ("Que horas são?")
            leia (hora)
            
            
            se (Hora>=6) e (hora<12) entao
               escreval ("BOM DIA!")
            senao
                 se (hora >=12) e (hora<18) entao
                    escreval ("BOA TARDE!")
                 senao
                      se (hora>=18) e (hora <=24) entao
                         escreval ("BOA NOITE!")
                      senao
                            escreval ("HORA INEXISTENTE!")
                      fimse
                 fimse
            fimse
   escreval ("Desseja sair? Digite o número 1")
   leia (saida)
fimenquanto
fimalgoritmo
