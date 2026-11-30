try:
    int('oi')

except ValueError as erro:
    print(erro)

except ZeroDivisionError as erro:
    print(erro)

print('Código rodando normalmente')