from dataclasses import  dataclass

@dataclass(frozen=True)
class Brinquedo:
    brinquedo_id: int
    nome: str
    categoria: str
    faixa_etaria_minima: int
    disponivel: bool = True