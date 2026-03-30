from fastapi import APIRouter, Depends, status
from typing import List
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services import demanda_service
from app.schemas import dto
from app.core.security import get_current_user

router = APIRouter(prefix="/demandas", tags=["Demandas"])

@router.get("", response_model=List[dto.DemandaResponse])
def listar_demandas(mostrar_inativos: bool = False, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    return demanda_service.listar_demandas(db, mostrar_inativos)

@router.post("", response_model=dto.DemandaResponse, status_code=status.HTTP_201_CREATED)
def criar_demanda(demanda_in: dto.DemandaCreate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    return demanda_service.criar_demanda(db, demanda_in)

@router.put("/{demanda_id}", response_model=dto.DemandaResponse)
def atualizar_demanda(demanda_id: int, demanda_in: dto.DemandaUpdate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    return demanda_service.atualizar_demanda(db, demanda_id, demanda_in)