import time

cadastro = []
pessoas = []
resp = 0

while True:
    print('-'*30)
    print('Vamos cadastrar seu usuário')
    print('-' * 30)

    cadastro.append(str(input('Digite seu nome:')))
    cadastro.append(str(input('Crie uma senha: ')))
    pessoas.append(cadastro[:])
    cadastro.clear()

    print('-'*30)
    print('Usuário cadastrado com sucesso')
    print('-'*30)

    resp = str(input('Quer continuar? [S/N] ')).upper()[0]
    if resp == 'N':
        break

print('-'*30)
print('Vamos logar')
print('-'*30)

while True:
    usuario = str(input('Digite seu usuário: '))
    senha = str(input('Digite sua senha: '))

    logado = False
    for pessoa in pessoas:
        if pessoa[0] == usuario and pessoa[1] == senha:
            logado = True
            break

    if logado:
        print('-'*30)
        print(f'Bem-vindo, {usuario}!')
        print('-'*30)
        break
    else:
        print('-'*30)
        print('Usuário ou senha incorretos. Tente novamente.')
        print('-'*30)