from pathlib import Path

from model.Biblioteca import Biblioteca
from model.Interface import interface


def principal():
    # Os TXT ficam ao lado deste arquivo, inclusive ao iniciar por outra pasta.
    biblioteca = Biblioteca(Path(__file__).resolve().parent)
    try:
        biblioteca.carregarArquivos()
    except (OSError, UnicodeError) as erro:
        interface.mensagem(f"Falha ao carregar os dados da biblioteca: {erro}", "red")
        return

    interface.login(str(biblioteca))
    login = input("Informe o login do usuário: ")
    senha = input("Informe a senha do usuário: ")
    usuario = biblioteca.entrar(login, senha)
    if usuario is None:
        interface.mensagem("Acesso negado.", "red")
        return

    # Cada perfil executa sua própria implementação de menu.
    usuario.menu(biblioteca)


if __name__ == "__main__":
    principal()
