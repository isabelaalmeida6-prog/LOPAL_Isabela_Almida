algoritmo "Repetidores revisão"
// Função :
// Autor :
// Data : 17/03/2026
// Seção de Declarações 
var

   nota : real
   contador : inteiro
   saida : caracter

inicio
// Seção de Comandos 
   //Usi do repetidor PARA
   //para contador de 1 ate 5 faca
      // escreval ("Digite sua nota: ")
        // leia(nota)
   //se (nota >= 7) entao
     // escreval ("Você foi aprovado. Parabéns!")
   //senao
     //   escreval ("Você no foi aprovado. Que pena :( ")
   //fimse
//fimpara

       enquanto saida <> "s" faca
                escreval ("Digite sua nota: ")
                leia (nota)
                
                se  (nota>= 7) entao
                    escreval("Você foi aprovado. Parabéns!")
                senao
                     escreval ("Você foi reprovado. Estude mais >:( ")
                fimse
                
                escreval ("Deseja sair? S/N ")
                leia (saida)
       fimenquanto

fimalgoritmo
