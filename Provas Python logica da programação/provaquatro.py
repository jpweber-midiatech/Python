# PROGRAMA PARA SOMA DE NUMEROS PARES

inicio = int(input('Digite um número de início para o seu intervalo: '))
fim = int(input('Digite um número de fim: '))
soma = 0

for c in range(inicio, fim + 1):
    if c % 2 == 0:
        print(f'{c} é par, somando ...')
        soma += c
    elif c % 2 != 0:
        print(f'{c} não é par, descartando ...')
if soma > 0:
    print(f'Dos números do intervalo, a soma dos pares é {soma}.')
else:
    print(f'não há numeros pares no intervalo.')