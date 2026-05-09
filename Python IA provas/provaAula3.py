#Compras com dicionários e cálculo de total

produto = ''
valor_produto = 0
lista_de_compras = dict()
sair = 'sim'

while True:
    produto = str(input('Digite o nome do produto: '))
    valor_produto = float(input('Digite o valor deste produto: '))
    lista_de_compras[produto] = valor_produto
    sair = str(input('Deseja sair [S/N]: '))
    if sair.upper() == 'S':
        break

soma = 0
for c, v in lista_de_compras.items():
    print(f'O ítem {c} custou R${v}')
    soma += v
print(f'O valor total da compra é de {soma}')

print(lista_de_compras)

