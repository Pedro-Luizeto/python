#Peça ao usuário que informe um número. Converta para inteiro usando try-except e exiba o número convertido ou uma mensagem de erro se a conversão falhar.

try:
    numero = int(input('Digite um número: '))

except Exception as erro:
    print(f'valor inválido {erro}')


