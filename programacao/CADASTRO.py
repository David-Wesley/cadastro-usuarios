import json
from pathlib import Path

ARQUIVO_USUARIOS = Path(__file__).resolve().parent / "usuarios.json"


def carregar_usuarios() -> list[dict[str, str]]:
    if not ARQUIVO_USUARIOS.exists():
        return []

    try:
        with ARQUIVO_USUARIOS.open("r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
    except json.JSONDecodeError:
        return []

    return dados if isinstance(dados, list) else []


def salvar_usuarios(usuarios: list[dict[str, str]]) -> None:
    with ARQUIVO_USUARIOS.open("w", encoding="utf-8") as arquivo:
        json.dump(usuarios, arquivo, indent=2, ensure_ascii=False)


def cadastrar_usuario(usuarios: list[dict[str, str]], nome: str, email: str) -> None:
    usuarios.append({"nome": nome.strip(), "email": email.strip()})
    salvar_usuarios(usuarios)


usuarios = carregar_usuarios()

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
        cadastrar_usuario(usuarios, nome, email)
        print("Usuário cadastrado com sucesso!")

    elif opcao == "2":
        print("=== LISTA DE USUÁRIOS ===")
        if not usuarios:
            print("Nenhum usuário cadastrado.")
        else:
            for i, usuario in enumerate(usuarios, start=1):
                print(f"{i}. Nome: {usuario['nome']}, Email: {usuario['email']}")

    elif opcao == "3":
        print("Saindo do programa...")
        break

    else:
        print("Opção inválida. Tente novamente.")

    print()
