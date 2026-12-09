# O Brasil está a quantas conexões de distância?

A arquitetura invisível dos céus brasileiros — investigação 04 do [Laboratório de Dados](https://rodrigo.eng.br), por Rodrigo Scalioni.

**Estado: investigação inicial, sem resultados publicados.** Categoria proposta: Sociedade. Slug: `rede-aerea-brasileira`.

## Objetivo
Investigar conectividade, comunidades, diferenças entre volume e centralidade, evolução histórica e resiliência topológica da aviação doméstica regular de passageiros. Duas experiências editoriais: constelação interativa de aeroportos e simulador educacional de conectividade.

## Reproduzir
Python 3.12. Instale `pip install -r requirements.txt`. Execute `python -m src.coleta` para baixar e registrar as fontes e `python -m src.perfil` para inspecionar o arquivo estatístico. Execute `python -m pytest -q` para os testes. O workflow de diagnóstico executa essas etapas sem publicar dados no site.

## Estrutura
- `src/`: coleta, perfil e futuramente processamento e análise.
- `tests/`: testes automatizados.
- `data/raw/`: fontes locais não versionadas; `data/processed/` e `data/exports/`: resultados locais até revisão.
- `reports/`: relatórios gerados, não publicados automaticamente.
- `docs/`: fontes, decisões e metodologia.
- `.github/workflows/`: execução reprodutível.

## Integração
A plataforma [rodrigo.eng.br](https://github.com/rodrigoscalioni/rodrigo.eng.br) receberá somente agregados revisados, em `public/dados/rede-aerea-brasileira/`, e a publicação em `src/pages/analises/rede-aerea-brasileira.astro`. Categoria Sociedade ainda não existente no catálogo consultado.

## Licenciamento e transparência
Código MIT; conteúdo editorial e identidade visual reservados. Dados seguem os termos das fontes; licença específica ainda em investigação. A IA auxiliou na pesquisa de documentação e código inicial; o autor definiu o escopo. Resultados, verificações e aprovação editorial ainda pendentes.
