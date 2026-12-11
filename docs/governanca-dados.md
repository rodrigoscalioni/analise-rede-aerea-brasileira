# Governança, acesso e reutilização de dados

Verificação documental: 09/12/2026.

## Fontes autorizadas para pesquisa inicial

- [Dados Estatísticos do Transporte Aéreo — ANAC](https://www.anac.gov.br/acesso-a-informacao/dados-abertos/areas-de-atuacao/voos-e-operacoes-aereas/dados-estatisticos-do-transporte-aereo/). A agência declara nos [metadados](https://www.anac.gov.br/acesso-a-informacao/dados-abertos/areas-de-atuacao/voos-e-operacoes-aereas/dados-estatisticos-do-transporte-aereo/48-dados-estatisticos-do-transporte-aereo) que disponibiliza a série histórica para consulta pública e pesquisa.
- [Lista de Aeródromos Públicos V2 — ANAC](https://www.anac.gov.br/acesso-a-informacao/dados-abertos/areas-de-atuacao/aerodromos/lista-de-aerodromos-publicos-v2). Conjunto publicado no catálogo oficial de dados abertos. A versão anterior está descontinuada e não deve ser adotada como cadastro corrente.
- Base normativa: [Decreto 8.777/2016, arts. 2º, 3º e 4º, com redação vigente](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8777.htm). Reutilização de dados abertos e atribuição da fonte; observar condições específicas de direitos de terceiros.

## Regras obrigatórias

1. Usar somente fontes intencionalmente abertas ao público e com termos de reutilização compatíveis; não contornar autenticação, bloqueios, limites de acesso ou outros controles.
2. Preferir downloads oficiais, respeitar limites de requisições e evitar downloads repetidos desnecessários.
3. Não coletar nem publicar dados pessoais de passageiros, informações sigilosas ou registros operacionais não públicos. Limitar os campos aos necessários à investigação.
4. Creditar ANAC e demais fontes em cada conjunto de resultados e na publicação. Registrar URL oficial, data de extração, versão, hash e condições de uso.
5. Licença MIT aplica-se apenas ao código próprio, não aos dados de terceiros. Não atribuir licença Creative Commons específica sem evidência documental.
6. Publicar somente agregados necessários, após revisão de privacidade, direitos de terceiros e condições de reutilização. Cenários de resiliência serão educacionais, históricos e agregados, sem recomendações de interrupção de infraestrutura.
7. Bloquear integração e publicação de qualquer fonte com condição de uso não resolvida.

## Revisão de 11/12/2026

A [página oficial V2](https://www.anac.gov.br/acesso-a-informacao/dados-abertos/areas-de-atuacao/aerodromos/lista-de-aerodromos-publicos-v2/) encaminha ao diretório de download configurado no coletor. O CSV listado tem 102.277 bytes e data 15/11/2026, em concordância com o manifesto da coleta. A nomenclatura do diretório não caracteriza uso da versão descontinuada. A validação cadastral confirmou 150 correspondências únicas em 2025, sem divergência de UF após normalização.

Ambas as fontes estão no [catálogo oficial de dados abertos](https://www.anac.gov.br/acesso-a-informacao/dados-abertos/areas-de-atuacao/todos-os-dados-abertos). A [política da ANAC](https://www.anac.gov.br/acesso-a-informacao/dados-abertos/dados-abertos) prevê reutilização pela sociedade. O Decreto 8.777/2016, arts. 2º III, 3º IV e 4º na redação vigente, e a [Lei 14.129/2021, art. 29](https://normas.leg.br/?urn=urn:lex:br:federal:lei:2021-03-29;14129!art29) dão suporte à livre reutilização de dados públicos, observados direitos de terceiros, privacidade e restrições legais. Não foi localizada licença nominal específica nos metadados consultados; não há indicação de restrição específica aplicável aos agregados desta investigação. Não declarar que os arquivos possuem licença MIT ou CC.

Decisão de governança para este escopo: utilizar somente os indicadores históricos agregados, códigos e atributos públicos necessários, com atribuição à ANAC e referências primárias; não redistribuir CSVs brutos ou dados pessoais. A simulação de resiliência é exclusivamente fictícia. A decisão é documental e não constitui parecer jurídico. Reavaliar se houver alteração de fonte, condição de uso ou finalidade.

A auditoria nº 9 (48697256806) reconciliou as contagens do recorte para cada ano. Em 2025, 98.502.124 passageiros pagos, 2.066.107 gratuitos e 766.786 decolagens nos registros selecionados. Os indicadores não são equivalentes automaticamente aos totais nacionais. Os metadados distinguem etapas básicas e combinadas; manter essa ressalva em todas as interpretações e não representar itinerários comercializáveis.

Revisão de reutilização concluída para o recorte descrito; publicação condicionada à validação final da geração das visualizações e da integração.
