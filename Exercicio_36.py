#Declaração de variaveis 
n1: int = 0
fatorial: int = 0
somatoria: float = 0
i: int = 0
#Inicio
n1 = int(input("Digite o valor de N: "))
somatoria = 1
fatorial = 1

print("1")
for i in range(1,n1+1,1):
    fatorial = fatorial*i
    somatoria = somatoria + (1/fatorial)
    print("1 / ",i,"!")
print(somatoria)
#Fim