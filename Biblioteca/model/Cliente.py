from datetime import datetime

from model.Interface import interface
from model.Usuario import Usuario


class Cliente(Usuario):
    def __init__(self, codigo, nome, login, senha):
        super().__init__(codigo, nome, login, senha)

    def menu(self, biblioteca):
        while True:
            interface.menu(
                self.getNome(), "Cliente",
                "1 - Visualizar Empréstimos\n2 - Visualizar Livros\n"
                "3 - Renovar Empréstimo\n4 - Sobre\n5 - Sair",
            )
            opcao = input("Escolha uma opção: ").strip()
            if opcao == "1":
                try:
                    emprestimos = biblioteca.listarEmprestimosCliente(self)
                    self._exibirEmprestimos(emprestimos, False)
                except ValueError as erro:
                    interface.mensagem(f"Consulta recusada: {erro}", "red")
            elif opcao == "2":
                self._exibirLivros(biblioteca)
            elif opcao == "3":
                self.__renovarEmprestimo(biblioteca)
            elif opcao == "4":
                interface.sobre(biblioteca.textoSobre())
            elif opcao == "5":
                return
            else:
                interface.mensagem("Opção inválida.", "yellow")

    def __renovarEmprestimo(self, biblioteca):
        interface.mensagem("Renovação de empréstimo", interface.CIANO)
        try:
            codigo = int(input("Código do empréstimo: "))
        except ValueError:
            interface.mensagem("Código inválido. Informe um número inteiro.", "yellow")
            return

        # A Biblioteca devolve o novo vencimento após gravar a renovação.
        try:
            vencimento = biblioteca.renovarEmprestimo(self, codigo, datetime.now())
        except ValueError as erro:
            interface.mensagem(f"Renovação recusada: {erro}", "red")
        except OSError as erro:
            interface.mensagem(f"Falha ao gravar a renovação: {erro}", "red")
        else:
            interface.mensagem(f"Empréstimo renovado. Devolução até {vencimento:%d/%m/%Y}.", "green")
