# Crie um programa que permita até 3 tentativas de login.
#  Se o usuário errar o nome ou senha três vezes, o acesso deve ser bloqueado e o programa
#  exibirá “Usuário bloqueado por excesso de tentativas.”

nome = input("Digite o nome: ") #o nome correto é levi
senha = input("Digite a senha: ") #a senha correta é bonito

if nome == "levi" and senha == "bonito":
    print("Login Realizado Com Sucesso!")
if nome != "levi" or senha != "bonito":
    print("Usuário Ou Senha incorretos, resta 2 tentativas...")

nome = input("Digite o nome: ") 
senha = input("Digite a senha: ") 

if nome != "levi" or senha != "bonito":
    print("Usuário Ou Senha incorretos, resta 1 tentativa...")

nome = input("Digite o nome: ") 
senha = input("Digite a senha: ") 

if nome != "levi" or senha != "bonito":
    print("Usuário Bloqueado Por Excesso De Tentativas, Tente Novamente Mais Tarde!")

