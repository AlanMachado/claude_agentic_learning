from .produtos import Produto

DESCONTO_MAXIMO = 0.30


def aplicar_desconto(produto: Produto, percentual: float) -> float:
    if not 0 <= percentual <= DESCONTO_MAXIMO:
        raise ValueError("desconto fora do permitido")
    return round(produto.preco * (1 - percentual), 2)


def reajustar(produtos: list[Produto], indice: float) -> None:
    for p in produtos:
        p.preco = round(p.preco * (1 + indice), 2)
