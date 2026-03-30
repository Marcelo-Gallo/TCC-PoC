from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.repositories import gestor_repository
from app.core import security

def autenticar_gestor(db: Session, email: str, senha: str):
    gestor = gestor_repository.buscar_por_email(db, email)
    
    if not gestor:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciais inválidas",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    if not security.verify_password(senha, gestor["senha_hash"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciais inválidas",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    token_jwt = security.create_access_token(data={"sub": gestor["email"]})
    
    return {"access_token": token_jwt, "token_type": "bearer"}