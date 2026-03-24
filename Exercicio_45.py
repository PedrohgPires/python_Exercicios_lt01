#Declaração de variaveis 
i: int = 0
resultado: float = 0
denominador: int =0
#Inicio
resultado = 1
print("1 / 1")
for i in range(2,16,1):
    denominador = i*i
    if(i % 2 ==0):
        resultado = resultado-(i/denominador)
        print("-",i,"/",denominador)
    else:
        resultado = resultado+(i/denominador)
        print("+",i,"/",denominador)
print("Resultado: ",resultado)

#Fim