from random import randint
from time import sleep

#JOGO DE ADIVINHAÇÃO !!

print('SEJA BEM VINDO AO JOGO DE ADIVINHAÇÃO!!')
sleep(0.5)
print('NOSSO COMPUTADOR VAI ESCOLHER UM NÚMERO DE 1 A 10, TENTE ADIVIHAR!')

pc = randint(1,10)
#print(pc)

cont = 1

while True:
    jogador = int(input('Digite um número de 1 a 10: '))
    if jogador == pc:
        print(f'PARABÉNS !!! VOCÊ ACERTOU !!! O NÚMERO QUE VOCÊ ESCOLHER É {jogador} e nosso PC escolheu {pc}.')
        break
    elif jogador != pc and cont < 3:
        print(f'Puxa, ainda não foi dessa vez, você ainda tem {3 - cont} tentativas.')
        cont += 1
    else:
        print('Puxa, infelizmente esta foi sua Ultima Chance. Desejamos mais sorte na próxima vez.')
        print(f'Nosso computador tinha escolhido {pc}')
        break

print('FIM')
