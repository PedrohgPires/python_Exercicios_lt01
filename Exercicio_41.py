#Declaração de variaveis 
i: int = 0
j: int = 0
#Inicio
for i in range(1,7,1):
        for j in range(1,7,1):
            if(i+j == 7):
                print(i,"+",j,"= 7")
#Fim