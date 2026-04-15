from dataclasses import dataclass

@dataclass
class Candidato:
    nome: str
    partido: str
    numero: int

@dataclass
class Eleitor:
    titulo_eleitor: str
    votou: bool