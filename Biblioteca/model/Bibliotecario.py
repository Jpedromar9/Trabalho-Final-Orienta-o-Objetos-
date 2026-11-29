from model.Usuario import Usuario


class Bibliotecario(Usuario):
    def __init__(self, codigo, nome, login, senha):
        super().__init__(codigo, nome, login, senha)

    def menu(self, biblioteca):
        while True:
            print("\n1 - Visualizar Empréstimos\n2 - Visualizar Livros"
                  "\n3 - Sobre\n4 - Sair")
            opcao = input("Escolha uma opção: ").strip()
            if opcao == "1":
                try:
                    # A consulta geral identifica o titular em cada resumo.
                    emprestimos = biblioteca.listarTodosEmprestimos(self)
                    self._exibirEmprestimos(emprestimos, True)
                except ValueError as erro:
                    print(f"Consulta recusada: {erro}")
            elif opcao == "2":
                self._exibirLivros(biblioteca)
            elif opcao == "3":
                print(biblioteca.textoSobre())
            elif opcao == "4":
                return
            else:
                print("Opção inválida.")
