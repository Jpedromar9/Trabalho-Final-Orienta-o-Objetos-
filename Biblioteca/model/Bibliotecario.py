from model.Interface import interface
from model.Usuario import Usuario


class Bibliotecario(Usuario):
    def __init__(self, codigo, nome, login, senha):
        super().__init__(codigo, nome, login, senha)

    def menu(self, biblioteca):
        while True:
            interface.menu(
                self.getNome(), "Bibliotecário",
                "1 - Visualizar Empréstimos\n2 - Visualizar Livros\n3 - Sobre\n4 - Sair",
            )
            opcao = input("Escolha uma opção: ").strip()
            if opcao == "1":
                try:
                    # A consulta geral identifica o titular em cada resumo.
                    emprestimos = biblioteca.listarTodosEmprestimos(self)
                    self._exibirEmprestimos(emprestimos, True)
                except ValueError as erro:
                    interface.mensagem(f"Consulta recusada: {erro}", "red")
            elif opcao == "2":
                self._exibirLivros(biblioteca)
            elif opcao == "3":
                interface.sobre(biblioteca.textoSobre())
            elif opcao == "4":
                return
            else:
                interface.mensagem("Opção inválida.", "yellow")
