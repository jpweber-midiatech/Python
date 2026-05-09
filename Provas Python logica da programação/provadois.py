from time import sleep

#CONDICIONAIS, VERIFICAÇÃO DE NUMEROS, POSITIVO/NEGATIVO
print('VAMOS VER SE O NÚMERO É POSITIVO OU NEGATIVO!')
sleep(1)
num = int(input('Digite um número: '))
sleep(1)
if num > 0:
    print(f'O número digitado foi {num} e o mesmo é POSITIVO')
elif num == 0:
    print(f'O número digitado é {num} (Zero)')
else:
    print(f'O número digitado foi {num} e o mesmo é NEGATIVO')
print('FIM!')