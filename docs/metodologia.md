# Decisões iniciais — 09/12/2026

Estado: hipóteses metodológicas, nenhuma conclusão empírica.

- Fonte primária: [Dados Estatísticos do Transporte Aéreo](https://www.anac.gov.br/acesso-a-informacao/dados-abertos/areas-de-atuacao/voos-e-operacoes-aereas/dados-estatisticos-do-transporte-aereo/), [metadados](https://www.anac.gov.br/acesso-a-informacao/dados-abertos/areas-de-atuacao/voos-e-operacoes-aereas/dados-estatisticos-do-transporte-aereo/48-dados-estatisticos-do-transporte-aereo). Arquivo oficial identificado no índice da ANAC; conteúdo ainda não inspecionado.
- Cadastro complementar: Aeródromos Públicos da ANAC; validar URL, esquema, cobertura histórica, coordenadas e licença.
- Período candidato: 2015–2025; validar cobertura mensal e revisões. Excluir 2026 das comparações anuais completas.
- Validar se os campos de decolagens e passageiros na base representam etapas básicas; não somar etapas combinadas ou RPK para contar passageiros por trecho.
- Preservar direção; derivar grafo simples não direcionado pela soma de operações dos dois sentidos. Testar limiares anuais 1, 12, 52 e 365 operações por ligação e distribuição mensal, sem confundir frequência média com regularidade.
- Nós: aeroportos ativos no escopo, inclusive isolados após filtragem. Identificadores históricos exigem reconciliação documentada.
- Métricas: grau, intermediação não ponderada, força, componentes, caminhos no maior componente, modularidade e estabilidade Louvain. Volume não é distância.
- Comparar movimentação (embarques e desembarques por etapa) com centralidade; não tratar como passageiros únicos.
- Resiliência: comparação educacional da conectividade remanescente e experimentos aleatórios com sementes registradas; não extrapolar para operação ou reacomodação.
- Visualização: D3, posições pré-calculadas, duas experiências, controles acessíveis e responsivos.
- Pendências: licenciamento específico, validação da fonte real, confronto com agregados oficiais, testes, análise e integração.
- Limitação da sessão: download direto indisponível por falha de resolução DNS no ambiente; coleta e diagnóstico serão executados no GitHub Actions.
