from .carrinho import Carrinho
from .frete import calcular_frete

CUPONS = {"BEMVINDO10": 0.10, "BLACK25": 0.25}


def total(carrinho: Carrinho, uf: str) -> float:
    subtotal = carrinho.subtotal()
    desconto = CUPONS.get(carrinho.cupom or "", 0.0)
    return round(subtotal * (1 - desconto) + calcular_frete(uf, subtotal), 2)
