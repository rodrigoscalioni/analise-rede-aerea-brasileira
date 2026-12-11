# Revisão editorial — referência da execução 8

[Execução 8](https://github.com/rodrigoscalioni/analise-rede-aerea-brasileira/actions/runs/48695980951), commit 60ec10497e5df6ab79b63e1e796a8bbc2b118ced, artefato 16479197321: 27 testes aprovados. Em 2025, 150 correspondências cadastrais únicas, quatro códigos ausentes no cadastro atual, nenhuma divergência de UF após normalização, 154 regiões históricas identificadas. Nenhuma fusão automática. Não declarar identidade física de códigos distintos sem documentação.

A partição canônica substitui os resultados de comunidade da execução 6/7. Em 2025/52: 147 aeroportos agrupados, tamanhos 37, 35, 33, 23, 19, modularidade 0,138157, ARI médio 0,469612, ARI com regiões 0,454013. A classificação de referência varia entre sementes (3–5 comunidades). Não afirmar uma comunidade exclusivamente nortista nesse cenário: a partição atual tem um grupo com 33 aeroportos do Norte e dois de outras regiões. Regiões e comunidades não são equivalentes.

Protótipos locais regenerados a partir da execução 8. Conferência das 44 combinações: quantidade de comunidades, modularidade e ARI médio coincidem com o relatório dentro de tolerância numérica. Prévia editorial HTML autônoma integra as duas experiências preservando suas interações e identidade. Teste Chromium por set_content: 390 e 1280 px sem transbordamento, troca de ano/limiar, cor regional, controle fictício sem erros JS. Navegação file:// bloqueada no ambiente; não houve teste em hospedagem ou dispositivo físico. A prévia permanece local, não versionada na plataforma.

## Narrativa

Título: O Brasil está a quantas conexões de distância?
Subtítulo: A arquitetura invisível dos céus brasileiros.

1. Mais movimento não significa mais ligações. 2019/2025: 91,3/98,5 milhões de passageiros pagos somados no recorte, 633/565 ligações observadas, 412/423 com mínimo de 52 operações.
2. Uma constelação, não um mapa. Posições topológicas, agrupamentos exploratórios; filtros anuais e frequência. A partição não é uma divisão territorial definitiva.
3. O tempo também faz parte da rede. Continuidade entre ligações com 52 operações: 288/412 (2019), 75/388 (2020), 348/423 (2025).
4. Demonstração didática de conectividade exclusivamente com grafos fictícios.
5. Conclusão: volume, número de ligações e continuidade são dimensões distintas; a interpretação depende do limiar. Metodologia, limitações, referências e transparência de IA.

## Governança

Fontes: [metadados estatísticos ANAC](https://www.anac.gov.br/acesso-a-informacao/dados-abertos/areas-de-atuacao/voos-e-operacoes-aereas/dados-estatisticos-do-transporte-aereo/48-dados-estatisticos-do-transporte-aereo), [cadastro V2](https://www.anac.gov.br/acesso-a-informacao/dados-abertos/areas-de-atuacao/aerodromos/lista-de-aerodromos-publicos-v2), [política de dados abertos ANAC](https://www.anac.gov.br/acesso-a-informacao/dados-abertos/dados-abertos/), [Decreto 8.777/2016](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8777.htm), [Lei 14.129/2021](https://planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14129.htm). A política de dados abertos apoia a reutilização com atribuição; não foi localizada licença específica nos metadados consultados. Não aplicar MIT aos dados, não republicar CSV bruto e não reproduzir conteúdo editorial de terceiros. Não houve identificação de restrição específica nessas páginas; isso não equivale a parecer jurídico.

Comparação externa: Ministério de Portos e Aeroportos divulga 101,2 milhões no mercado doméstico em 2025. O recorte próprio de 98.502.124 tem filtros adicionais; diferenças de etapas, passageiros gratuitos, tipo de voo e revisões devem ser investigadas, não assumidas como explicação comprovada. Metadados descrevem decolagens como etapa básica e passageiros pagos na seção de etapas combinadas; o arquivo não possui dimensão explícita de etapa. Portanto, denominar o indicador soma de passageiros pagos nos registros selecionados, não afirmar equivalência exata a passageiros por etapa básica. Módulo auditoria_escopo discrimina os totais por filtros, aguarda execução. Validação externa e integração final ainda pendentes.
