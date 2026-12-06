import requests
from pydantic import BaseModel

CRM_URL = "https://crm.exemplo.com/api"


class Cliente(BaseModel):
    id: int
    nome: str
    email: str


def buscar_cliente(cid: int) -> Cliente:
    resp = requests.get(f"{CRM_URL}/clientes/{cid}", timeout=5)
    resp.raise_for_status()
    return Cliente(**resp.json())
