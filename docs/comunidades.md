# Comunidades e robustez metodológica

Implementação exploratória: Louvain ponderado por passageiros pagos nas ligações anuais não direcionadas, resolução de referência 1, semente 42. Testes de sensibilidade com resoluções 0,8/1/1,2 e cinco sementes por resolução. Comparar partições usando índice de Rand ajustado (ARI), invariante à permutação de rótulos. Aeroportos isolados pelo limiar não recebem comunidades inferidas. Os rótulos numéricos não têm correspondência automática entre anos.

A distribuição de meses distintos por ligação diferencia frequência anual de continuidade sazonal. Os quatro limites (1, 12, 52 e 365) permanecem cenários exploratórios; não equivalem necessariamente a voos regulares mensais, semanais ou diários.

Execução 5 aprovada (18 testes), commit 622b299e58bf797f687693048db9bb2291e8941d. Em 2019 e 2025, respectivamente: 162 e 154 aeroportos observados, 633 e 565 ligações anuais, 412 e 423 ligações com mínimo 52 operações. Passageiros pagos por etapa: 91.285.326 e 98.502.124. Diferenças de frequência e identificadores históricos exigem revisão antes de interpretar mudanças reais na cobertura.

Pendências: executar módulo novo, avaliar estabilidade empírica, conferir cadastro e códigos históricos, reconciliar indicadores com fonte oficial de escopo equivalente e revisar condições de reutilização. Nenhuma conclusão editorial definitiva.

## Resultados verificados — execução 6

[Execução 48677332463](https://github.com/rodrigoscalioni/analise-rede-aerea-brasileira/actions/runs/48677332463), commit 270fa0f402f27ae9a28352a969776a25d42f5d01; relatório comunidades.json inspecionado no artefato 16469692943.

Para o limiar de 52 operações anuais nos dois sentidos somados, resolução 1 e semente 42, a modularidade ponderada por passageiros foi 0,189774 (2019), 0,154175 (2020) e 0,125825 (2025). ARI médio entre cinco sementes: 0,795286, 0,570150 e 0,720557, respectivamente. Em 2025, a partição de referência contém 51, 49, 28 e 19 aeroportos; 7 isolados não participam da detecção. A resolução 0,8 produziu dois grupos em todas as sementes, mas ARI médio de apenas 0,304; a resolução 1,2 produziu seis grupos e ARI médio de 0,813. Não há evidência de uma divisão única e inequívoca da rede. Não selecionar a resolução somente pela estética ou estabilidade; considerar interpretação e sensibilidade.

Continuidade mensal das ligações com mínimo de 52 operações anuais: 288/412 em 2019, 75/388 em 2020 e 348/423 em 2025 tiveram operações em todos os 12 meses. Isso não implica frequência uniforme nem itinerários disponíveis simultaneamente. Próxima prioridade: reconciliação de identificadores e associação com regiões oficiais, antes de interpretar as comunidades geograficamente. Ainda pendentes validação dos indicadores externos e licenças específicas; não publicar resultados como definitivos.
