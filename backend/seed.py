from app.core.database import SessionLocal
from app.core.security import get_password_hash
from sqlalchemy import text

def seed_data():
    db = SessionLocal()
    try:
        db.execute(text("TRUNCATE TABLE portfolio_expertise, expertise, demanda, ator RESTART IDENTITY CASCADE"))
        
        senha_hash = get_password_hash("admin123")
        db.execute(
            text("""
            INSERT INTO gestor (nome, email, senha_hash) 
            VALUES (:nome, :email, :senha) 
            ON CONFLICT (email) DO NOTHING
            """),
            {"nome": "Gestor de Inovação", "email": "admin@prefeitura.gov.br", "senha": senha_hash}
        )

        res_ind = db.execute(text("INSERT INTO ator (nome, tipo_helice) VALUES ('TechMotors S.A.', 'INDUSTRIA') RETURNING id")).fetchone()
        ind_id = res_ind[0]

        res_gov = db.execute(text("INSERT INTO ator (nome, tipo_helice) VALUES ('Prefeitura de Tanabi', 'GOVERNO') RETURNING id")).fetchone()
        gov_id = res_gov[0]

        res_uni = db.execute(text("INSERT INTO ator (nome, tipo_helice) VALUES ('Universidade Estadual', 'UNIVERSIDADE') RETURNING id")).fetchone()
        uni_id = res_uni[0]

        db.execute(
            text("INSERT INTO demanda (titulo, descricao, ator_id, area_cnpq) VALUES (:tit, :desc, :ator, :area)"),
            {
                "tit": "Dissipação de calor em rotores elétricos",
                "desc": "Necessitamos de uma solução inovadora para otimizar a dissipação de calor em rotores de motores elétricos, utilizando novos materiais cerâmicos e compósitos de alta condutividade térmica.",
                "ator": ind_id,
                "area": "3.04.00.00-7"
            }
        )

        db.execute(
            text("INSERT INTO demanda (titulo, descricao, ator_id, area_cnpq) VALUES (:tit, :desc, :ator, :area)"),
            {
                "tit": "Sistema de Gestão de Tráfego Inteligente",
                "desc": "Buscamos um algoritmo de inteligência artificial ou IoT para sincronização de semáforos e otimização do fluxo de veículos em vias urbanas.",
                "ator": gov_id,
                "area": "1.03.00.00-7"
            }
        )

        res_exp1 = db.execute(
            text("INSERT INTO expertise (area_conhecimento, area_cnpq, pesquisador_responsavel, ator_id) VALUES (:area, :cnpq, :pesq, :ator) RETURNING id"),
            {"area": "Engenharia de Materiais", "cnpq": "3.03.00.00-2", "pesq": "Dr. Roberto Silva", "ator": uni_id}
        ).fetchone()
        
        db.execute(
            text("INSERT INTO portfolio_expertise (expertise_id, tipo, titulo, ano_publicacao, resumo) VALUES (:exp, :tipo, :tit, :ano, :res)"),
            {
                "exp": res_exp1[0],
                "tipo": "ARTIGO",
                "tit": "Materiais Cerâmicos em Sistemas Elétricos",
                "ano": 2023,
                "res": "Este artigo investiga o uso de compostos cerâmicos avançados e compósitos para o controle de temperatura e dissipação de calor em sistemas elétricos e rotores de alta performance."
            }
        )

        res_exp2 = db.execute(
            text("INSERT INTO expertise (area_conhecimento, area_cnpq, pesquisador_responsavel, ator_id) VALUES (:area, :cnpq, :pesq, :ator) RETURNING id"),
            {"area": "Ciência da Computação", "cnpq": "1.03.00.00-7", "pesq": "Dra. Ana Souza", "ator": uni_id}
        ).fetchone()

        db.execute(
            text("INSERT INTO portfolio_expertise (expertise_id, tipo, titulo, ano_publicacao, resumo) VALUES (:exp, :tipo, :tit, :ano, :res)"),
            {
                "exp": res_exp2[0],
                "tipo": "ARTIGO",
                "tit": "IoT aplicado à mobilidade urbana",
                "ano": 2024,
                "res": "Apresenta um modelo de sincronização semafórica baseada em redes de sensores IoT e algoritmos de aprendizado de máquina para otimizar o fluxo de tráfego."
            }
        )

        res_exp3 = db.execute(
            text("INSERT INTO expertise (area_conhecimento, area_cnpq, pesquisador_responsavel, ator_id) VALUES (:area, :cnpq, :pesq, :ator) RETURNING id"),
            {"area": "Agronomia", "cnpq": "5.01.00.00-9", "pesq": "Dr. Carlos Mendes", "ator": uni_id}
        ).fetchone()

        db.execute(
            text("INSERT INTO portfolio_expertise (expertise_id, tipo, titulo, ano_publicacao, resumo) VALUES (:exp, :tipo, :tit, :ano, :res)"),
            {
                "exp": res_exp3[0],
                "tipo": "TESE",
                "tit": "Melhoramento genético da soja",
                "ano": 2022,
                "res": "Estudo sobre a resistência da soja a pragas específicas através do cruzamento seletivo e mapeamento genético em biomas de transição."
            }
        )

        db.commit()
        print("Ecossistema populado com sucesso!")
    except Exception as e:
        db.rollback()
        print(f"Erro ao executar seed: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()