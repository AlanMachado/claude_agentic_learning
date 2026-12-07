from loja.pedidos import aplicar_cupom


def test_cupom_desconto():
    pedido = {"total": 100}
    assert aplicar_cupom(pedido, "DESC10")["total"] == 90
