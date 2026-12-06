from dataclasses import dataclass, field
from datetime import date, timedelta

PRAZO_PADRAO_DIAS = 14
MULTA_POR_DIA = 1.5


@dataclass
class Livro:
    isbn: str
    titulo: str
    autor: str
    disponivel: bool = True


@dataclass
class Emprestimo:
    livro: Livro
    leitor: str
    data_saida: date
    data_devolucao: date | None = None

    @property
    def vencimento(self) -> date:
        return self.data_saida + timedelta(days=PRAZO_PADRAO_DIAS)


@dataclass
class Acervo:
    livros: dict[str, Livro] = field(default_factory=dict)
    emprestimos: list[Emprestimo] = field(default_factory=list)

    def cadastrar(self, livro: Livro) -> None:
        self.livros[livro.isbn] = livro

    def emprestar(self, isbn: str, leitor: str, hoje: date) -> Emprestimo:
        livro = self.livros[isbn]
        if not livro.disponivel:
            raise ValueError("livro indisponível")
        livro.disponivel = False
        emp = Emprestimo(livro, leitor, hoje)
        self.emprestimos.append(emp)
        return emp
