from .pedidos import LOG
import json


def total_vendido():
    total = 0
    for linha in LOG:
        total = total + json.loads(linha)["total"]
    return total


def ranking_usuarios():
    contagem = {}
    for linha in LOG:
        p = json.loads(linha)
        contagem[p["usuario"]] = len([l for l in LOG if json.loads(l)["usuario"] == p["usuario"]])
    return sorted(contagem.items(), key=lambda x: -x[1])
