""" 
    Desenvolva um programa que calcula o desconto em uma loja. 

    Use as seguintes informações:

    Nome do produto: "Camiseta"
    Preço original: R$ 50.00
    Porcentagem de desconto: 20% 

    O programa deve calcular o valor do desconto e o preço final, 
    exibindo todos os detalhes.
 """

nome_produto = "camiseta"
preco_original = 50.00
porcentagem_desconto = 20

valor_desconto = preco_original * (porcentagem_desconto/100)

preco_final = preco_original - valor_desconto

print(f"""  
Nome do produto = {nome_produto}
Preço original = R$ {preco_original:.2f}
Porcentagem do desconto = {porcentagem_desconto}%
Valor do desconto = R$ {valor_desconto:.2f}
Preço final = R$ {preco_final:.2f}
""")