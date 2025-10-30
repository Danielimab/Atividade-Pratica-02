""" 
    Crie um programa que converte um valor em reais para dólares e euros. 

    Use os seguintes dados:
    Valor em reais: R$ 100.00
    Taxa do dólar: R$ 5.60
    Taxa do euro: R$ 6.60 

    O programa deve calcular e exibir os valores convertidos, 
    arredondando para duas casas decimais.
 """

reais = 100.00
taxa_dolar = 5.60
taxa_euro = 6.60

dolar = reais * taxa_dolar
euro = reais * taxa_euro

print(f""" 
O valor em dolar é R$ {dolar:.2f}
O valor em euro é R$ {euro:.2f}
 """)