#Declaração de variaveis 
N1: int = 0
N2: int = 0
resultado: int = 0
#Inicio
N1 = int(input("Digite o primeiro numero:"))
N2 = int(input("Digite o segundo numero:"))

if N1 > N2:
    resultado = N1-N2
    print(resultado)
else:
    resultado = N2-N1
    print(resultado)
#Fim