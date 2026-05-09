def maior_numero(x, y, z):
    maior = x
    if y > x and z:
        maior = y
    elif z > y and x:
        maior = z
    return maior

print(f'O maior numero é {maior_numero(5, 10, 2)}')