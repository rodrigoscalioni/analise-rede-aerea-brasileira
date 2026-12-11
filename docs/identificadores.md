# Identificadores e regiões — abordagem exploratória

Preservar os códigos da fonte estatística por ano. Utilizar atributos históricos da própria ANAC e relacionar o cadastro público atual exclusivamente por igualdade exata do código OACI. Não fundir aeroportos por semelhança nominal ou município, nem interpretar um aeroporto substituído por outro como continuidade física sem documentação oficial. A ausência no cadastro atual não invalida um registro histórico.

A região é derivada da UF observada na fonte histórica e confrontada com a região informada pela ANAC. Quando houver conflito ou ausência de UF, a associação fica indeterminada. O cadastro atual fornece atributos auxiliares, não substitui os históricos. Coordenadas e IATA não são inferidos nesta etapa.

Comparar comunidades com regiões pelo índice de Rand ajustado e tabela de contingência, para os quatro limiares anuais. Informar cobertura da comparação; excluir somente da comparação regional os códigos sem classificação confiável, não da rede original. Isolados não participam da detecção de comunidades.

O relatório de divergências é um diagnóstico, não uma reconciliação definitiva. Casos de mudança de código ou de UF requerem evidência documental antes de qualquer fusão. Revisão de termos específicos de reutilização e comparação externa dos totais ainda pendentes. Nenhum resultado novo foi validado antes da execução do pipeline.
