FRETE_GRATIS_ACIMA_DE = 200.0
TABELA_UF = {"SP": 15.0, "RJ": 18.0, "MG": 20.0}
FRETE_PADRAO = 35.0


def calcular_frete(uf: str, subtotal: float) -> float:
    if subtotal >= FRETE_GRATIS_ACIMA_DE:
        return 0.0
    return TABELA_UF.get(uf, FRETE_PADRAO)
