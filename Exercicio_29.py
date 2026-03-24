#Declaração de variaveis 
valor: float = 0
corrigido: float = 0
tipo: float = 0
#Inicio
tipo = float(input("Digite o tipo de investimento (1 = poupança e 2 = renda fixa):"))
valor = float(input("Digite o valor do investimento:"))

if tipo ==2:
    corrigido = valor+(valor*0.05)
    print("Valor corrigido:", corrigido)
elif tipo ==1:
    corrigido = valor+(valor*0.03)
    print("Valor corrigido:", corrigido)
else:
     print("Digite 1 ou 2 (1 = poupança e 2 = renda fixa)")
#Fim