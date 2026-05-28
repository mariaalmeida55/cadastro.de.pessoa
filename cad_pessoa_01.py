import os

opcao = 0
pessoa_nome = []
email_usuario = []
telefone_usuario = []

while opcao != 3:
    print("=======MENU===========")
    print("1 - Cadastrar")
    print("2 - Listar")
    print("3 - Para alterar 1 usuário")
    print("4 - Para excluir 1 usuário")
    print("5 - Sair do programa")
    opcao = int(input("Escolha uma opção: "))
    print("======================")

    if opcao == 1:
        nome = input("Digite o seu usuário: ")
        telefone = input("Digite o seu número de telefone: ")
        email = input("Digite o seu email: ")

        pessoa_nome.append(nome)
        telefone_usuario.append(telefone)
        email_usuario.append(email)

        print("Usuário cadastrado com sucesso!!")
        input()
        os.system("cls")

    elif opcao == 2:
        print("Listar pessoas")

        for nome, telefone, email in zip(pessoa_nome, telefone_usuario, email_usuario):
            print("===============================================")
            print(f"Seu nome de usuário é {pessoa_nome}")
            print(f"Seu email registrado é {email_usuario}")
            print(f"Seu telefone registrado é {telefone_usuario}")

            input()
            os.system("cls")

    elif opcao == 3:
        print("======Alterar nome do usuário======")

        for nome, telefone, email in zip(pessoa_nome, telefone_usuario, email_usuario):
            print("==============================")
            indice = int(input("Escolha o número do usuário: "))

            if indice < len(pessoa_nome):
                novo_nome = input("Escreva o seu novo nome de usuário: ")
                novo_telefone = input("Escreva o novo número de telefone")
                novo_email = input("Escreva o seu novo email: ")

                pessoa_nome[indice] = novo_nome
                telefone_usuario[indice] = novo_telefone
                email_usuario[indice] = novo_email

                print("Usuário atualizado com sucesso")
            else:
                print("Índice inválido")

            input()
            os.system("cls")

    elif opcao == 4:
        print("======EXCLUIR O USUÁRIO======")

        for nome, telefone, email in zip(pessoa_nome, telefone_usuario, email_usuario):
            print("=========================")
            indice = input("Digite o nome do usuário que deseja excluir")
            if indice < len(pessoa_nome):
                pessoa_nome.pop(indice)
                telefone_usuario.pop(indice)
                email_usuario.pop(indice)

                print("Usuário excluído com sucesso!")
            else:
                print("índice inválido")
            
            input()
            os.system("cls")