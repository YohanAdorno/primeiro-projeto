aparelho = input("Qual aparelho vamos medir?")
potencia = float(input("Qual sua potência em Watts?"))
consumo = float(input("Qual uso díario ligado?"))
valor_kwh = float(input("Qual valor atual do kWh na sua região?:"))

kwh = (potencia*consumo*30)/1000
valor_consumo = kwh*valor_kwh

print(f" Seu aparelho: {aparelho}")
input("Pressione 'Enter' para continuar...")
print(f"{aparelho} gasta atualmente {kwh}kWh por mês e você gasta aproximadamente R${valor_consumo:.2f} pelo consumo desse aparelho")
input("Pressione 'Enter' para fechar o programa.")