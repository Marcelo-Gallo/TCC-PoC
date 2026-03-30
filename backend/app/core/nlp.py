import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import RSLPStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('stopwords', quiet=True)
nltk.download('rslp', quiet=True)

stop_words_pt = set(stopwords.words('portuguese'))
stemmer = RSLPStemmer()

def limpar_texto(texto: str) -> str:
    if not texto:
        return ""
    
    texto = texto.lower()
    texto = re.sub(r'[^\w\s]', '', texto)
    
    palavras = texto.split()
    palavras_limpas = [stemmer.stem(p) for p in palavras if p not in stop_words_pt]
    
    return " ".join(palavras_limpas)

def vetorizar_textos(corpus: list) -> any:
    vectorizer = TfidfVectorizer()
    matriz_tfidf = vectorizer.fit_transform(corpus)
    return matriz_tfidf

def calcular_similaridade(matriz_tfidf, acervo: list) -> list:
    vetor_demanda = matriz_tfidf[0]
    vetores_portfolios = matriz_tfidf[1:]
    
    similaridades = cosine_similarity(vetor_demanda, vetores_portfolios).flatten()
    
    resultados = []
    for i, score in enumerate(similaridades):
        if score > 0:
            item_acervo = acervo[i]
            resultados.append({
                "expertise_id": item_acervo["expertise_id"],
                "pesquisador_responsavel": item_acervo["pesquisador_responsavel"],
                "area_conhecimento": item_acervo["area_conhecimento"],
                "link_lattes": item_acervo.get("link_lattes"),
                "score": round(float(score), 4)
            })
            
    resultados.sort(key=lambda x: x["score"], reverse=True)
    return resultados