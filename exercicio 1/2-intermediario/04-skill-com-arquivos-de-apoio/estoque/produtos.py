from dataclasses import dataclass


@dataclass
class Produto:
    sku: str
    nome: str
    preco: float
    quantidade: int = 0


class Estoque:
    def __init__(self):
        self._itens: dict[str, Produto] = {}

    def adicionar(self, produto: Produto) -> None:
        if produto.sku in self._itens:
            self._itens[produto.sku].quantidade += produto.quantidade
        else:
            self._itens[produto.sku] = produto

    def retirar(self, sku: str, qtd: int) -> Produto:
        p = self._itens[sku]
        if qtd > p.quantidade:
            raise ValueError("quantidade insuficiente")
        p.quantidade -= qtd
        return p

    def valor_total(self) -> float:
        return sum(p.preco * p.quantidade for p in self._itens.values())

    def abaixo_do_minimo(self, minimo: int = 5) -> list[Produto]:
        return [p for p in self._itens.values() if p.quantidade < minimo]
