usuarios = []

while True:

    print("=== CADASTRO DE USUÁRIOS ===")
    print()
    print("1. Cadastrar usuário")
    print("2. Listar usuários")
    print("3. Sair")
    
    opcao = input("Escolha uma opção: ")
    
    if opcao == "1":
        nome = input("Digite o nome do usuário: ")
        email = input("Digite o email do usuário: ")
        usuario = {"nome": nome, "email": email}
        usuarios.append(usuario)
        print("Usuário cadastrado com sucesso!")
        
    elif opcao == "2":
        if not usuarios:
            print("Nenhum usuário cadastrado.")
        else:
            print("=== LISTA DE USUÁRIOS ===")
            for i, usuario in enumerate(usuarios, start=1):
                print(f"{i}. Nome: {usuario['nome']}, Email: {usuario['email']}")
                
    elif opcao == "3":
        print("Saindo do programa...")
        break
        
    else:
        print("Opção inválida. Tente novamente.")
    
    print()  # Adiciona uma linha em branco para melhor visualização

