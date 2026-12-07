from datetime import date

from .acervo import Acervo
from .multas import calcular_multa


def atrasados(acervo: Acervo, hoje: date):
    return [e for e in acervo.emprestimos if e.data_devolucao is None and e.vencimento < hoje]


def total_multas_em_aberto(acervo: Acervo, hoje: date) -> float:
    return sum(calcular_multa(e, hoje) for e in atrasados(acervo, hoje))
