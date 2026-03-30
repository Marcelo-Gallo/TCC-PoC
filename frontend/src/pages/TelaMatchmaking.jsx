import React, { useState, useEffect } from 'react';
import api from '../services/api';

const TelaMatchmaking = () => {
  const [demandas, setDemandas] = useState([]);
  const [demandaSelecionada, setDemandaSelecionada] = useState('');
  const [resultados, setResultados] = useState([]);
  const [carregando, setCarregando] = useState(false);
  const [mensagem, setMensagem] = useState('');

  useEffect(() => {
    carregarDemandas();
  }, []);

  const carregarDemandas = async () => {
    try {
      const response = await api.get('/demandas');
      setDemandas(response.data);
    } catch (error) {
      setMensagem('Erro ao carregar as demandas disponíveis.');
    }
  };

  const gerarRanking = async (e) => {
    e.preventDefault();
    if (!demandaSelecionada) {
      setMensagem('Por favor, selecione uma demanda para análise.');
      return;
    }

    setCarregando(true);
    setMensagem('');
    setResultados([]);

    try {
      const response = await api.get(`/demandas/${demandaSelecionada}/matchmaking`);
      setResultados(response.data);
      
      if (response.data.length === 0) {
        setMensagem('Nenhum investigador compatível encontrado para esta demanda.');
      }
    } catch (error) {
      setMensagem(error.response?.data?.detail || 'Erro ao processar o algoritmo de similaridade.');
    } finally {
      setCarregando(false);
    }
  };

  return (
    <div style={{ padding: '20px', fontFamily: 'sans-serif', maxWidth: '1000px', margin: '0 auto' }}>
      <h2>Motor de NLP - Corretagem Digital de Inovação</h2>
      
      {mensagem && <div style={{ padding: '10px', backgroundColor: '#e2e3e5', marginBottom: '15px' }}>{mensagem}</div>}

      <form onSubmit={gerarRanking} style={{ display: 'flex', gap: '15px', marginBottom: '30px', alignItems: 'flex-end' }}>
        <div style={{ flex: 1 }}>
          <label style={{ display: 'block', marginBottom: '5px' }}>Selecione o Problema / Demanda:</label>
          <select 
            value={demandaSelecionada} 
            onChange={(e) => setDemandaSelecionada(e.target.value)}
            required
            style={{ width: '100%', padding: '10px', boxSizing: 'border-box', fontSize: '16px' }}
          >
            <option value="" disabled>Escolha uma demanda na base de dados...</option>
            {demandas.map(demanda => (
              <option key={demanda.id} value={demanda.id}>
                #{demanda.id} - {demanda.titulo} ({demanda.area_cnpq})
              </option>
            ))}
          </select>
        </div>
        <button 
          type="submit" 
          disabled={carregando}
          style={{ 
            padding: '10px 20px', 
            backgroundColor: carregando ? '#6c757d' : '#0056b3', 
            color: 'white', 
            border: 'none', 
            cursor: carregando ? 'not-allowed' : 'pointer',
            fontSize: '16px',
            fontWeight: 'bold'
          }}
        >
          {carregando ? 'A processar matriz TF-IDF...' : 'Executar Matchmaking'}
        </button>
      </form>

      {resultados.length > 0 && (
        <div>
          <h3 style={{ borderBottom: '2px solid #0056b3', paddingBottom: '10px' }}>Ranking de Compatibilidade</h3>
          <table style={{ width: '100%', borderCollapse: 'collapse', marginTop: '10px', boxShadow: '0 0 10px rgba(0,0,0,0.1)' }}>
            <thead>
              <tr style={{ backgroundColor: '#0056b3', color: 'white', textAlign: 'left' }}>
                <th style={{ padding: '12px' }}>Posição</th>
                <th style={{ padding: '12px' }}>Investigador Responsável</th>
                <th style={{ padding: '12px' }}>Área de Especialização</th>
                <th style={{ padding: '12px', textAlign: 'center' }}>Score de Similaridade</th>
                <th style={{ padding: '12px', textAlign: 'center' }}>Currículo Lattes</th>
                <th style={{ padding: '12px', textAlign: 'center' }}>Ações</th>
              </tr>
            </thead>
            <tbody>
              {resultados.map((resultado, index) => (
                <tr key={index} style={{ backgroundColor: index % 2 === 0 ? '#f8f9fa' : 'white' }}>
                  <td style={{ padding: '12px', fontWeight: 'bold', color: '#0056b3' }}>{index + 1}º</td>
                  <td style={{ padding: '12px' }}>{resultado.pesquisador_responsavel}</td>
                  <td style={{ padding: '12px' }}>{resultado.area_conhecimento}</td>
                  <td style={{ padding: '12px', textAlign: 'center' }}>
                    <span style={{ 
                      padding: '5px 10px', 
                      backgroundColor: resultado.score > 0.5 ? '#d4edda' : '#fff3cd',
                      color: resultado.score > 0.5 ? '#155724' : '#856404',
                      borderRadius: '20px',
                      fontWeight: 'bold'
                    }}>
                      {(resultado.score * 100).toFixed(2)}%
                    </span>
                  </td>
                  <td style={{ padding: '12px', textAlign: 'center' }}>
                    {resultado.link_lattes ? (
                      <a href={resultado.link_lattes} target="_blank" rel="noopener noreferrer" style={{ color: '#0056b3', textDecoration: 'none', fontWeight: 'bold' }}>
                        Ver Lattes
                      </a>
                    ) : (
                      <span style={{ color: '#6c757d' }}>N/A</span>
                    )}
                  </td>
                  <td style={{ padding: '12px', textAlign: 'center' }}>
                    <a 
                      href="/expertises" 
                      style={{ 
                        padding: '5px 10px', 
                        backgroundColor: '#17a2b8', 
                        color: 'white', 
                        textDecoration: 'none', 
                        borderRadius: '3px', 
                        fontSize: '14px',
                        fontWeight: 'bold'
                      }}
                    >
                      Ver Portfólio
                    </a>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
};

export default TelaMatchmaking;