from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass
class Evento:
    titulo: str
    inicio: datetime
    duracao_min: int

    @property
    def fim(self) -> datetime:
        return self.inicio + timedelta(minutes=self.duracao_min)


def conflitam(a: Evento, b: Evento) -> bool:
    return a.inicio < b.fim and b.inicio < a.fim


def proximo_horario_livre(eventos: list[Evento], a_partir_de: datetime, duracao_min: int) -> datetime:
    candidato = a_partir_de
    for ev in sorted(eventos, key=lambda e: e.inicio):
        if candidato + timedelta(minutes=duracao_min) <= ev.inicio:
            return candidato
        candidato = max(candidato, ev.fim)
    return candidato
