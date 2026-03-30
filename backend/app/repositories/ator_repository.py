from sqlalchemy import text
from sqlalchemy.orm import Session

def listar_ativos(db: Session):
    query = text("""
        SELECT id, nome, tipo_helice, criado_em, atualizado_em, is_deleted 
        FROM ator 
        WHERE is_deleted = false
    """)
    results = db.execute(query).fetchall()
    return [dict(row._mapping) for row in results]

def buscar_por_id(db: Session, ator_id: int):
    query = text("""
        SELECT id, nome, tipo_helice, criado_em, atualizado_em, is_deleted 
        FROM ator 
        WHERE id = :id
    """)
    result = db.execute(query, {"id": ator_id}).fetchone()
    return dict(result._mapping) if result else None

def inserir_ator(db: Session, ator_data: dict):
    query = text("""
        INSERT INTO ator (nome, tipo_helice) 
        VALUES (:nome, :tipo_helice) 
        RETURNING id, nome, tipo_helice, criado_em, atualizado_em, is_deleted
    """)
    result = db.execute(query, ator_data)
    db.commit()
    return dict(result.fetchone()._mapping)

def atualizar_ator_db(db: Session, ator_id: int, dados_atualizados: dict):
    set_clause = ", ".join([f"{key} = :{key}" for key in dados_atualizados.keys()])
    query = text(f"""
        UPDATE ator 
        SET {set_clause}, atualizado_em = CURRENT_TIMESTAMP
        WHERE id = :id
        RETURNING id, nome, tipo_helice, criado_em, atualizado_em, is_deleted
    """)
    dados_atualizados["id"] = ator_id
    result = db.execute(query, dados_atualizados)
    db.commit()
    return dict(result.fetchone()._mapping) if result else None

def listar_atores_inativos(db: Session):
    query = text("""
        SELECT id, nome, tipo_helice, criado_em, atualizado_em, is_deleted 
        FROM ator 
        WHERE is_deleted = true 
        ORDER BY nome
    """)
    result = db.execute(query).fetchall()
    return [dict(row._mapping) for row in result]

def inativar_vinculos_ator(db: Session, ator_id: int):
    query_demanda = text("""
        UPDATE demanda 
        SET is_deleted = true 
        WHERE ator_id = :ator_id AND is_deleted = false
    """)
    db.execute(query_demanda, {"ator_id": ator_id})
    
    query_expertise = text("""
        UPDATE expertise 
        SET is_deleted = true 
        WHERE ator_id = :ator_id AND is_deleted = false
    """)
    db.execute(query_expertise, {"ator_id": ator_id})

    query_portfolio = text("""
        UPDATE portfolio_expertise 
        SET is_deleted = true 
        WHERE expertise_id IN (SELECT id FROM expertise WHERE ator_id = :ator_id) 
        AND is_deleted = false
    """)
    db.execute(query_portfolio, {"ator_id": ator_id})

def reativar_vinculos_ator(db: Session, ator_id: int):
    query_demanda = text("""
        UPDATE demanda 
        SET is_deleted = false 
        WHERE ator_id = :ator_id
    """)
    db.execute(query_demanda, {"ator_id": ator_id})
    
    query_expertise = text("""
        UPDATE expertise 
        SET is_deleted = false 
        WHERE ator_id = :ator_id
    """)
    db.execute(query_expertise, {"ator_id": ator_id})

    query_portfolio = text("""
        UPDATE portfolio_expertise 
        SET is_deleted = false 
        WHERE expertise_id IN (SELECT id FROM expertise WHERE ator_id = :ator_id)
    """)
    db.execute(query_portfolio, {"ator_id": ator_id})