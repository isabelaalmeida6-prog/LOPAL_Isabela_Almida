algoritmo "condicionais"

var
   numero: inteiro
   condicao: logico
inicio

      //Condicional SIMPLES (se, senao)
      escreval("Digite um valor: ")
      leia(numero)
      
      se (numero > 5) entao
         escreval("Valor é 6 ou mais")
      senao
           escreval("Valor é menor ou igual a 5")
      fimse
      
      //Condicional ENCADEADA (se, senao, se)
      se (numero > 2) e (numero < 4) entao
         escreval("o valor é o número 3")
      senao
           se (nao numero = 5) ou (numero > 100) entao
              escreval("O valor é igual a 5 ou maior que 100!")
           senao
                escreval("O valor não encaixa em nenhuma das opções acima!")
           fimse
      fimse
      
      


fimalgoritmo
