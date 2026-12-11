# Conexões que permanecem — protótipo 0.1

Revisão interna, não publicada. A experiência combina a continuidade histórica das ligações (ANAC) com um exemplo estritamente fictício de conectividade de grafos. Identidade visual baseada no CSS oficial da plataforma, fundo editorial off-white, elementos gráficos azul-marinho.

## Evidência histórica

Artefato 16471866435 da [execução 7](https://github.com/rodrigoscalioni/analise-rede-aerea-brasileira/actions/runs/48679083506). Utiliza somente as contagens agregadas de ligações por número de meses observados em reports/comunidades.json e os totais de reports/exploracao.json. Não depende das partições Louvain. A soma da distribuição foi reconciliada com o total em todos os 44 cenários (2015–2025 e limiares 1, 12, 52, 365). O limiar soma os sentidos; não garante frequência mensal uniforme.

## Demonstração fictícia

Duas redes abstratas, circular com atalhos e centralizada, ambas com 24 nós e 36 ligações, sem associação a aeroportos ou dados reais. Para cada rede, 200 permutações aleatórias das ligações (semente 42), com contagem de pares conectados dividida pelo total de pares possíveis de nós originais. Exibe média e uma realização ilustrativa, com controle de quantidade de ligações indisponíveis. Não estima impactos operacionais, capacidade ou vulnerabilidades da malha real.

## Validação

Gerador Python com biblioteca padrão, HTML autônomo com SVG e JavaScript, arquivos entregues ao autor. Testes locais em Chromium com conteúdo HTML carregado na página: 44 combinações de ano/limiar, 37 posições do controle, reinício, viewport de 390 px sem transbordamento, sem erros JavaScript. Não houve teste em dispositivo físico; acesso direto a file:// foi bloqueado pelo ambiente de teste. A página foi testada via carregamento do conteúdo, não hospedagem. Código-fonte e HTML ainda não incorporados ao GitHub; nenhuma alteração na plataforma principal.

Pendências: integração dos dois protótipos, validação externa de indicadores, revisão de licenças, resolução da divergência cadastral e padronização das comunidades antes da publicação.
