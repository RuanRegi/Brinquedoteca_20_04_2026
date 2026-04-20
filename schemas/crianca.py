from pydantic import BaseModel

class CriancaCreate(BaseModel):
    crianca_id: int
    nome: str = ""
    idade: int = ""
    responsável: str = ""
    
class CriancaOut(BaseModel):
    crianca_id: int
    nome: str = ""
    idade: int = ""
    responsável: str = ""
    