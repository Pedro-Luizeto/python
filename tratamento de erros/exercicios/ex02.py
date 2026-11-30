
try:
    with open('relatorios2026.txt') as arquivo:
        print(arquivo.read())
except FileNotFoundError as erro:
    print('o arquivo não existe.')


