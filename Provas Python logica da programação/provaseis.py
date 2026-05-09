#Sistema de Login

#Parte 1 cadastro:
print('Cadastre-se:')
usuario = str(input('Digite seu nome de usuário: '))
senha = str(input('Digite sua Senha: '))

tentativas = 3
print('Cadastrado!')
print('Acesse Nosso sistema: Insira novamente seu usuário e senha.')
while True:
    tentativausuario = str(input('USUARIO: '))
    tentativasenha = str(input('SENHA: '))
    if tentativausuario == usuario and tentativasenha == senha:
        print(f'Seja Bem-Vindo(a) {usuario} !!')
        break
    else:
        tentativas -= 1
        if tentativas == 0:
            print('ACESSO BLOQUEADO')
            break
        else:
            print(f'Tente novamente, você possui {tentativas} tentativas.')
    
