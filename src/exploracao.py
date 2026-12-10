"""Exploração anual e sensibilidade da conectividade a frequências mínimas."""
import csv
import json
from collections import defaultdict
from pathlib import Path
import networkx as nx

LIMITES = (1, 12, 52, 365)

def explorar(linhas):
    anuais = defaultdict(nx.DiGraph)
    chaves = set()
    for linha in linhas:
        ano, mes = int(linha["ano"]), int(linha["mes"])
        a, b = linha["origem"], linha["destino"]
        ops, pax = int(linha["operacoes"]), int(linha["passageiros_pagos"])
        chave = (ano, mes, a, b)
        if chave in chaves or a == b or min(ops, pax) <= 0 or not 1 <= mes <= 12:
            raise ValueError("Agregado mensal inválido ou repetido")
        chaves.add(chave)
        g = anuais[ano]
        anterior = g.get_edge_data(a, b, {})
        g.add_edge(a, b, operacoes=anterior.get("operacoes", 0)+ops,
                   passageiros=anterior.get("passageiros", 0)+pax)
    resultado = {}
    for ano, dirigido in sorted(anuais.items()):
        g = nx.Graph()
        g.add_nodes_from(sorted(dirigido.nodes))
        for a, b, v in dirigido.edges(data=True):
            anterior = g.get_edge_data(a, b, {})
            g.add_edge(a, b, operacoes=anterior.get("operacoes", 0)+v["operacoes"],
                       passageiros=anterior.get("passageiros", 0)+v["passageiros"])
        operacoes = sum(v["operacoes"] for _, _, v in dirigido.edges(data=True))
        passageiros = sum(v["passageiros"] for _, _, v in dirigido.edges(data=True))
        assert operacoes == sum(v["operacoes"] for _, _, v in g.edges(data=True))
        assert passageiros == sum(v["passageiros"] for _, _, v in g.edges(data=True))
        n = len(g)
        cenarios = {}
        for limite in LIMITES:
            h = g.copy()
            h.remove_edges_from([(a,b) for a,b,v in h.edges(data=True) if v["operacoes"] < limite])
            componentes = sorted(nx.connected_components(h), key=lambda c: (-len(c), sorted(c)))
            maior = h.subgraph(componentes[0]) if componentes else h
            pares = sum(len(c)*(len(c)-1) for c in componentes)
            cenarios[str(limite)] = {
                "ligacoes": h.number_of_edges(), "isolados": nx.number_of_isolates(h),
                "componentes": len(componentes), "maior_componente": len(maior),
                "fracao_pares_conectados": pares/(n*(n-1)) if n > 1 else None,
                "media_trechos_maior_componente": nx.average_shortest_path_length(maior) if len(maior) > 1 else None,
            }
        resultado[str(ano)] = {"aeroportos_observados": n, "rotas_direcionadas": dirigido.number_of_edges(),
                              "operacoes": operacoes, "passageiros_pagos": passageiros, "sensibilidade": cenarios}
    return resultado

def main():
    with Path("data/processed/rotas_mensais.csv").open(encoding="utf-8", newline="") as arquivo:
        resultado = explorar(csv.DictReader(arquivo))
    consolidacao = json.loads(Path("reports/consolidacao.json").read_text(encoding="utf-8"))
    contagens = consolidacao["contagens"]
    for campo in ("operacoes", "passageiros_pagos"):
        if sum(v[campo] for v in resultado.values()) != contagens[campo]:
            raise ValueError(f"Reconciliação anual falhou: {campo}")
    Path("reports/exploracao.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=2), encoding="utf-8")

if __name__ == "__main__":
    main()
