from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repositories import demanda_repository, ator_repository
from app.schemas import dto

def listar_demandas(db: Session, mostrar_inativos: bool = False):
    if mostrar_inativos:
        return demanda_repository.listar_inativas(db)
    return demanda_repository.listar_ativas(db)

def buscar_demanda_por_id(db: Session, demanda_id: int):
    demanda = demanda_repository.buscar_por_id(db, demanda_id)
    if not demanda:
        raise HTTPException(status_code=404, detail="Demanda não encontrada ou inativa.")
    return demanda

def criar_demanda(db: Session, demanda_data: dto.DemandaCreate):
    ator = ator_repository.buscar_por_id(db, demanda_data.ator_id)
    if not ator or ator.get("is_deleted"):
        raise HTTPException(status_code=400, detail="Ator vinculado não encontrado ou inativo.")
    
    dados_insercao = demanda_data.model_dump()
    return demanda_repository.inserir_demanda(db, dados_insercao)

def atualizar_demanda(db: Session, demanda_id: int, demanda_data: dto.DemandaUpdate):
    demanda_existente = demanda_repository.buscar_por_id(db, demanda_id)
    if not demanda_existente:
        raise HTTPException(status_code=404, detail="Demanda não encontrada ou já inativa.")
        
    dados_atualizacao = demanda_data.model_dump(exclude_unset=True)
    return demanda_repository.atualizar_demanda(db, demanda_id, dados_atualizacao)