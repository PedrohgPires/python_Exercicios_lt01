#Declaração de variaveis 
n: int = 0
n2: int = 0
maior: int = 0
menor: int = 0
i: int = 0
j: int = 0
resposta: int = 0

#Inicio
n = int(input("Digite o primeiro numero: "))
n2 = int(input("Digite o segundo numero: "))

if(n>n2):
    maior = n
    menor = n2
else:
    maior = n2
    menor = n


for i in range(menor,maior+1,1):
        resposta = 0
        for j in range(1,i,1):
            if(i % j == 0 and j !=1 and j!=i):
                resposta = 1
            
        if(resposta == 0):
             print("Numero primo",i)
            




#Fim