from sqlalchemy import text
from sqlalchemy.orm import Session

def listar_ativas(db: Session):
    query = text("""
        SELECT id, titulo, descricao, ator_id, area_cnpq, is_deleted 
        FROM demanda 
        WHERE is_deleted = false
    """)
    results = db.execute(query).fetchall()
    return [dict(row._mapping) for row in results]

def listar_inativas(db: Session):
    query = text("""
        SELECT id, titulo, descricao, ator_id, area_cnpq, is_deleted 
        FROM demanda 
        WHERE is_deleted = true
    """)
    results = db.execute(query).fetchall()
    return [dict(row._mapping) for row in results]

def buscar_por_id(db: Session, demanda_id: int):
    query = text("""
        SELECT id, titulo, descricao, ator_id, area_cnpq, is_deleted 
        FROM demanda 
        WHERE id = :id
    """)
    result = db.execute(query, {"id": demanda_id}).fetchone()
    return dict(result._mapping) if result else None

def inserir_demanda(db: Session, demanda_data: dict):
    query = text("""
        INSERT INTO demanda (titulo, descricao, ator_id, area_cnpq) 
        VALUES (:titulo, :descricao, :ator_id, :area_cnpq) 
        RETURNING id, titulo, descricao, ator_id, area_cnpq, is_deleted
    """)
    result = db.execute(query, demanda_data)
    db.commit()
    return dict(result.fetchone()._mapping)

def atualizar_demanda(db: Session, demanda_id: int, dados_atualizados: dict):
    set_clause = ", ".join([f"{key} = :{key}" for key in dados_atualizados.keys()])
    query = text(f"""
        UPDATE demanda 
        SET {set_clause}
        WHERE id = :id
        RETURNING id, titulo, descricao, ator_id, area_cnpq, is_deleted
    """)
    dados_atualizados["id"] = demanda_id
    result = db.execute(query, dados_atualizados)
    db.commit()
    return dict(result.fetchone()._mapping) if result else None