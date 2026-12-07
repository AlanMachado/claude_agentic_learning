from datetime import date

from .acervo import MULTA_POR_DIA, Emprestimo


def calcular_multa(emp: Emprestimo, hoje: date) -> float:
    fim = emp.data_devolucao or hoje
    atraso = (fim - emp.vencimento).days
    return max(atraso, 0) * MULTA_POR_DIA


def devolver(emp: Emprestimo, hoje: date) -> float:
    emp.data_devolucao = hoje
    emp.livro.disponivel = True
    return calcular_multa(emp, hoje)
