# Comunidades e robustez metodológica

Implementação exploratória: Louvain ponderado por passageiros pagos nas ligações anuais não direcionadas, resolução de referência 1, semente 42. Testes de sensibilidade com resoluções 0,8/1/1,2 e cinco sementes por resolução. Comparar partições usando índice de Rand ajustado (ARI), invariante à permutação de rótulos. Aeroportos isolados pelo limiar não recebem comunidades inferidas. Os rótulos numéricos não têm correspondência automática entre anos.

A distribuição de meses distintos por ligação diferencia frequência anual de continuidade sazonal. Os quatro limites (1, 12, 52 e 365) permanecem cenários exploratórios; não equivalem necessariamente a voos regulares mensais, semanais ou diários.

Execução 5 aprovada (18 testes), commit 622b299e58bf797f687693048db9bb2291e8941d. Em 2019 e 2025, respectivamente: 162 e 154 aeroportos observados, 633 e 565 ligações anuais, 412 e 423 ligações com mínimo 52 operações. Passageiros pagos por etapa: 91.285.326 e 98.502.124. Diferenças de frequência e identificadores históricos exigem revisão antes de interpretar mudanças reais na cobertura.

Pendências: executar módulo novo, avaliar estabilidade empírica, conferir cadastro e códigos históricos, reconciliar indicadores com fonte oficial de escopo equivalente e revisar condições de reutilização. Nenhuma conclusão editorial definitiva.
