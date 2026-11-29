from datetime import datetime, timedelta
from model.Cliente import Cliente
from model.Livro import Livro


class Emprestimo:
    PRAZO_INICIAL_DIAS = 14
    DIAS_POR_RENOVACAO = 14
    LIMITE_RENOVACOES = 2
    MULTA_DIARIA_POR_LIVRO = 1.50
    MIN_LIVROS = 1
    MAX_LIVROS = 3

    def __init__(self, codigo: int, cliente: Cliente, dataEmprestimo: datetime,
                 primeiroLivro: Livro) -> None:
        if not isinstance(cliente, Cliente):
            raise ValueError("O empréstimo precisa de um cliente.")
        if not isinstance(primeiroLivro, Livro):
            raise ValueError("O empréstimo precisa de um livro.")
        if not isinstance(dataEmprestimo, datetime):
            raise ValueError("Data do empréstimo inválida.")
        self.__codigo = codigo
        self.__cliente = cliente
        # Os prazos são contados por dia de calendário, sem horário.
        self.__dataEmprestimo = datetime.combine(dataEmprestimo.date(), datetime.min.time())
        self.__livros = [primeiroLivro]
        self.__renovacoes = 0
        self.__calcularVencimento(self.__renovacoes)

    def getCodigo(self) -> int:
        return self.__codigo

    def getCliente(self) -> Cliente:
        return self.__cliente

    def getDataEmprestimo(self) -> datetime:
        return self.__dataEmprestimo

    def getLivros(self) -> list[Livro]:
        # A cópia protege a lista interna contra alterações externas.
        return self.__livros.copy()

    def getRenovacoes(self) -> int:
        return self.__renovacoes

    def setRenovacoes(self, quantidade: int) -> None:
        if type(quantidade) is not int or not 0 <= quantidade <= self.LIMITE_RENOVACOES:
            raise ValueError("Quantidade de renovações inválida.")
        self.__calcularVencimento(quantidade)
        self.__renovacoes = quantidade

    def addLivro(self, livro: Livro) -> bool:
        if not isinstance(livro, Livro) or len(self.__livros) >= self.MAX_LIVROS:
            return False
        for associado in self.__livros:
            if associado.getCodigo() == livro.getCodigo():
                return False
        self.__livros.append(livro)
        return True

    def removeLivro(self, livro: Livro) -> bool:
        if not isinstance(livro, Livro) or len(self.__livros) <= self.MIN_LIVROS:
            return False
        for associado in self.__livros:
            if associado.getCodigo() == livro.getCodigo():
                self.__livros.remove(associado)
                return True
        return False

    def dataDevolucao(self) -> datetime:
        return self.__calcularVencimento(self.__renovacoes)

    def __calcularVencimento(self, quantidade: int) -> datetime:
        prazo = self.PRAZO_INICIAL_DIAS + quantidade * self.DIAS_POR_RENOVACAO
        try:
            return self.__dataEmprestimo + timedelta(days=prazo)
        except OverflowError as erro:
            raise ValueError("Vencimento fora do intervalo de datas permitido.") from erro

    def diasAtraso(self, dataAtual: datetime) -> int:
        dias = (dataAtual.date() - self.dataDevolucao().date()).days
        return max(0, dias)

    def calcularMulta(self, dataAtual: datetime) -> float:
        return self.diasAtraso(dataAtual) * len(self.__livros) * self.MULTA_DIARIA_POR_LIVRO

    def proximaRenovacao(self, dataAtual: datetime) -> int:
        if self.diasAtraso(dataAtual) > 0:
            raise ValueError("Empréstimo atrasado não pode ser renovado.")
        if self.__renovacoes >= self.LIMITE_RENOVACOES:
            raise ValueError("Limite de renovações atingido.")
        quantidade = self.__renovacoes + 1
        # Valida o vencimento candidato antes que a Biblioteca grave o contador.
        self.__calcularVencimento(quantidade)
        return quantidade

    def resumo(self, dataAtual: datetime, incluirCliente: bool) -> str:
        texto = f"Empréstimo: {self.__codigo}"
        if incluirCliente:
            texto += f"\nCliente: {self.__cliente.getCodigo()} - {self.__cliente.getNome()}"
        texto += "\nLivros:"
        for livro in self.__livros:
            texto += f"\n  {livro}"
        texto += f"\nData do empréstimo: {self.__dataEmprestimo:%d/%m/%Y}"
        texto += f"\nDevolução prevista: {self.dataDevolucao():%d/%m/%Y}"
        texto += f"\nRenovações: {self.__renovacoes}/{self.LIMITE_RENOVACOES}"
        multa = self.calcularMulta(dataAtual)
        if multa > 0:
            valor = f"{multa:.2f}".replace(".", ",")
            texto += f"\nMulta: R$ {valor}"
        return texto

    def __str__(self) -> str:
        return f"Empréstimo {self.__codigo} - {self.__cliente.getNome()}"
