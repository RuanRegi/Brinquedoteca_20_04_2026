from fastapi import APIRouter, HTTPException
from schemas.crianca import CriancaCreate, CriancaOut
from services.brinquedoteca_service import service

router = APIRouter(prefix="/crianças", tags=["crianças"])

@router.post("", response_model=CriancaOut)
def criar(payload: CriancaCreate):
    try:
        crianca = service.criar_crianca(payload.crianca_id, payload.nome, payload.idade, payload.reponsavel)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return CriancaOut(id=crianca.crianca_id, nome=crianca.nome, idade= crianca.idade, responsavel= crianca.responsavel)

@router.get("/{crianca_id}", response_model=CriancaOut)
def obter(id: int):
    crianca = service.obter_crianca(crianca_id)
    if not crianca:
        raise HTTPException(
            status_code=404, 
            detail="Criança não encontrada"
            )
    return ClienteOut(id=crianca.crianca_id, nome=crianca.nome, idade= crianca.idade, responsavel= crianca.responsavel)