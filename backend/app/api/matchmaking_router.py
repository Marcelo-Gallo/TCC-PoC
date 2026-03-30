from fastapi import APIRouter, Depends
from typing import List
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services import matchmaking_service
from app.schemas import dto
from app.core.security import get_current_user

router = APIRouter(tags=["Matchmaking"])

@router.get("/demandas/{demanda_id}/matchmaking", response_model=List[dto.MatchmakingResult])
def gerar_matchmaking(demanda_id: int, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    return matchmaking_service.gerar_ranking(db, demanda_id)