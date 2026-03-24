#Declaração de variaveis 
i: int = 0
resultado: float = 0
denominador: int =0
#Inicio
denominador = 1
resultado = 1
print("1 / 1")
for i in range(2,51,1):
    denominador = denominador+2
    resultado = resultado+(i/denominador)
    print(i,"/",denominador)
print(resultado)

#Fim