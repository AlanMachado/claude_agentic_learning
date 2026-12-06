import pandas as pd
import yaml
from dateutil import parser


def carregar_config(caminho: str) -> dict:
    with open(caminho) as f:
        return yaml.safe_load(f)


def vendas_por_dia(registros: list[dict]):
    df = pd.DataFrame(registros)
    df["dia"] = df["data"].map(lambda d: parser.parse(d).date())
    return df.groupby("dia")["valor"].sum()
