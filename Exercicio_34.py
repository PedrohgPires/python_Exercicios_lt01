#Declaração de variaveis 
n: int = 0
i: int = 0
resultado: int = 0
#Inicio
n = int(input("Digite o valor de N: "))
for i in range(1,11,1):
    resultado = n*i
    print(n," x ",i," = ",resultado)

#Fim