from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repositories import expertise_repository, ator_repository
from app.schemas import dto

def criar_expertise(db: Session, expertise_data: dto.ExpertiseCreate):
    ator = ator_repository.buscar_por_id(db, expertise_data.ator_id)
    
    if not ator or ator.get("is_deleted"):
        raise HTTPException(status_code=404, detail="Ator não encontrado ou inativo.")
    
    if ator["tipo_helice"].upper() != "UNIVERSIDADE":
        raise HTTPException(
            status_code=400, 
            detail="Operação negada: Uma expertise deve estar obrigatoriamente vinculada a uma instituição acadêmica (UNIVERSIDADE)."
        )
    
    dados_insercao = expertise_data.model_dump()
    return expertise_repository.inserir_expertise(db, dados_insercao)

def atualizar_expertise(db: Session, expertise_id: int, expertise_data: dto.ExpertiseUpdate):
    dados_atualizacao = expertise_data.model_dump(exclude_unset=True)
    
    try:
        if dados_atualizacao.get("is_deleted") is True:
            expertise_repository.inativar_portfolios_vinculados(db, expertise_id)
        elif dados_atualizacao.get("is_deleted") is False:
            expertise_repository.reativar_portfolios_vinculados(db, expertise_id)
            
        expertise_atualizada = expertise_repository.atualizar_expertise(db, expertise_id, dados_atualizacao)
        
        if not expertise_atualizada:
            db.rollback()
            raise HTTPException(status_code=404, detail="Expertise não encontrada.")
            
        db.commit() 
        return expertise_atualizada
        
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail="Erro interno ao processar a atualização da expertise.")

def adicionar_portfolio(db: Session, expertise_id: int, portfolio_data: dto.PortfolioCreate):
    dados_insercao = portfolio_data.model_dump()
    dados_insercao["expertise_id"] = expertise_id 
    
    return expertise_repository.inserir_portfolio(db, dados_insercao)

def atualizar_portfolio(db: Session, portfolio_id: int, portfolio_data: dto.PortfolioUpdate):
    dados_atualizacao = portfolio_data.model_dump(exclude_unset=True)
    portfolio_atualizado = expertise_repository.atualizar_portfolio(db, portfolio_id, dados_atualizacao)
    
    if not portfolio_atualizado:
        raise HTTPException(status_code=404, detail="Item do portfólio não encontrado ou já inativo.")
        
    return portfolio_atualizado

def listar_expertises(db: Session, mostrar_inativos: bool = False):
    if mostrar_inativos:
        return expertise_repository.listar_expertises_inativas(db)
    return expertise_repository.listar_expertises_ativas(db)