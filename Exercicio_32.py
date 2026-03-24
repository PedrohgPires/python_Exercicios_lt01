#Declaração de variaveis 
n: int = 0
resultado: int = 0
#Inicio
n = int(input("Digite o numero inteiro:"))
resultado = 1
for i in range(1,n+1,1):
    resultado = resultado *i
print(resultado)
#Fim