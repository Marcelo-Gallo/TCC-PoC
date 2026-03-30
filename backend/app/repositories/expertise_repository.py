from sqlalchemy import text
from sqlalchemy.orm import Session

def inserir_expertise(db: Session, expertise_data: dict):
    query = text("""
        INSERT INTO expertise (area_conhecimento, area_cnpq, link_lattes, pesquisador_responsavel, ator_id) 
        VALUES (:area_conhecimento, :area_cnpq, :link_lattes, :pesquisador_responsavel, :ator_id) 
        RETURNING id, area_conhecimento, area_cnpq, link_lattes, pesquisador_responsavel, ator_id, is_deleted
    """)
    result = db.execute(query, expertise_data)
    db.commit()
    return dict(result.fetchone()._mapping)

def atualizar_expertise(db: Session, expertise_id: int, dados_atualizados: dict):
    set_clause = ", ".join([f"{key} = :{key}" for key in dados_atualizados.keys()])
    query = text(f"""
        UPDATE expertise 
        SET {set_clause}
        WHERE id = :id
        RETURNING id, area_conhecimento, area_cnpq, link_lattes, pesquisador_responsavel, ator_id, is_deleted
    """)
    dados_atualizados["id"] = expertise_id
    result = db.execute(query, dados_atualizados)
    return dict(result.fetchone()._mapping) if result else None

def inativar_portfolios_vinculados(db: Session, expertise_id: int):
    query = text("""
        UPDATE portfolio_expertise 
        SET is_deleted = true 
        WHERE expertise_id = :expertise_id AND is_deleted = false
    """)
    db.execute(query, {"expertise_id": expertise_id})

def inserir_portfolio(db: Session, portfolio_data: dict):
    query = text("""
        INSERT INTO portfolio_expertise (expertise_id, tipo, titulo, ano_publicacao, link_acesso, resumo) 
        VALUES (:expertise_id, :tipo, :titulo, :ano_publicacao, :link_acesso, :resumo) 
        RETURNING id, expertise_id, tipo, titulo, ano_publicacao, link_acesso, resumo, is_deleted
    """)
    result = db.execute(query, portfolio_data)
    db.commit()
    return dict(result.fetchone()._mapping)

def atualizar_portfolio(db: Session, portfolio_id: int, dados_atualizados: dict):
    set_clause = ", ".join([f"{key} = :{key}" for key in dados_atualizados.keys()])
    query = text(f"""
        UPDATE portfolio_expertise 
        SET {set_clause}
        WHERE id = :id
        RETURNING id, expertise_id, tipo, titulo, ano_publicacao, link_acesso, resumo, is_deleted
    """)
    dados_atualizados["id"] = portfolio_id
    result = db.execute(query, dados_atualizados)
    db.commit()
    return dict(result.fetchone()._mapping) if result else None

def listar_expertises_ativas(db: Session):
    query = text("""
        SELECT e.*, 
               COALESCE(json_agg(p.*) FILTER (WHERE p.id IS NOT NULL AND p.is_deleted = FALSE), '[]') as portfolios
        FROM expertise e
        LEFT JOIN portfolio_expertise p ON e.id = p.expertise_id
        WHERE e.is_deleted = FALSE
        GROUP BY e.id
    """)
    result = db.execute(query).fetchall()
    return [dict(row._mapping) for row in result]

def listar_expertises_inativas(db: Session):
    query = text("""
        SELECT e.*, 
               COALESCE(json_agg(p.*) FILTER (WHERE p.id IS NOT NULL), '[]') as portfolios
        FROM expertise e
        LEFT JOIN portfolio_expertise p ON e.id = p.expertise_id
        WHERE e.is_deleted = TRUE
        GROUP BY e.id
    """)
    result = db.execute(query).fetchall()
    return [dict(row._mapping) for row in result]

def reativar_portfolios_vinculados(db: Session, expertise_id: int):
    query = text("""
        UPDATE portfolio_expertise 
        SET is_deleted = false 
        WHERE expertise_id = :expertise_id
    """)
    db.execute(query, {"expertise_id": expertise_id})