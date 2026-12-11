# Protótipo da constelação — revisão interna

Fonte: [execução 7](https://github.com/rodrigoscalioni/analise-rede-aerea-brasileira/actions/runs/48679083506), artefato 16471866435. Execução integral bem-sucedida. Em 2025, 154 códigos históricos, 150 correspondências únicas no cadastro, 4 ausências, nenhuma ambiguidade e 154 regiões históricas classificadas. Os 150 cruzamentos únicos sinalizaram divergência de UF; investigar a representação do campo no cadastro antes de atribuir conflito real. Nenhum código apresentou mais de uma UF histórica durante o período.

Cenário de referência da execução 7, 2025 e mínimo 52 operações: ARI entre comunidades e regiões 0,34208 (147 aeroportos comparáveis). Uma comunidade tem 28 aeroportos, todos do Norte. Resultado condicionado à partição de referência.

Protótipo HTML autônomo gerado localmente com os dados agregados do artefato; entregue ao autor junto com código-fonte em ZIP, ainda não integrado ao repositório da plataforma. SVG, filtros anuais 2015–2025, quatro limiares, cores por região ou comunidade, seleção, zoom e deslocamento. Layout de forças com NetworkX, semente 42, pesos logarítmicos por operações, posições fixas dentro do ano. Tamanho dos nós proporcional à raiz quadrada da movimentação relativa do cenário.

Durante reprodução local, detectou-se diferença em algumas partições apesar da semente fixa. O protótipo recalcula Louvain com nós e arestas ordenados, PYTHONHASHSEED=0 e NetworkX 3.6.1. Para 2025/52, a nova partição produziu 5 grupos, modularidade 0,138 e ARI médio 0,470 (arredondados), não os 4 grupos da execução anterior. Não combinar métricas de partições distintas. Fixar ordem, ambiente e hash, exportar atribuições de comunidade no pipeline e revisar resultados regionais antes da publicação.

Testes locais em Chromium: 44 combinações ano/limiar, contagens reconciliadas com a exploração, troca de cor, seleção, limpeza e zoom, sem erro JavaScript; viewport móvel de 390 px sem transbordamento horizontal. Não equivale a teste em dispositivo físico. HTML e dados de revisão interna não foram publicados no GitHub Pages; a licença específica e a comparação externa seguem pendentes.

Próxima etapa: estabilizar partições e cadastro, incorporar código do protótipo no repositório, revisar legibilidade, acessibilidade e narrativa. Não disponibilizar resultados como definitivos antes da revisão.
