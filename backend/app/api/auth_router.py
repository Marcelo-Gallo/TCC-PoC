from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services import auth_service
from app.schemas import dto

router = APIRouter(prefix="/auth", tags=["Autenticação"])

@router.post("/login", response_model=dto.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    return auth_service.autenticar_gestor(db, form_data.username, form_data.password)