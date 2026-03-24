#Declaração de variaveis 
n: int = 0
i: int = 0
resultado: float = 0
#Inicio
n = int(input("Digite o valor de N: "))
for i in range(1,n+1,1):
    resultado = resultado + (1/i)
    print("1 / ",i)
print("Resultado: ",resultado)
#Fim