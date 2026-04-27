nome = "Endrick"
idade = 17
nota_prova = 2.9
carros = ["Impala", "Monte Carlo", "Astra"]

if (nota_prova >= 1.8):
    print ("A nota do Endrick foi acima da média")
else:
    print ("A nota do Endrick foi abaixa da média")

def mostrar_carros():
    print ("Carros preferidos:")
    for carro in carros:
        print(carro)

mostrar_carros()

contador = 1
while(contador <= 20):
    print(contador)
    contador = contador * 2