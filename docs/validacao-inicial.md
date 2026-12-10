# Validação inicial — 10/12/2026

Execução [4](https://github.com/rodrigoscalioni/analise-rede-aerea-brasileira/actions/runs/48667405222), commit 01f650472f0887beaa1acdf718ed74541f4eda80. Os 16 testes passaram; coleta reaproveitou os CSVs íntegros do cache. Hash SHA-256 da fonte estatística: c35c9549e84fe23636e345762a85b17e2a270c2f821577a251d0f9009a1b1d23.

Agregado mensal inspecionado localmente a partir do artefato 16464738408: 98.893 linhas, sem duplicação da chave ano/mês/origem/destino; 7.790.252 decolagens e 904.305.749 passageiros pagos por etapa, reconciliados com o relatório. Os 132 meses estão presentes.

2025: 98.502.124 passageiros pagos por etapa após filtros, 766.786 decolagens. O [Ministério de Portos e Aeroportos](https://www.gov.br/portos-e-aeroportos/pt-br/assuntos/noticias/2026/01/aviacao-civil-registra-recordes-historicos-em-2025-e-consolida-bases-para-novo-ciclo-de-crescimento-em-2026/) divulgou 101,2 milhões de passageiros no mercado doméstico em 2025. Não são necessariamente indicadores equivalentes: verificar etapas básicas/combinadas, escopo regular, dados revisados e exclusões. Diferença ainda não explicada; não usar essa comparação como validação concluída.

Sensibilidade exploratória: soma das decolagens dos dois sentidos de cada par anual; todos os nós observados são preservados inclusive após filtros. Limites 1, 12, 52 e 365 não garantem distribuição temporal uniforme. Em 2025, 154 aeroportos observados e 565 ligações sem restrição, 453 com mínimo 12, 423 com mínimo 52, 284 com mínimo 365. Não confundir conectividade anual com itinerários comercialmente disponíveis ou capacidade operacional.

A exploração ainda não contempla reconciliação histórica de identificadores, comunidades ou revisão das licenças específicas. Não publicar como resultado definitivo.
