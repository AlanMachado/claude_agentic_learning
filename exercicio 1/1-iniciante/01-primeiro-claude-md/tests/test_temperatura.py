import pytest

from conversor.temperatura import (
    celsius_para_fahrenheit,
    celsius_para_kelvin,
    fahrenheit_para_celsius,
)


def test_celsius_para_fahrenheit():
    assert celsius_para_fahrenheit(100) == 212


def test_fahrenheit_para_celsius():
    assert fahrenheit_para_celsius(32) == 0


def test_kelvin_abaixo_do_zero_absoluto():
    with pytest.raises(ValueError):
        celsius_para_kelvin(-300)
