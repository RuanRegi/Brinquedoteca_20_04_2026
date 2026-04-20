from dataclasses import  dataclass

@dataclass(frozen=True)
class Crianca:
    crianca_id: int
    nome: str
    idade: int
    responsavel: str