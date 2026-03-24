#Declaração de variaveis 
n1: int = 0
n2: int = 0
somatoria: int = 0
maior: int = 0
menor: int = 0
i: int = 0
#Inicio
n1 = int(input("Digite o primeiro numero: "))
n2 = int(input("Digite o segundo numero: "))
if n1> n2:
    print(n1,"É maior")
    maior = n1
    menor = n2
else:
     print(n2,"É maior")
     maior = n2
     menor = n1
somatoria = 0
for i in range(menor,maior+1,1):
     if i%2 !=0:
          somatoria = somatoria+i
print(somatoria)

#Fim