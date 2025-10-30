""" 
    Crie um programa que calcula a média escolar de um aluno. 

    Use as seguintes notas:

    Nota 1: 7.5
    Nota 2: 8.0
    Nota 3: 6.5 

    O programa deve calcular a média e exibir todas as notas e o resultado final, 
    arredondando para duas casas decimais.
"""

notas = [7.5, 8.0, 6.5]
soma = 0

for nota in notas:
    soma += nota

media = soma / len(notas)

for i in range(len(notas)):
    print(f"Nota {i + 1} = {notas[i]:.2f}")

print(f'Média = {media:.2f}')