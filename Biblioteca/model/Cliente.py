from datetime import datetime

from model.Usuario import Usuario


class Cliente(Usuario):
    def __init__(self, codigo, nome, login, senha):
        super().__init__(codigo, nome, login, senha)

    def menu(self, biblioteca):
        while True:
            print("\n1 - Visualizar Empréstimos\n2 - Visualizar Livros"
                  "\n3 - Renovar Empréstimo\n4 - Sobre\n5 - Sair")
            opcao = input("Escolha uma opção: ").strip()
            if opcao == "1":
                try:
                    emprestimos = biblioteca.listarEmprestimosCliente(self)
                    self._exibirEmprestimos(emprestimos, False)
                except ValueError as erro:
                    print(f"Consulta recusada: {erro}")
            elif opcao == "2":
                self._exibirLivros(biblioteca)
            elif opcao == "3":
                self.__renovarEmprestimo(biblioteca)
            elif opcao == "4":
                print(biblioteca.textoSobre())
            elif opcao == "5":
                return
            else:
                print("Opção inválida.")

    def __renovarEmprestimo(self, biblioteca):
        try:
            codigo = int(input("Código do empréstimo: "))
        except ValueError:
            print("Código inválido. Informe um número inteiro.")
            return

        # A Biblioteca devolve o novo vencimento após gravar a renovação.
        try:
            vencimento = biblioteca.renovarEmprestimo(self, codigo, datetime.now())
        except ValueError as erro:
            print(f"Renovação recusada: {erro}")
        except OSError as erro:
            print(f"Falha ao gravar a renovação: {erro}")
        else:
            print(f"Empréstimo renovado. Devolução até {vencimento:%d/%m/%Y}.")
