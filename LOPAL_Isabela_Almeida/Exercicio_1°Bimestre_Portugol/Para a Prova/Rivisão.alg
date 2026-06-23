algoritmo "dados_basicos_variaveis"
// Função :
// Autor :
// Data : 24/03/2026
// Seção de Declarações 
var

   idade: inteiro
   salario: real
   nome: caracter
   confirmacao:logico
   ano_nascimento:inteiro
   aumento_salario: real
    cordialidade: caracter
   // valida verdadeiro ou falso
inicio

      escreval ("Digite sua idade : ")
      leia(idade)

      escreval ("Didite seu salário: ")
      leia (salario)
      
      ano_nascimento <- 2026 - idade
      
      escreval ("O ano do seu nascimento é: ", ano_nascimento)
      
      aumento_salario <- (salario * 0.1) + salario
      escreval ("O aumento do seu salário resultou nesse novo valor: ", aumento_salario)
      
      escreval ("Digite seu nome: ", nome)
      leia(nome)
      cordialidade <- "Sr(a) " + nome
      escreval ("Bem vindo:  ", cordialidade)
fimalgoritmo
