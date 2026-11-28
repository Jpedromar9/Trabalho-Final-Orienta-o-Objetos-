import abc
from datetime import datetime


class Usuario(abc.ABC):
    def __init__(self, codigo, nome, login, senha):
        self.__codigo = codigo
        self.setNome(nome)
        self.__login = login
        self.__senha = senha

    def getCodigo(self):
        return self.__codigo

    def getNome(self):
        return self.__nome

    def getLogin(self):
        return self.__login

    def setNome(self, nome):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome deve ser preenchido.")
        self.__nome = nome

    def autenticar(self, login, senha):
        # A comparação textual preserva maiúsculas e zeros à esquerda.
        return self.__login == login and self.__senha == senha

    def __str__(self):
        return f"{self.__codigo} - {self.__nome}"

    @abc.abstractmethod
    def menu(self, biblioteca):
        """Executa o menu do perfil até o usuário escolher Sair."""

    def _exibirEmprestimos(self, emprestimos, incluirCliente):
        if not emprestimos:
            print("Nenhum empréstimo encontrado.")
        # Todos os resumos da consulta usam a mesma data de referência.
        dataAtual = datetime.now()
        for emprestimo in emprestimos:
            print(emprestimo.resumo(dataAtual, incluirCliente))

    def _exibirLivros(self, biblioteca):
        livros = biblioteca.listarLivros()
        if not livros:
            print("Acervo vazio.")
        for livro in livros:
            print(livro)
