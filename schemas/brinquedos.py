from pydantic import BaseModel

class BrinquedoCreate(BaseModel):
    brinquedo_id: int
    nome: str = ""
    categoria: str = ""
    faixa_etaria_minima: int = ""
    disponível: bool = False

class BrinquedoOut(BaseModel):
    brinquedo_id: int
    nome: str = ""
    categoria: str = ""
    faixa_etaria_minima: int = ""
    disponível: bool = False

class BrinquedoAlterarDisponibilidade(BaseModel):
    nova_disponibilidade: bool
