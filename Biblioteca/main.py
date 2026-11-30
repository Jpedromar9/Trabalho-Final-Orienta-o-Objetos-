from pathlib import Path

from model.Biblioteca import Biblioteca


def principal():
    biblioteca = Biblioteca(Path(__file__).resolve().parent)
    try:
        biblioteca.carregarArquivos()
    except (OSError, UnicodeError) as erro:
        print(f"Falha ao carregar os dados da biblioteca: {erro}")
        return

    print(f"=== {biblioteca} ===")
    login = input("Informe o login do usuário: ")
    senha = input("Informe a senha do usuário: ")
    usuario = biblioteca.entrar(login, senha)
    if usuario is None:
        print("Acesso negado.")
        return

    usuario.menu(biblioteca)


if __name__ == "__main__":
    principal()
