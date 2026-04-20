from fastapi import APIRouter, HTTPException
from schemas.pedido import PedidoCreate, PedidoAddItem, PedidoOut
from services.brinquedoteca_service import service

router = APIRouter(prefix="/brinquedoteca/emprestimos", tags=["emprestimos"])
@router.post("", response_model=EmprestimoOut)
def criar(payload: EmprestimoCreate):
    emprestimo = service.criar_emprestimo(payload.id, payload.crianca_id, payload.brinquedo_id, payload.datas, payload.status ,payload.qtd_max_brinquedos)
    if not emprestimo:
        raise HTTPException(
            status_code=404,
            detail="Crianca ou produto não encontrado"
        )

    return EmprestimoOut(
        id=emprestimo.id,
        crianca_id=emprestimo.crianca.id,
        brinquedo_id=emprestimo.brinquedo.id,
        datas=emprestimo.datas,
        status=emprestimo.status,
        brinquedos=[p.id for p in emprestimo.listaBrinquedos],
    )

@router.put("/{id_emprestimo}/itens")
def adicionar_item(id_emprestimo: int, payload: EmprestimoAddItem):
    ok = service.alterar_pedido(id_emprestimo, payload.brinquedo_id)
    if not ok:
        raise HTTPException(
            status_code=400,
            detail="Empréstimo/brinquedo inválido ou limite excedido"
        )
    return {"ok": True}

@router.post("/{id_emprestimo}/finalizar")
def finalizar(id_emprestimo: int):
    total = service.finalizar_emprestimo(id_emprestimo)
    if total is None:
        raise HTTPException(status_code=404, detail="Empréstimo não encontrado")
    return {"total": total}

@router.get("/{id_emprestimo}", response_model=PedidoOut)
def obter(id_emprestimo: int):
    emprestimo = service.obter_emprestimo(id_emprestimo)
    if not pedido:
        raise HTTPException(status_code=404, detail="Emprestimo não encontrado")
    return EmprestimoOut(
        id=emprestimo.id,
        crianca_id=emprestimo.crianca.id,
        brinquedo_id=emprestimo.brinquedo.id,
        datas=emprestimo.datas,
        status=emprestimo.status,
        brinquedos=[p.id for p in emprestimo.listaBrinquedos],
    )