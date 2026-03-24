#Declaração de variaveis 
n: int = 0
maior: int = 0
menor: int = -1
i: int = 0

#Inicio
for i in range(1,101,1):
    n = int(input("Digite o numero inteiro: "))
    
    while n <0: 
        n = int(input("Digite um numero POSITIVO: "))
    if (menor == -1):
        menor = n

    if (n >= maior):
        maior = n

    if (n <= menor):
        menor = n
print("O maior numero é: ",maior,"e o menor numero é: ",menor)
#Fim