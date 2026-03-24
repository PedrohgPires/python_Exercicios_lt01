#Declaração de variaveis 
voltas: float = 0
extensao: float = 0
tempo: float = 0
velocidade: float=0
distancia: float=0
#Inicio
voltas = float(input("Digite quantas voltas:"))
extensao= float(input("Digite a extensão do circuito (em metros):"))
tempo = float(input("Digite o tempo ( em minutos)"))

distancia = (voltas*extensao)/1000
tempo = tempo/60
velocidade = distancia/tempo

print(velocidade)
#Fim