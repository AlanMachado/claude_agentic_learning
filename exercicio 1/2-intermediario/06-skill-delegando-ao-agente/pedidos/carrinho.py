from dataclasses import dataclass, field


@dataclass
class Item:
    sku: str
    preco_unitario: float
    quantidade: int


@dataclass
class Carrinho:
    itens: list[Item] = field(default_factory=list)
    cupom: str | None = None

    def adicionar(self, item: Item) -> None:
        self.itens.append(item)

    def subtotal(self) -> float:
        return sum(i.preco_unitario * i.quantidade for i in self.itens)
