from sqlalchemy import text
from sqlalchemy.orm import Session

def buscar_textos_demanda(db: Session, demanda_id: int):
    query = text("""
        SELECT titulo, descricao, area_cnpq 
        FROM demanda 
        WHERE id = :id AND is_deleted = false
    """)
    result = db.execute(query, {"id": demanda_id}).fetchone()
    return dict(result._mapping) if result else None

def buscar_expertises_portfolios(db: Session):
    query = text("""
        SELECT 
            e.id AS expertise_id, 
            e.pesquisador_responsavel, 
            e.area_conhecimento, 
            e.link_lattes,
            p.titulo AS portfolio_titulo, 
            p.resumo 
        FROM expertise e 
        JOIN portfolio_expertise p ON e.id = p.expertise_id 
        WHERE e.is_deleted = false AND p.is_deleted = false
    """)
    results = db.execute(query).fetchall()
    return [dict(row._mapping) for row in results]