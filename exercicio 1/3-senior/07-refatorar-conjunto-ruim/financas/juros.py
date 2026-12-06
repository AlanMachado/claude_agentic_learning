def juros_simples(capital: float, taxa: float, meses: int) -> float:
    return round(capital * taxa * meses, 2)


def juros_compostos(capital: float, taxa: float, meses: int) -> float:
    return round(capital * ((1 + taxa) ** meses - 1), 2)


def parcela_price(capital: float, taxa: float, meses: int) -> float:
    if meses <= 0:
        raise ValueError("número de meses deve ser positivo")
    if taxa == 0:
        return round(capital / meses, 2)
    fator = (1 + taxa) ** meses
    return round(capital * taxa * fator / (fator - 1), 2)
