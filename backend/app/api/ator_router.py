from fastapi import APIRouter, Depends, status
from typing import List
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services import ator_service
from app.schemas import dto
from app.core.security import get_current_user

router = APIRouter(prefix="/atores", tags=["Atores"])

@router.get("", response_model=List[dto.AtorResponse])
def listar_atores(
    mostrar_inativos: bool = False, 
    db: Session = Depends(get_db), 
    current_user: str = Depends(get_current_user)
):
    return ator_service.listar_atores(db, mostrar_inativos)

@router.post("", response_model=dto.AtorResponse, status_code=status.HTTP_201_CREATED)
def criar_ator(ator_in: dto.AtorCreate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)): 
    return ator_service.criar_ator(db, ator_in)

@router.put("/{ator_id}", response_model=dto.AtorResponse)
def atualizar_ator(ator_id: int, ator_in: dto.AtorUpdate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    return ator_service.atualizar_ator(db, ator_id, ator_in)