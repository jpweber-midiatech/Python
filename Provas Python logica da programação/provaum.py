#Calculo de área

while True:
    medida = int(input('Digite sua Medida, sendo 1(cm) ou 2(M): '))
    if medida == 1:
        medida = 'cm'
        break
    elif medida == 2:
        medida = 'M'
        break
    else:
        print('Opção não é válida, tente novamente.')

base = float(input('Digite a medida da base do seu retângulo: '))
altura = float(input('Digite a medida da altura do seu retângulo: '))
area = base * altura 

print(f'Base: {base} {medida} X Altura: {altura} {medida} = Area: {area} {medida}')
print(f'Seu retângulo possui área de {area} {medida}²')
