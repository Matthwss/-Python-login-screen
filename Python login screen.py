import time
nome = 0
senha = 0
opcao = 0
senha_Digitada = 0
while opcao != 2 and opcao != 3:
    print('[1]Cadastrar'
          '[2]Logar'
          '[3]Sair')
    opcao = int(input('Digite sua opcao: '))
    if opcao == 1:
        print('Vamos criar sua conta')
        nome = str(input('Qual seu nome? '))
        senha = int(input('Crie uma senha numerica: '))
print('Criando conta')
time.sleep(2)
while opcao != 1:
    print('[1]Entrar'
            '[2]Sair')
    opcao = int(input('Digite sua opcao: '))
    if opcao == 1:
        senha_Digitada = int(input('Digite sua senha: '))
        if senha_Digitada == senha:
            print('Logado com sucesso')
        else:
            print('Senha incorreta')

