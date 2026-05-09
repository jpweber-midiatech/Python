from random import randint

def lancar_dados():
    x = randint(1, 7)
    y = randint(1, 7)
    print(f'Numeros sorteados foram {x} e {y}')
    soma = x + y
    return soma

print(lancar_dados())
