algoritmo "Operadro_relacional_OU_E"
// Função :
// Autor :
// Data : 10/03/2026
// Seção de Declarações 
var

   idade_voto:inteiro

inicio

   escreval ("Digite sua idade para validar seu voto (apenas numeros inteiros):")
   leia (idade_voto)
       se (idade_voto>=0) e (idade_voto < 16) entao
          escreval ("Você não vota ainda!")
       senao
            se (idade_voto=16) e (idade_voto <18) ou (idade_voto >=60)e (idade_voto<200) entao
               escreval ("Seu voto é Opcional!")
            senao
                 se (idade_voto>= 18) e (idade_voto<60) entao
                    escreval ("Voto obrigatório!")
                 senao
                      escreval ("Idade inexistente!")
                 fimse
            fimse
       fimse
fimalgoritmo
