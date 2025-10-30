""" 
Leia 2 valores inteiros e armazene-os nas variáveis A e B. 

Efetue a soma de A e B, atribuindo o seu resultado à variável X. 

Entrada: A entrada contém 2 valores inteiros informados pelo usuário. 

Saída: Imprima a mensagem "X = " (letra X maiúscula) 
seguido pelo valor da variável X e pelo final de linha.
 """

while True:
    a = input("Insira um número inteiro: ")
    b = input("Insira outro número inteiro: ")
    try:
        a = int(a)
        b = int(b)
        if a == int(a) and b == int(b):
            break
    except:
        print('ERRO, Insira um valor inteiro!')


x = a + b

print(f'X = {x}\n')
