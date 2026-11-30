lista = ["Python", "Excel", "API"]

try:
    indice = int(input('Digite um índice para acessar um valor: '))
    print(lista)

except ValueError as erro:
    print('Valor inválido')

except IndexError as erro:
    print('Índice inválido !')
    