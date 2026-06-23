algoritmo "Radar de velocidade"
// Função :
// Autor :
// Data : 31/03/2026
// Seção de Declarações 
var

   Velocidade : real

inicio

      Escreval("Informe a velocidade : ")
      leia (Velocidade)
      se (Velocidade<=80) entao
         escreval ("Dentro do limite!")
      senao
       se (Velocidade >= 81) e (Velocidade <=100) entao
         escreval ("Multa leve!")
      senao
           se(Velocidade>100) entao
           escreval ("Multa Grave!")
          fimse
      fimse
fimse
fimalgoritmo

