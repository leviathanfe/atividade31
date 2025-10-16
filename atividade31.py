

# Crie um programa que permita até 3 tentativas de login.
#  Se o usuário errar o nome ou senha três vezes, o acesso deve ser bloqueado e o programa exibirá
#  “Usuário bloqueado por excesso de tentativas.”

senha_criada = (input("Escolha uma senha: "))
nome_criado = (input("Escolha um nome: "))

print("Para Acessar Sua Conta, Insira O Nome E Senha Que Você Criou.")

senha = (input("Digite sua senha: "))
nome = (input("Digite seu nome: "))

if senha == senha_criada and nome == nome_criado:
    print("Login realizado com sucesso!")
else:
    print("Usuário ou senha incorretos, restam duas tentativas.")
    senha = (input("Digite sua senha: "))
    nome = (input("Digite seu nome: "))
    
    if senha == senha_criada and nome == nome_criado:
        print("Login realizado com sucesso!")

    else:
        print("Usuário ou senha incorretos, resta uma tentativa.")
        senha = (input("Digite sua senha: "))
        nome = (input("Digite seu nome: "))

        if senha == senha_criada and nome == nome_criado:
         print("Login realizado com sucesso!")

        else:
            print("Usuário ou senha incorretos, usuário bloqueado por excesso de tentativas.")

