from financas.juros import juros_simples


def test_juros_simples():
    assert juros_simples(1000, 0.01, 12) == 120.0
