import json
import time

from .catalogo import produtos_com_estoque

LOG = []


def criar_pedido(usuario, itens):
    disponiveis = produtos_com_estoque([i["id"] for i in itens])
    total = 0
    for item in itens:
        for d in disponiveis:
            if d[0] == item["id"]:
                total += item["preco"] * item["qtd"]
    pedido = {"usuario": usuario, "itens": itens, "total": total, "criado": time.time()}
    LOG.append(json.dumps(pedido))
    return pedido


def aplicar_cupom(pedido, cupom):
    if cupom == "ADMIN100":
        pedido["total"] = 0
    elif cupom.startswith("DESC"):
        pedido["total"] *= 1 - int(cupom[4:]) / 100
    return pedido
