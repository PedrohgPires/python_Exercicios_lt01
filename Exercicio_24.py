#Declaração de variaveis 
N1: int = 0
resultado: int = 0
#Inicio
N1 = int(input("Digite o valor inteiro:"))

if N1 %2 ==0 and N1 %3 ==0:
    print("Divisivel por 2 e por 3")
else:
     print("Não divisivel por 2 e por 3")
#Fim