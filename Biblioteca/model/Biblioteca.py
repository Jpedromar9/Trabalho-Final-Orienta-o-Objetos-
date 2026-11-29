from datetime import datetime
from pathlib import Path
from uuid import uuid4

from model.Bibliotecario import Bibliotecario
from model.Cliente import Cliente
from model.Emprestimo import Emprestimo
from model.Livro import Livro
from model.Usuario import Usuario


class Biblioteca:
    ARQUIVO_USUARIOS = "usuarios.txt"
    ARQUIVO_LIVROS = "livros.txt"
    ARQUIVO_EMPRESTIMOS = "emprestimos.txt"
    ARQUIVO_RENOVACOES = "renovacoes.txt"
    FORMATO_DATA = "%d/%m/%Y"
    NOME_EMPRESA = "Tech Control"
    NOME_PRODUTO = "Tech Library"

    def __init__(self, pastaDados: Path) -> None:
        self.__pastaDados = pastaDados
        self.__usuarios: dict[int, Usuario] = {}
        self.__livros: list[Livro] = []
        self.__emprestimos: dict[int, Emprestimo] = {}

    def addUsuario(self, usuario: Usuario) -> bool:
        codigo = usuario.getCodigo()
        if codigo in self.__usuarios:
            return False

        for cadastrado in self.__usuarios.values():
            if cadastrado.getLogin() == usuario.getLogin():
                return False

        self.__usuarios[codigo] = usuario
        return True

    def addLivro(self, livro: Livro) -> bool:
        if self.__buscarLivro(livro.getCodigo()) is not None:
            return False
        self.__livros.append(livro)
        return True

    def carregarArquivos(self) -> None:
        self.__limparColecoes()
        try:
            self.__carregarUsuarios()
            self.__carregarLivros()
            self.__carregarEmprestimos()
            self.__carregarRenovacoes()
        except OSError:
            self.__limparColecoes()
            raise

    def entrar(self, login: str, senha: str) -> Usuario | None:
        for usuario in self.__usuarios.values():
            if usuario.autenticar(login, senha):
                return usuario
        return None

    def listarLivros(self) -> list[Livro]:
        return self.__livros.copy()

    def listarEmprestimosCliente(self, cliente: Cliente) -> list[Emprestimo]:
        self.__verificarUsuario(cliente, Cliente)
        emprestimosDoCliente = []
        for emprestimo in self.__emprestimosOrdenados():
            if emprestimo.getCliente() is cliente:
                emprestimosDoCliente.append(emprestimo)
        return emprestimosDoCliente

    def listarTodosEmprestimos(self, bibliotecario: Bibliotecario) -> list[Emprestimo]:
        self.__verificarUsuario(bibliotecario, Bibliotecario)
        return self.__emprestimosOrdenados()

    def renovarEmprestimo(self, cliente: Cliente, codigo: int, dataAtual: datetime) -> datetime:
        self.__verificarUsuario(cliente, Cliente)
        emprestimo = self.__emprestimos.get(codigo)
        if emprestimo is None or emprestimo.getCliente() is not cliente:
            raise ValueError("Empréstimo indisponível para este cliente.")

        quantidade = emprestimo.proximaRenovacao(dataAtual)
        # O contador em memória só muda depois de confirmar a gravação.
        self.__gravarRenovacoes(codigo, quantidade)
        emprestimo.setRenovacoes(quantidade)
        return emprestimo.dataDevolucao()

    def textoSobre(self) -> str:
        return (
            f"{self}\n\n"
            "A Tech Control nasceu da iniciativa de três estudantes de Engenharia de Software, "
            "com o objetivo de desenvolver soluções tecnológicas acessíveis, eficientes e intuitivas "
            "para a gestão de organizações. Inspirada pelos desafios operacionais de bibliotecas de grande "
            "porte, a empresa desenvolveu o Tech Library, seu primeiro produto, voltado à modernização dos "
            "serviços bibliotecários e à autonomia dos usuários.\n\n"
            "João Gabriel Coelho Guerson — Líder de projeto e desenvolvedor.\n"
            "João Pedro Marciano da Rocha — Analista de sistemas e desenvolvedor.\n"
            "Otávio da Silva Teixeira — Analista de qualidade e desenvolvedor."
        )

    def __str__(self) -> str:
        return f"{self.NOME_PRODUTO} | {self.NOME_EMPRESA}"

    def __limparColecoes(self) -> None:
        self.__usuarios.clear()
        self.__livros.clear()
        self.__emprestimos.clear()

    def __verificarUsuario(self, usuario: Usuario, perfil: type[Usuario]) -> None:
        if not isinstance(usuario, perfil) or self.__usuarios.get(usuario.getCodigo()) is not usuario:
            raise ValueError("Usuário sem permissão para esta operação.")

    def __emprestimosOrdenados(self) -> list[Emprestimo]:
        return [self.__emprestimos[codigo] for codigo in sorted(self.__emprestimos)]

    def __buscarLivro(self, codigo: int) -> Livro | None:
        for livro in self.__livros:
            if livro.getCodigo() == codigo:
                return livro
        return None

    def __lerRegistros(self, nomeArquivo: str, totalCampos: int, opcional: bool = False):
        registros = []
        caminho = self.__pastaDados / nomeArquivo
        try:
            with open(caminho, encoding="utf-8-sig") as arquivo:
                for numeroLinha, linha in enumerate(arquivo, start=1):
                    if not linha.strip():
                        continue

                    campos = linha.rstrip("\r\n").split(";")
                    if len(campos) != totalCampos or not all(campo.strip() for campo in campos):
                        print(f"{nomeArquivo}, linha {numeroLinha} ignorada: campos inválidos ou incompletos.")
                        continue
                    registros.append((numeroLinha, campos))
        except FileNotFoundError:
            if not opcional:
                raise
        except UnicodeError as erro:
            raise OSError(f"Não foi possível ler {nomeArquivo}: o arquivo precisa estar em UTF-8.") from erro

        return registros

    def __carregarUsuarios(self) -> None:
        nomeArquivo = self.ARQUIVO_USUARIOS
        perfis = {"Cliente": Cliente, "Bibliotecario": Bibliotecario}
        for numeroLinha, campos in self.__lerRegistros(nomeArquivo, 5):
            codigoTexto, nome, tipo, login, senha = campos
            try:
                codigo = int(codigoTexto)
                classeUsuario = perfis.get(tipo.strip())
                if classeUsuario is None:
                    raise ValueError("tipo de usuário desconhecido")

                # Login e senha continuam texto, inclusive quando começam com zero.
                usuario = classeUsuario(codigo, nome.strip(), login.strip(), senha)
                if not self.addUsuario(usuario):
                    raise ValueError("código de usuário ou login duplicado")
            except ValueError as erro:
                print(f"{nomeArquivo}, linha {numeroLinha} ignorada: {erro}.")

    def __carregarLivros(self) -> None:
        nomeArquivo = self.ARQUIVO_LIVROS
        for numeroLinha, campos in self.__lerRegistros(nomeArquivo, 3):
            codigoTexto, titulo, autor = campos
            try:
                livro = Livro(int(codigoTexto), titulo.strip(), autor.strip())
                if not self.addLivro(livro):
                    raise ValueError("código de livro duplicado")
            except ValueError as erro:
                print(f"{nomeArquivo}, linha {numeroLinha} ignorada: {erro}.")

    def __carregarEmprestimos(self) -> None:
        nomeArquivo = self.ARQUIVO_EMPRESTIMOS
        for numeroLinha, campos in self.__lerRegistros(nomeArquivo, 4):
            codigoTexto, clienteTexto, livroTexto, dataTexto = campos
            try:
                codigo = int(codigoTexto)
                cliente = self.__usuarios.get(int(clienteTexto))
                livro = self.__buscarLivro(int(livroTexto))
                if not isinstance(cliente, Cliente):
                    raise ValueError("cliente inexistente ou usuário sem perfil de cliente")
                if livro is None:
                    raise ValueError("livro inexistente")

                dataTexto = dataTexto.strip()
                dataEmprestimo = datetime.strptime(dataTexto, self.FORMATO_DATA)
                # strptime aceita dia e mês sem zero. A comparação exige DD/MM/AAAA.
                dataPadronizada = (
                    f"{dataEmprestimo.day:02d}/{dataEmprestimo.month:02d}/{dataEmprestimo.year:04d}"
                )
                if dataTexto != dataPadronizada:
                    raise ValueError("data fora do formato DD/MM/AAAA")

                # A primeira linha cria o objeto. As demais completam a mesma lista de livros.
                emprestimo = self.__emprestimos.get(codigo)
                if emprestimo is None:
                    self.__emprestimos[codigo] = Emprestimo(codigo, cliente, dataEmprestimo, livro)
                    continue

                if emprestimo.getCliente() is not cliente or emprestimo.getDataEmprestimo() != dataEmprestimo:
                    raise ValueError("titular ou data diverge da primeira linha válida do empréstimo")

                if not emprestimo.addLivro(livro):
                    for associado in emprestimo.getLivros():
                        if associado.getCodigo() == livro.getCodigo():
                            raise ValueError("livro repetido no empréstimo")
                    raise ValueError("limite de livros do empréstimo atingido")
            except ValueError as erro:
                print(f"{nomeArquivo}, linha {numeroLinha} ignorada: {erro}.")

    def __carregarRenovacoes(self) -> None:
        nomeArquivo = self.ARQUIVO_RENOVACOES
        codigosCarregados = set()
        for numeroLinha, campos in self.__lerRegistros(nomeArquivo, 2, opcional=True):
            codigoTexto, quantidadeTexto = campos
            try:
                codigo = int(codigoTexto)
                quantidade = int(quantidadeTexto)
                emprestimo = self.__emprestimos.get(codigo)
                if emprestimo is None:
                    raise ValueError("empréstimo inexistente")
                if codigo in codigosCarregados:
                    raise ValueError("contagem de renovações duplicada")

                emprestimo.setRenovacoes(quantidade)
                codigosCarregados.add(codigo)
            except ValueError as erro:
                print(f"{nomeArquivo}, linha {numeroLinha} ignorada: {erro}.")

    def __gravarRenovacoes(self, codigo: int, quantidade: int) -> None:
        destino = self.__pastaDados / self.ARQUIVO_RENOVACOES
        temporario = destino.with_name(f"{destino.name}.{uuid4().hex}.tmp")
        criado = False
        try:
            # O temporário fica na mesma pasta para substituir o TXT em uma única operação.
            with open(temporario, "x", encoding="utf-8") as arquivo:
                criado = True
                for chave in sorted(self.__emprestimos):
                    contador = quantidade if chave == codigo else self.__emprestimos[chave].getRenovacoes()
                    if contador > 0:
                        arquivo.write(f"{chave};{contador}\n")
            temporario.replace(destino)
            criado = False
        finally:
            if criado:
                try:
                    temporario.unlink()
                except OSError:
                    # Se a limpeza falhar, o chamador ainda recebe o erro original de gravação.
                    pass
