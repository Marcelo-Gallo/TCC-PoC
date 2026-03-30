from sqlalchemy import text
from sqlalchemy.orm import Session

def buscar_por_email(db: Session, email: str):
    query = text("""
        SELECT id, nome, email, senha_hash, is_deleted 
        FROM gestor 
        WHERE email = :email AND is_deleted = false
    """)
    result = db.execute(query, {"email": email}).fetchone()
    return dict(result._mapping) if result else None

def criar_gestor(db: Session, gestor_data: dict):
    query = text("""
        INSERT INTO gestor (nome, email, senha_hash) 
        VALUES (:nome, :email, :senha_hash) 
        RETURNING id, nome, email, senha_hash, is_deleted
    """)
    result = db.execute(query, gestor_data)
    db.commit()
    return dict(result.fetchone()._mapping)