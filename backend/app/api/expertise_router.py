from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services import expertise_service
from app.schemas import dto
from typing import List
from app.core.security import get_current_user 

router = APIRouter(prefix="/expertises", tags=["Expertises"])

@router.post("", response_model=dto.ExpertiseResponse, status_code=status.HTTP_201_CREATED)
def criar_expertise(expertise_in: dto.ExpertiseCreate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    return expertise_service.criar_expertise(db, expertise_in)

@router.put("/{expertise_id}", response_model=dto.ExpertiseResponse)
def atualizar_expertise(expertise_id: int, expertise_in: dto.ExpertiseUpdate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    return expertise_service.atualizar_expertise(db, expertise_id, expertise_in)

@router.post("/{expertise_id}/portfolios", response_model=dto.PortfolioResponse, status_code=status.HTTP_201_CREATED)
def adicionar_portfolio(expertise_id: int, portfolio_in: dto.PortfolioCreate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    return expertise_service.adicionar_portfolio(db, expertise_id, portfolio_in)

@router.put("/portfolios/{portfolio_id}", response_model=dto.PortfolioResponse)
def atualizar_portfolio(portfolio_id: int, portfolio_in: dto.PortfolioUpdate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    return expertise_service.atualizar_portfolio(db, portfolio_id, portfolio_in)

@router.get("", response_model=List[dto.ExpertiseResponse])
def listar_expertises(mostrar_inativos: bool = False, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    return expertise_service.listar_expertises(db, mostrar_inativos)