from fastapi import APIRouter, HTTPException
from schemas.brinquedo import BrinquedoCreate, BrinquedoOut, BrinquedoAlterarDisponibilidade
from services.brinquedoteca_service import service

router = APIRouter(prefix="/brinquedos", tags=["brinquedos"])


@router.post("", response_model=BrinquedoOut)
def criar(payload: BrinquedoCreate):
    brinquedo = service.criar_brinquedo(
        payload.id,
        payload.nome,
        payload.categoria,
        payload.faixa_etaria_minima,
        payload.disponivel,
    )
    return BrinquedoOut(**brinquedo.__dict__)


@router.get("/{id}", response_model=BrinquedoOut)
def obter(id: int):
    brinquedo = service.obter_brinquedo(brinquedo_id)
    if not brinquedo:
        raise HTTPException(status_code=404, detail="Brinquedo não encontrado")
    return BrinquedoOut(**brinquedo.__dict__)


@router.put("/{brinquedo_id}/valor")
def alterar_disponibilidade(brinquedo_id: int, payload: BrinquedoAlterarDisponibilidade):
    alterou = service.alterar_disponibilidade_brinquedo(brinquedo_id, payload.nova_disponibilidde)
    if not alterou:
        raise HTTPException(status_code=404, detail="Brinquedo não encontrado")
    return {"alterou": True}
