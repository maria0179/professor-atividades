nome = input('Digite seu nome: ')
senha = input('Digite sua senha: ')

while nome == senha:
    print('Sua senha não pode ser igual ao seu nome.')
    print('Por favor, digite novamente seu nome e senha.')

    nome = input('Digite seu nome: ')
    senha = input('Digite sua senha: ')

print('Olá,', nome + ', sua senha está segura comigo ;)')
