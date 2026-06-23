algoritmo "Operadro_relacional_exemplo"
// Função :
// Autor :
// Data : 10/03/2026
// Seção de Declarações 
var

   Usuario, senha:caracter
   cookies:logico

inicio

      escreval ("Aceita os cookies?")
      leia (cookies)
      
      escreval ("Por favor digite usuario:")
      leia (usuario)
      
      escreval ("Por favor digite sua senha")
      leia (senha)
      
      se (cookies = verdadeiro) entao
         escreval("Obrigado por aceitar os cookies!")
      fimse
      
      se (usuario = "Celso_legal_1234") e (senha = "1234") entao
         escreval ("Bem vindo ao sistema!")
      senao
           escreval("Usuario ou senha invalidos")
// Seção de Comandos 
fimse
fimalgoritmo
