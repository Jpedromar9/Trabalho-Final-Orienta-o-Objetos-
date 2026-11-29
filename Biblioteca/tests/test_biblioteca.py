import unittest
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO

from model.Livro import Livro
from model.Cliente import Cliente
from model.Emprestimo import Emprestimo


class TesteLivro(unittest.TestCase):
    def testDadosEAlteracoes(self):
        livro = Livro(10, "Livro A", "Autor A")
        self.assertEqual(livro.getCodigo(), 10)
        livro.setTitulo("Livro B")
        livro.setAutor("Autor B")
        self.assertEqual(livro.getTitulo(), "Livro B")
        self.assertEqual(livro.getAutor(), "Autor B")
        self.assertIn("Livro B", str(livro))
        self.assertIn("Autor B", str(livro))
        with self.assertRaises(ValueError):
            livro.setTitulo("  ")
        with self.assertRaises(ValueError):
            livro.setAutor("")
        self.assertEqual(livro.getTitulo(), "Livro B")
        self.assertEqual(livro.getAutor(), "Autor B")


class TesteEmprestimo(unittest.TestCase):
    def setUp(self):
        self.cliente = Cliente(1, "Ana Teste", "ana", "0123")
        self.livro = Livro(10, "Livro A", "Autor A")
        self.emprestimo = Emprestimo(100, self.cliente, datetime(2026, 11, 1, 13), self.livro)

    def testAssociacoes(self):
        self.assertIs(self.emprestimo.getCliente(), self.cliente)
        self.assertIs(self.emprestimo.getLivros()[0], self.livro)
        self.assertEqual(self.emprestimo.getDataEmprestimo(), datetime(2026, 11, 1))
        self.assertFalse(self.emprestimo.removeLivro(self.livro))
        self.assertFalse(self.emprestimo.addLivro(Livro(10, "Duplicado", "Autor")))
        self.assertTrue(self.emprestimo.addLivro(Livro(20, "Livro B", "Autor B")))
        self.assertTrue(self.emprestimo.addLivro(Livro(30, "Livro C", "Autor C")))
        self.assertFalse(self.emprestimo.addLivro(Livro(40, "Livro D", "Autor D")))
        self.emprestimo.getLivros().clear()
        self.assertEqual(len(self.emprestimo.getLivros()), 3)
        self.assertTrue(self.emprestimo.removeLivro(Livro(20, "Outro título", "Autor")))
        self.assertFalse(self.emprestimo.removeLivro(Livro(99, "Ausente", "Autor")))
        self.assertEqual(len(self.emprestimo.getLivros()), 2)

    def testAssociacoesObrigatorias(self):
        with self.assertRaises(ValueError):
            Emprestimo(101, None, datetime(2026, 11, 1), self.livro)
        with self.assertRaises(ValueError):
            Emprestimo(101, self.cliente, datetime(2026, 11, 1), None)

    def testPrazoEMulta(self):
        self.emprestimo.addLivro(Livro(20, "Livro B", "Autor B"))
        self.assertEqual(self.emprestimo.dataDevolucao(), datetime(2026, 11, 15))
        self.assertEqual(self.emprestimo.diasAtraso(datetime(2026, 11, 14)), 0)
        self.assertEqual(self.emprestimo.calcularMulta(datetime(2026, 11, 15, 23, 59)), 0)
        self.assertEqual(self.emprestimo.calcularMulta(datetime(2026, 11, 16)), 3.0)
        self.assertEqual(self.emprestimo.calcularMulta(datetime(2026, 11, 20)), 15.0)

    def testDuasRenovacoes(self):
        hoje = datetime(2026, 11, 15, 23)
        quantidade = self.emprestimo.proximaRenovacao(hoje)
        self.assertEqual(quantidade, 1)
        self.assertEqual(self.emprestimo.getRenovacoes(), 0)
        self.emprestimo.setRenovacoes(quantidade)
        self.assertEqual(self.emprestimo.dataDevolucao(), datetime(2026, 11, 29))
        self.emprestimo.setRenovacoes(self.emprestimo.proximaRenovacao(hoje))
        self.assertEqual(self.emprestimo.dataDevolucao(), datetime(2026, 12, 13))
        with self.assertRaises(ValueError):
            self.emprestimo.proximaRenovacao(hoje)
        self.assertEqual(self.emprestimo.getRenovacoes(), 2)
        self.assertEqual(self.emprestimo.getDataEmprestimo(), datetime(2026, 11, 1))

    def testRenovacaoAtrasadaEContadorInvalido(self):
        with self.assertRaises(ValueError):
            self.emprestimo.proximaRenovacao(datetime(2026, 11, 16))
        for quantidade in (-1, 3, 1.5, True):
            with self.assertRaises(ValueError):
                self.emprestimo.setRenovacoes(quantidade)
        self.assertEqual(self.emprestimo.getRenovacoes(), 0)

    def testPrazoInicialForaDoIntervalo(self):
        with self.assertRaisesRegex(ValueError, "Vencimento fora"):
            Emprestimo(101, self.cliente, datetime(9999, 12, 18), self.livro)
        valido = Emprestimo(102, self.cliente, datetime(9999, 12, 17), self.livro)
        self.assertEqual(valido.dataDevolucao(), datetime(9999, 12, 31))

    def testResumo(self):
        texto = self.emprestimo.resumo(datetime(2026, 11, 20), True)
        for trecho in ("100", "Ana Teste", "Livro A", "01/11/2026", "15/11/2026", "R$ 7,50"):
            self.assertIn(trecho, texto)
        textoCliente = self.emprestimo.resumo(datetime(2026, 11, 15), False)
        self.assertNotIn("Ana Teste", textoCliente)
        self.assertNotIn("Multa:", textoCliente)


