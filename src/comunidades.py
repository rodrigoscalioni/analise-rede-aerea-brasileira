"""Comunidades anuais e estabilidade de partições da rede histórica."""
import csv
import json
from collections import Counter, defaultdict
from itertools import combinations
from math import comb
from pathlib import Path
import networkx as nx

SEMENTES = (42, 7, 19, 73, 101)
RESOLUCOES = (0.8, 1.0, 1.2)
LIMITES = (1, 12, 52, 365)

def grafos_anuais(linhas):
    """Soma os sentidos sem perder a frequência mensal observada."""
    grafos = defaultdict(nx.Graph)
    for linha in linhas:
        ano, mes = int(linha["ano"]), int(linha["mes"])
        a, b = sorted((linha["origem"], linha["destino"]))
        g = grafos[ano]
        if not g.has_edge(a, b):
            g.add_edge(a, b, operacoes=0, passageiros=0, meses=set())
        v = g[a][b]
        v["operacoes"] += int(linha["operacoes"])
        v["passageiros"] += int(linha["passageiros_pagos"])
        v["meses"].add(mes)
    return grafos

def indice_rand_ajustado(a, b):
    """Compara partições dos mesmos nós, independente dos rótulos."""
    if set(a) != set(b):
        raise ValueError("Partições de universos diferentes")
    n = len(a)
    if n < 2:
        return 1.0
    pares = comb(n, 2)
    soma = lambda contagem: sum(comb(v, 2) for v in contagem.values())
    i, j = soma(Counter(a.values())), soma(Counter(b.values()))
    cruzado = soma(Counter((a[k], b[k]) for k in a))
    esperado = i*j/pares
    denominador = (i+j)/2-esperado
    return (cruzado-esperado)/denominador if denominador else 1.0

def particionar(g, semente, resolucao):
    # Isolados não têm comunidade inferível pelas conexões.
    if not g.number_of_edges():
        return {}, None
    # Ordem canônica evita dependência da inserção de nós e arestas.
    ordenado = nx.Graph()
    ordenado.add_nodes_from(sorted(g))
    for a, b in sorted(tuple(sorted((a, b))) for a, b in g.edges()):
        ordenado.add_edge(a, b, **g[a][b])
    partes = nx.community.louvain_communities(
        ordenado, weight="passageiros", resolution=resolucao, seed=semente)
    partes = sorted(partes, key=lambda c: (-len(c), sorted(c)))
    rotulos = {no: i for i, parte in enumerate(partes) for no in parte}
    q = nx.community.modularity(ordenado, partes, weight="passageiros", resolution=resolucao)
    return rotulos, q

def analisar(grafo, limite):
    g = grafo.copy()
    g.remove_edges_from([(a,b) for a,b,v in g.edges(data=True) if v["operacoes"] < limite])
    ativos = g.subgraph(sorted(n for n in g if g.degree(n)>0)).copy()
    referencia, q = particionar(ativos, 42, 1.0)
    resultados = {}
    for resolucao in RESOLUCOES:
        particoes = [particionar(ativos, s, resolucao)[0] for s in SEMENTES]
        aris = [indice_rand_ajustado(a,b) for a,b in combinations(particoes,2)]
        resultados[str(resolucao)] = {
            "ari_medio_entre_sementes": sum(aris)/len(aris),
            "ari_minimo_entre_sementes": min(aris),
            "ari_com_referencia": indice_rand_ajustado(referencia, particoes[0]),
            "quantidades_comunidades": [len(set(p.values())) for p in particoes]}
    return {"limite": limite, "aeroportos": len(g), "aeroportos_com_ligacoes": len(ativos),
            "ligacoes": g.number_of_edges(), "modularidade": q,
            "tamanhos_comunidades": sorted(Counter(referencia.values()).values(), reverse=True),
            "estabilidade": resultados,
            "distribuicao_meses_por_ligacao": dict(sorted(Counter(len(v["meses"]) for _,_,v in g.edges(data=True)).items()))}

def main():
    with Path("data/processed/rotas_mensais.csv").open(encoding="utf-8", newline="") as f:
        grafos = grafos_anuais(csv.DictReader(f))
    exploracao = json.loads(Path("reports/exploracao.json").read_text(encoding="utf-8"))
    resultado = {}
    for ano, grafo in sorted(grafos.items()):
        cenarios = {}
        for limite in LIMITES:
            r = analisar(grafo, limite)
            e = exploracao[str(ano)]["sensibilidade"][str(limite)]
            if r["ligacoes"] != e["ligacoes"] or r["aeroportos"] != exploracao[str(ano)]["aeroportos_observados"]:
                raise ValueError("Reconciliação da rede falhou")
            cenarios[str(limite)] = r
        resultado[str(ano)] = cenarios
    Path("reports/comunidades.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=2), encoding="utf-8")

if __name__ == "__main__":
    main()
