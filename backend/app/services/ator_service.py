from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repositories import ator_repository
from app.schemas import dto

TIPOS_HELICE_VALIDOS = ["GOVERNO", "INDUSTRIA", "UNIVERSIDADE"]

def listar_atores(db: Session, mostrar_inativos: bool = False):
    if mostrar_inativos:
        return ator_repository.listar_atores_inativos(db)
    return ator_repository.listar_ativos(db)

def buscar_ator_por_id(db: Session, ator_id: int):
    ator = ator_repository.buscar_por_id(db, ator_id)
    if not ator:
        raise HTTPException(status_code=404, detail="Ator não encontrado ou inativo.")
    return ator

def criar_ator(db: Session, ator_data: dto.AtorCreate):
    tipo_helice = ator_data.tipo_helice.upper()
    if tipo_helice not in TIPOS_HELICE_VALIDOS:
        raise HTTPException(
            status_code=400, 
            detail=f"Tipo de hélice inválido. Valores permitidos: {', '.join(TIPOS_HELICE_VALIDOS)}"
        )
    
    dados_insercao = ator_data.model_dump()
    dados_insercao["tipo_helice"] = tipo_helice
    
    return ator_repository.inserir_ator(db, dados_insercao)

def atualizar_ator(db: Session, ator_id: int, ator_data: dto.AtorUpdate):
    dados_atualizacao = ator_data.model_dump(exclude_unset=True)
    
    try:
        if dados_atualizacao.get("is_deleted") is True:
            ator_repository.inativar_vinculos_ator(db, ator_id)
        elif dados_atualizacao.get("is_deleted") is False:
            ator_repository.reativar_vinculos_ator(db, ator_id)
            
        ator_atualizado = ator_repository.atualizar_ator_db(db, ator_id, dados_atualizacao)
        
        if not ator_atualizado:
            db.rollback()
            raise HTTPException(status_code=404, detail="Ator não encontrado.")
            
        db.commit()
        return ator_atualizado
        
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail="Erro interno ao atualizar o ator.")