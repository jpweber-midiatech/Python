# CALCULANDO MEDIA DE ALUNOS

alunos = int(input('Por favor informe a quantidade de alunos: '))
media = 0

for c in range(0, alunos):
    nome = str(input(f'Digite o nome do aluno {c + 1}: '))
    nota1 = float(input('Digite a primeira nota: '))
    nota2 = float(input('Digite a segunda nota: '))
    nota3 = float(input('Digite a terceira nota: '))
    media = (nota1 + nota2 + nota3) / 3
    print(f'O aluno(a) {nome} tirou as notas: {nota1}, {nota2} e {nota3}. Portanto, sua média final é {media: .2f}.')
    if media >= 7:
        print(f'O aluno(a) {nome} foi APROVADO(A)!!')
    else:
        print(f'O aluno(a) {nome} foi REPROVADO!!')
print('FIM')
