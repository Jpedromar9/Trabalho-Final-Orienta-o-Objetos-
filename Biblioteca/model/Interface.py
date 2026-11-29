from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text


class Interface:
    CIANO = "#06B6D4"
    BRANCO_GELO = "#F8FAFC"
    TITULO = "bright_cyan"
    SLOGAN = "Tecnologia a serviço do conhecimento."

    def __init__(self):
        self.__console = Console()

    def __painel(self, texto, titulo, borda, limite):
        self.__console.print(Panel(
            texto,
            title=Text(titulo, style=f"bold {borda}"),
            title_align="left",
            border_style=borda,
            width=min(limite, self.__console.width),
            box=box.ROUNDED,
            padding=(0, 1),
        ))

    def login(self, identificacao):
        produto, separador, empresa = identificacao.partition(" | ")
        texto = Text(produto, style=f"bold {self.TITULO}")
        texto.append(f"{separador}{empresa}", style=self.BRANCO_GELO)
        texto.append(f"\n{self.SLOGAN}", style=self.BRANCO_GELO)
        self.__painel(texto, "Identificação", self.TITULO, 56)

    def menu(self, nome, perfil, opcoes):
        texto = Text(style=self.BRANCO_GELO)
        texto.append(nome, style="bold")
        texto.append(f" | {perfil}", style=self.TITULO)
        texto.append("\n")
        for opcao in opcoes.splitlines():
            numero, separador, descricao = opcao.partition(" - ")
            texto.append("\n")
            texto.append(numero, style=f"bold {self.TITULO}")
            texto.append(f"{separador}{descricao}")
        self.__painel(texto, "Menu", self.TITULO, 60)

    def mensagem(self, texto, cor):
        cores = {
            "green": "bright_green",
            "red": "bright_red",
            "yellow": "bright_yellow",
            self.CIANO: self.TITULO,
        }
        self.__console.print(Text(texto, style=f"bold {cores.get(cor, cor)}"))

    def sobre(self, texto):
        cabecalho, _, conteudo = texto.partition("\n\n")
        historia, _, equipe = conteudo.partition("\n\n")
        painel = Text(style=self.BRANCO_GELO)
        painel.append(cabecalho, style=f"bold {self.TITULO}")
        painel.append(f"\n{self.SLOGAN}\n\n")
        painel.append("Nossa história\n", style=f"bold {self.TITULO}")
        painel.append(f"{historia}\n\n")
        painel.append("Nossa equipe", style=f"bold {self.TITULO}")
        for integrante in equipe.splitlines():
            nome, separador, funcao = integrante.partition(" — ")
            painel.append(f"\n{nome}", style="bold")
            painel.append(f"{separador}{funcao}")
        self.__painel(painel, "Sobre", self.TITULO, 88)

    def livros(self, livros):
        if not livros:
            self.mensagem("Acervo vazio.", "yellow")
            return

        largura = min(100, self.__console.width)
        tabela = Table(
            title=Text("Acervo da Tech Library", style=f"bold {self.TITULO}"),
            box=box.SIMPLE,
            width=largura,
            border_style=self.TITULO,
            style=self.BRANCO_GELO,
            header_style=f"bold {self.TITULO}",
        )
        # Em largura reduzida, empilha os campos para dar espaço aos títulos.
        if largura < 42:
            tabela.add_column("Código / Título / Autor", overflow="fold")
            tabela.show_lines = True
            for livro in livros:
                tabela.add_row(Text(
                    f"Código: {livro.getCodigo()}\n"
                    f"Título: {livro.getTitulo()}\n"
                    f"Autor: {livro.getAutor()}"
                ))
        else:
            tabela.add_column("Código", justify="right", width=6, overflow="fold")
            tabela.add_column("Título", ratio=3, overflow="fold")
            tabela.add_column("Autor", ratio=2, overflow="fold")
            for livro in livros:
                tabela.add_row(
                    Text(str(livro.getCodigo()), style="bold"),
                    Text(livro.getTitulo()),
                    Text(livro.getAutor()),
                )
        self.__console.print(tabela)

    def emprestimos(self, emprestimos, dataAtual, incluirCliente):
        if not emprestimos:
            self.mensagem("Nenhum empréstimo encontrado.", "yellow")
            return

        for emprestimo in emprestimos:
            if emprestimo.diasAtraso(dataAtual) > 0:
                situacao, cor = "Atrasado", "bright_red"
            elif emprestimo.dataDevolucao().date() == dataAtual.date():
                situacao, cor = "Vence hoje", "bright_yellow"
            else:
                situacao, cor = "Em dia", "bright_green"

            conteudo = emprestimo.resumo(dataAtual, incluirCliente)
            codigo, separador, detalhes = conteudo.partition("\n")
            painel = Text(codigo, style=self.BRANCO_GELO)
            painel.stylize("bold")
            painel.append(f"{separador}{detalhes}")
            if situacao != "Atrasado":
                painel.append("\nMulta: R$ 0,00")
            painel.highlight_words(
                ["Cliente:", "Livros:", "Data do empréstimo:", "Devolução prevista:", "Renovações:"],
                "bold",
            )
            painel.highlight_words(["Multa:"], f"bold {cor}")
            self.__painel(painel, situacao, cor, 80)


interface = Interface()
