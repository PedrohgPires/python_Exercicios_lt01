#Declaração de variaveis 
N1: float = 0
N2: float = 0
resultado: int = 0
#Inicio
N1 = float(input("Digite o primeiro numero:"))
N2 = float(input("Digite o segundo numero:"))

if N1 > N2:
    print(N1,"É maior que",N2)
elif N1 == N2:
     print("São numeros iguais",N2)
else:
    print(N2,"É maior que",N1)
#Fim