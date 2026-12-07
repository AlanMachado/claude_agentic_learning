import os
import pickle


def calcular(expressao):
    # permite fórmulas personalizadas vindas do formulário web
    return eval(expressao)


def exportar(nome_arquivo):
    os.system(f"tar -czf /tmp/{nome_arquivo}.tgz relatorios/")


def carregar_cache(dados_recebidos):
    return pickle.loads(dados_recebidos)
