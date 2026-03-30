from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repositories import matchmaking_repository
from app.core import nlp

def gerar_ranking(db: Session, demanda_id: int):
    demanda = matchmaking_repository.buscar_textos_demanda(db, demanda_id)
    if not demanda:
        raise HTTPException(status_code=404, detail="Demanda não encontrada ou inativa.")
        
    texto_demanda = f"{demanda['titulo']} {demanda['descricao']} {demanda['area_cnpq']}"
    
    acervo_bruto = matchmaking_repository.buscar_expertises_portfolios(db)
    if not acervo_bruto:
        raise HTTPException(status_code=404, detail="Nenhum portfólio ativo encontrado no ecossistema.")
        
    pesquisadores_agrupados = {}
    
    for item in acervo_bruto:
        exp_id = item["expertise_id"]

        texto_item = f"{item['area_conhecimento']} {item['portfolio_titulo']} {item['resumo']}"
        
        if exp_id not in pesquisadores_agrupados:
            pesquisadores_agrupados[exp_id] = dict(item) 
    
            pesquisadores_agrupados[exp_id]["texto_unificado"] = texto_item
        else:
            pesquisadores_agrupados[exp_id]["texto_unificado"] += f" {texto_item}"
            
    acervo_processado = list(pesquisadores_agrupados.values())
    textos_portfolios = [pesquisador["texto_unificado"] for pesquisador in acervo_processado]
    texto_demanda_limpo = nlp.limpar_texto(texto_demanda)
    textos_portfolios_limpos = [nlp.limpar_texto(texto) for texto in textos_portfolios]
    
    corpus = [texto_demanda_limpo] + textos_portfolios_limpos
    matriz_tfidf = nlp.vetorizar_textos(corpus)
    ranking_bruto = nlp.calcular_similaridade(matriz_tfidf, acervo_processado)
    ranking_final = sorted(ranking_bruto, key=lambda x: x["score"], reverse=True)
    return ranking_final