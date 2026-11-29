class Livro:
    def __init__(self, codigo: int, titulo: str, autor: str) -> None:
        self.__codigo = codigo
        self.setTitulo(titulo)
        self.setAutor(autor)

    def getCodigo(self) -> int:
        return self.__codigo

    def getTitulo(self) -> str:
        return self.__titulo

    def getAutor(self) -> str:
        return self.__autor

    def setTitulo(self, titulo: str) -> None:
        if not isinstance(titulo, str) or not titulo.strip():
            raise ValueError("O título deve ser preenchido.")
        self.__titulo = titulo.strip()

    def setAutor(self, autor: str) -> None:
        if not isinstance(autor, str) or not autor.strip():
            raise ValueError("O autor deve ser preenchido.")
        self.__autor = autor.strip()

    def __str__(self) -> str:
        return f"{self.__codigo} - {self.__titulo} | Autor: {self.__autor}"
