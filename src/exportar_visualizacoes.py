"""Exporta as experiências editoriais a partir dos relatórios do pipeline."""
import json
import math
import random
from pathlib import Path
from collections import Counter
from itertools import combinations
from statistics import mean
from math import comb
import csv
import networkx as nx
from src.comunidades import grafos_anuais, particionar, indice_rand_ajustado, SEMENTES, LIMITES

def ler(nome):
    return json.loads(Path(nome).read_text(encoding="utf-8"))

def constelacao():
    meta=ler("data/processed/aeroportos_historicos.json")
    exploracao=ler("reports/exploracao.json")
    comunidades=ler("reports/comunidades.json")
    with Path("data/processed/rotas_mensais.csv").open(encoding="utf-8") as f:
        grafos=grafos_anuais(csv.DictReader(f))
    resultado={}
    for ano,g in sorted(grafos.items()):
        ano=str(ano)
        for _,_,v in g.edges(data=True):
            v["peso_layout"]=1+math.log1p(v["operacoes"])/5
        pos=nx.spring_layout(g,seed=42,weight="peso_layout",iterations=220,k=1.4/math.sqrt(len(g)),scale=1)
        nos=[dict(id=n,nome=meta[ano][n]["nome_historico"] or n,regiao=meta[ano][n]["regiao"] or "Não identificada",uf=meta[ano][n]["uf_historica"] or "",x=round(float(pos[n][0]),5),y=round(float(pos[n][1]),5)) for n in sorted(g)]
        ligacoes=[dict(a=a,b=b,ops=v["operacoes"],pax=v["passageiros"],meses=len(v["meses"])) for a,b,v in g.edges(data=True)]
        cenarios={}
        for limite in LIMITES:
            h=g.copy()
            h.remove_edges_from([(a,b) for a,b,v in h.edges(data=True) if v["operacoes"]<limite])
            ativos=h.subgraph(sorted(n for n in h if h.degree(n)>0)).copy()
            rotulos,q=particionar(ativos,42,1.0)
            particoes=[particionar(ativos,s,1.0)[0] for s in SEMENTES]
            ari=mean(indice_rand_ajustado(a,b) for a,b in combinations(particoes,2))
            ref=comunidades[ano][str(limite)]
            if h.number_of_edges()!=exploracao[ano]["sensibilidade"][str(limite)]["ligacoes"] or sorted(Counter(rotulos.values()).values(),reverse=True)!=ref["tamanhos_comunidades"] or not math.isclose(q,ref["modularidade"],abs_tol=1e-12) or not math.isclose(ari,ref["estabilidade"]["1.0"]["ari_medio_entre_sementes"],abs_tol=1e-12):
                raise ValueError(f"Exportação não reconciliada: {ano}/{limite}")
            cenarios[str(limite)]=dict(comunidades=rotulos,modularidade=q,ari=ari,n=len(set(rotulos.values())))
        resultado[ano]=dict(nos=nos,ligacoes=ligacoes,cenarios=cenarios)
    return resultado

def simulacao():
    n=24
    redes={"circular": sorted({tuple(sorted((i,(i+1)%n))) for i in range(n)}|{(i,i+12) for i in range(12)}),
           "central":sorted({(0,i) for i in range(1,n)}|{(i,i+1) for i in range(1,14)})}
    saida={}
    for nome,arestas in redes.items():
        rng=random.Random(42)
        amostras=[[] for _ in range(37)]
        for i in range(200):
            ordem=rng.sample(arestas,len(arestas))
            if i==0: exemplo=ordem
            for k in range(37):
                g=nx.Graph()
                g.add_nodes_from(range(n))
                g.add_edges_from(ordem[k:])
                amostras[k].append(sum(comb(len(c),2) for c in nx.connected_components(g))/comb(n,2))
        saida[nome]=dict(media=[round(mean(x),6) for x in amostras],exemplo=exemplo)
    return saida

def conexoes():
    e=ler("reports/exploracao.json")
    c=ler("reports/comunidades.json")
    historico={}
    for ano,d in e.items():
        historico[ano]={}
        for limite,s in d["sensibilidade"].items():
            distribuicao=c[ano][limite]["distribuicao_meses_por_ligacao"]
            meses=[distribuicao.get(str(i),0) for i in range(1,13)]
            if sum(meses)!=s["ligacoes"]: raise ValueError("Distribuição incompatível")
            historico[ano][limite]=dict(ligacoes=s["ligacoes"],meses=meses,aeroportos=d["aeroportos_observados"])
    return dict(historico=historico,simulacao=simulacao(),n=24,e=36,repeticoes=200,semente=42,fonte=ler("reports/fontes.json")["Dados_Estatisticos.csv"]["sha256"])

def main():
    pasta=Path("data/processed/visualizacoes")
    pasta.mkdir(parents=True,exist_ok=True)
    for nome,dados in (("constelacao",constelacao()),("conexoes",conexoes())):
        modelo=Path(f"visualizacoes/{nome}.html").read_text(encoding="utf-8")
        if modelo.count("__DADOS__")!=1: raise ValueError("Modelo inválido")
        carga=json.dumps(dados,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
        (pasta/f"{nome}.html").write_text(modelo.replace("__DADOS__",carga),encoding="utf-8")

if __name__=="__main__":
    main()
