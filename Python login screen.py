usuario = str(input("Digite o nome de usuário: "))
senha = int(input('Digite sua senha: '))
login = str(input('Digite seu usuário: '))
senha2 = int(input('Digite sua senha: '))
if login == usuario and senha2 == senha:
    print('Acesso liberado')
else:
        print('login incorreto')