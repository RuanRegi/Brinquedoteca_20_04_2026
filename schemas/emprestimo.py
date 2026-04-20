from pydantic import BaseModel
from typing import List

class EmprestimoCreate(BaseModel):
    id: int
    crianca_id: int
    brinquedo_id: int
    datas: int = " "
    multa: float = 2.0
    qtd_max_emprestimos: int = 2

class EmprestimoAddItem(BaseModel):
    id_emprestimo: int

class EmprestimoOut(BaseModel):
    id: int
    crianca_id: int
    brinquedo_id: int
    datas: int = " "
    status: bool
    multa: float = 0.0
    brinquedos: List[int]