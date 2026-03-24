#Declaração de variaveis 
preco: int = 0
vendas: int = 0
#Inicio
preco = int(input("Digite o preço do produto:"))
vendas= int(input("Digite a media mensal de vendas desse produto:"))

if vendas<500 and preco<30:
    preco = (preco*0.1)+preco 
    print("Novo preço é: ",preco)
elif vendas >= 500 and vendas < 1000 and preco >= 30 and preco < 80:
    preco = (preco*0.15)+preco
    print("Novo preço é: ",preco)
elif vendas>=1000 and preco>=80:
    preco = preco-(preco*0.05)
    print("Novo preço é: ",preco)
else:
    print("Preço igual: ",preco)

#Fim