class TesteIntegracaoBiblioteca(unittest.TestCase):
    def setUp(self):
        from model.Biblioteca import Biblioteca
        self.Biblioteca = Biblioteca
        temporario = TemporaryDirectory()
        self.addCleanup(temporario.cleanup)
        self.pasta = Path(temporario.name)
        self.gravar("usuarios.txt", "1;Ana Teste;Cliente;ana;0123\n2;Bia Teste;Cliente;bia;1234\n3;Carlos Teste;Bibliotecario;carlos;4321\n")
        self.gravar("livros.txt", "10;Livro A;Autor A\n20;Livro B;Autor B\n30;Livro C;Autor C\n40;Livro D;Autor D\n")
        self.gravar("emprestimos.txt", "100;1;10;01/11/2026\n100;1;20;01/11/2026\n101;2;30;01/11/2026\n")
        self.biblioteca = Biblioteca(self.pasta)
        self.biblioteca.carregarArquivos()
        self.ana = self.biblioteca.entrar("ana", "0123")
        self.bia = self.biblioteca.entrar("bia", "1234")
        self.bibliotecario = self.biblioteca.entrar("carlos", "4321")

    def gravar(self, nome, conteudo):
        # Todos os dados são fictícios; não altera os TXT da demonstração.
        with open(self.pasta / nome, "w", encoding="utf-8") as arquivo:
            arquivo.write(conteudo)

    def testLoginConsultasEPermissoes(self):
        self.assertIsInstance(self.ana, Cliente)
        self.assertIsNone(self.biblioteca.entrar("ana", "123"))
        self.assertIsNone(self.biblioteca.entrar("inexistente", "1234"))
        self.assertEqual(len(self.biblioteca.listarLivros()), 4)
        registros = self.biblioteca.listarEmprestimosCliente(self.ana)
        self.assertEqual([e.getCodigo() for e in registros], [100])
        self.assertEqual(len(registros[0].getLivros()), 2)
        self.assertIs(registros[0].getLivros()[0], self.biblioteca.listarLivros()[0])
        self.assertEqual(len(self.biblioteca.listarTodosEmprestimos(self.bibliotecario)), 2)
        with self.assertRaises(ValueError):
            self.biblioteca.listarTodosEmprestimos(self.ana)
        with self.assertRaises(ValueError):
            self.biblioteca.listarEmprestimosCliente(Cliente(1, "Ana Teste", "ana", "0123"))
        with self.assertRaises(ValueError):
            self.biblioteca.renovarEmprestimo(self.bia, 100, datetime(2026, 11, 10))
        with self.assertRaises(ValueError):
            self.biblioteca.renovarEmprestimo(self.bibliotecario, 100, datetime(2026, 11, 10))

    def testPersistencia(self):
        hoje = datetime(2026, 11, 10)
        self.assertEqual(self.biblioteca.renovarEmprestimo(self.ana, 100, hoje), datetime(2026, 11, 29))
        nova = self.Biblioteca(self.pasta)
        nova.carregarArquivos()
        ana = nova.entrar("ana", "0123")
        emprestimo = nova.listarEmprestimosCliente(ana)[0]
        self.assertEqual(emprestimo.getRenovacoes(), 1)
        self.assertEqual(nova.renovarEmprestimo(ana, 100, hoje), datetime(2026, 12, 13))
        with self.assertRaises(ValueError):
            nova.renovarEmprestimo(ana, 100, hoje)
        self.assertEqual(emprestimo.getRenovacoes(), 2)
        with self.assertRaises(ValueError):
            nova.renovarEmprestimo(ana, 100, datetime(2026, 12, 14))
        self.assertEqual((self.pasta / "renovacoes.txt").read_text(encoding="utf-8").strip(), "100;2")

    def testFalhaDeGravacao(self):
        hoje = datetime(2026, 11, 10)
        self.biblioteca.renovarEmprestimo(self.ana, 100, hoje)
        caminho = self.pasta / "renovacoes.txt"
        anterior = caminho.read_bytes()
        emprestimo = self.biblioteca.listarEmprestimosCliente(self.ana)[0]
        with patch.object(Path, "replace", side_effect=OSError("Falha simulada")):
            with self.assertRaises(OSError):
                self.biblioteca.renovarEmprestimo(self.ana, 100, hoje)
        self.assertEqual(emprestimo.getRenovacoes(), 1)
        self.assertEqual(emprestimo.dataDevolucao(), datetime(2026, 11, 29))
        self.assertEqual(caminho.read_bytes(), anterior)
        self.assertEqual(list(self.pasta.glob("*.tmp")), [])

    def testRegistrosInvalidos(self):
        self.gravar("emprestimos.txt", "100;1;10;01/11/2026\n100;1;20;01/11/2026\n100;1;30;01/11/2026\n100;1;40;01/11/2026\n100;1;10;01/11/2026\n100;2;40;01/11/2026\n102;1;10;31/11/2026\n103;9;10;01/11/2026\n104;1;99;01/11/2026\n105;1\n")
        self.gravar("renovacoes.txt", "100;3\n100;1\n100;2\n999;1\n")
        saida = StringIO()
        with redirect_stdout(saida):
            self.biblioteca.carregarArquivos()
        ana = self.biblioteca.entrar("ana", "0123")
        registros = self.biblioteca.listarEmprestimosCliente(ana)
        self.assertEqual(len(registros), 1)
        self.assertEqual(len(registros[0].getLivros()), 3)
        self.assertEqual(registros[0].getRenovacoes(), 1)
        self.assertIn("emprestimos.txt", saida.getvalue())
        self.assertIn("renovacoes.txt", saida.getvalue())

    def testArquivoObrigatorioAusente(self):
        (self.pasta / "livros.txt").unlink()
        with self.assertRaises(OSError):
            self.biblioteca.carregarArquivos()
        self.assertIsNone(self.biblioteca.entrar("ana", "0123"))
        self.assertEqual(self.biblioteca.listarLivros(), [])

    def testRenovacaoForaDoIntervaloPreservaDados(self):
        self.gravar("emprestimos.txt", "100;1;10;16/12/9999\n101;2;20;01/11/2026\n")
        self.gravar("renovacoes.txt", "101;1\n")
        self.biblioteca.carregarArquivos()
        ana = self.biblioteca.entrar("ana", "0123")
        emprestimo = self.biblioteca.listarEmprestimosCliente(ana)[0]
        caminho = self.pasta / "renovacoes.txt"
        anterior = caminho.read_bytes()

        with self.assertRaisesRegex(ValueError, "Vencimento fora"):
            self.biblioteca.renovarEmprestimo(ana, 100, datetime(9999, 12, 16))

        self.assertEqual(emprestimo.getRenovacoes(), 0)
        self.assertEqual(emprestimo.dataDevolucao(), datetime(9999, 12, 30))
        self.assertEqual(caminho.read_bytes(), anterior)
        self.assertEqual(list(self.pasta.glob("*.tmp")), [])

    def testContadorRestauradoForaDoIntervalo(self):
        self.gravar("emprestimos.txt", "100;1;10;03/12/9999\n")
        self.gravar("renovacoes.txt", "100;2\n100;1\n")
        saida = StringIO()
        with redirect_stdout(saida):
            self.biblioteca.carregarArquivos()

        ana = self.biblioteca.entrar("ana", "0123")
        emprestimo = self.biblioteca.listarEmprestimosCliente(ana)[0]
        self.assertEqual(emprestimo.getRenovacoes(), 1)
        self.assertEqual(emprestimo.dataDevolucao(), datetime(9999, 12, 31))
        self.assertIn("renovacoes.txt, linha 1 ignorada: Vencimento fora", saida.getvalue())

    def testLeituraComDatasEFormatosInvalidos(self):
        self.gravar(
            "emprestimos.txt",
            "100;1;10;29/02/2024\n\n101;1;20;29/02/2026\n102;1;20;1/11/2026\n"
            "103;1;20;01/1/2026\n104;1;20;01/11/026\n105;1;20;2026-11-01\n"
            "106;1;20;18/12/9999\n107;1;30;01/11/0001\n108;1\n",
        )
        saida = StringIO()
        with redirect_stdout(saida):
            self.biblioteca.carregarArquivos()

        self.assertIsNone(self.biblioteca.entrar("ana", "123"))
        ana = self.biblioteca.entrar("ana", "0123")
        registros = self.biblioteca.listarEmprestimosCliente(ana)
        self.assertEqual([e.getCodigo() for e in registros], [100, 107])
        self.assertEqual(registros[0].getDataEmprestimo(), datetime(2024, 2, 29))
        self.assertEqual(registros[1].getDataEmprestimo(), datetime(1, 11, 1))
        for linha in (3, 4, 5, 6, 7, 8, 10):
            self.assertIn(f"emprestimos.txt, linha {linha} ignorada", saida.getvalue())

    def testLeituraDeRenovacoesIlegiveis(self):
        (self.pasta / "renovacoes.txt").write_bytes(b"\xff")
        with self.assertRaisesRegex(OSError, "renovacoes.txt"):
            self.biblioteca.carregarArquivos()
        self.assertIsNone(self.biblioteca.entrar("ana", "0123"))
        self.assertEqual(self.biblioteca.listarLivros(), [])

    def testMenus(self):
        saida = StringIO()
        with patch("builtins.input", side_effect=["9", "1", "2", "4", "5"]), redirect_stdout(saida):
            self.ana.menu(self.biblioteca)
        texto = saida.getvalue()
        self.assertIn("Renovar Empréstimo", texto)
        self.assertIn("Opção inválida", texto)
        self.assertIn("Tech Library", texto)
        self.assertNotIn("Bia Teste", texto)
        saida = StringIO()
        with patch("builtins.input", side_effect=["1", "2", "3", "4"]), redirect_stdout(saida):
            self.bibliotecario.menu(self.biblioteca)
        texto = saida.getvalue()
        self.assertNotIn("Renovar Empréstimo", texto)
        self.assertIn("Ana Teste", texto)
        self.assertIn("Bia Teste", texto)


if __name__ == "__main__":
    unittest.main()
