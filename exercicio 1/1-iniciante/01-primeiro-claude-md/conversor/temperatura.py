"""Conversões de temperatura."""


def celsius_para_fahrenheit(valor):
    return valor * 9 / 5 + 32


def fahrenheit_para_celsius(valor):
    return (valor - 32) * 5 / 9


def celsius_para_kelvin(valor):
    if valor < -273.15:
        raise ValueError("abaixo do zero absoluto")
    return valor + 273.15
