#Declaração de variaveis 
base: int = 0
expoente: int = 0
resposta: int = 0
#Inicio
base= int(input("Digite o numero inteiro: "))
expoente = int(input("Digite o numero inteiro: "))
resposta = 1

if(expoente == 0):
    print("1")

else: 
    for i in range(1,expoente+1,1):
        resposta = resposta*base
    print(resposta)

#Fim