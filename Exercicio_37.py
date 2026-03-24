#Declaração de variaveis 
n: int = 0
a: int = 0
b: int = 0
c: int = 0
i: int = 0
#Inicio
n = int(input("Digite o numero inteiro: "))
a=0
b=1

for i in range(1,n+1,1):
    print(a)
    c= a+b
    a = b
    b = c
#Fim