"""Conciliação conservadora de códigos e comparação regional das comunidades."""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

from src.comunidades import grafos_anuais, particionar, indice_rand_ajustado
from src.consolidacao import chave_campo, inteiro
from src.perfil import normalizar

REGIOES = {uf: regiao for regiao, ufs in {
    "Norte": "AC AP AM PA RO RR TO", "Nordeste": "AL BA CE MA PB PE PI RN SE",
    "Centro-Oeste": "DF GO MT MS", "Sudeste": "ES MG RJ SP", "Sul": "PR RS SC",
}.items() for uf in ufs.split()}

NOMES_UF = dict(zip(
    ("AC AL AP AM BA CE DF ES GO MA MT MS MG PA PB PR PE PI RJ RN RS RO RR SC SP SE TO").split(),
    ("Acre|Alagoas|Amapá|Amazonas|Bahia|Ceará|Distrito Federal|Espírito Santo|Goiás|Maranhão|Mato Grosso|Mato Grosso do Sul|Minas Gerais|Pará|Paraíba|Paraná|Pernambuco|Piauí|Rio de Janeiro|Rio Grande do Norte|Rio Grande do Sul|Rondônia|Roraima|Santa Catarina|São Paulo|Sergipe|Tocantins").split("|")
))
UF_POR_NOME = {normalizar(nome): uf for uf, nome in NOMES_UF.items()}

def normalizar_uf(valor):
    chave = normalizar(valor)
    return chave if chave in REGIOES else UF_POR_NOME.get(chave)

def ler(caminho, perfil):
    with caminho.open(encoding=perfil["codificacao"], newline="") as arquivo:
        for _ in perfil["preambulo"]:
            arquivo.readline()
        leitor = csv.DictReader(arquivo, delimiter=perfil["delimitador"], strict=True)
        if leitor.fieldnames != perfil["colunas"]:
            raise ValueError("Cabeçalho diferente do perfil")
        for linha in leitor:
            yield {chave_campo(k): v.strip() for k, v in linha.items()}

def indexar_cadastro(linhas):
    cadastro = defaultdict(list)
    for linha in linhas:
        codigo = linha["CODIGO OACI"].upper()
        if codigo:
            cadastro[codigo].append(linha)
    return cadastro

def observar(linhas, grafos):
    """Usa os atributos da própria fonte histórica, sem inferir equivalência por nome."""
    dados = defaultdict(Counter)
    for r in linhas:
        ano = inteiro(r["ANO"])
        if ano not in grafos or normalizar(r["NATUREZA"]) not in {"DOMESTICO", "DOMESTICA"}:
            continue
        if normalizar(r["GRUPO DE VOO"]) not in {"REGULAR", "REGULARES"}:
            continue
        if not r["DECOLAGENS"] or not r["PASSAGEIROS PAGOS"]:
            continue
        if min(inteiro(r["DECOLAGENS"]), inteiro(r["PASSAGEIROS PAGOS"])) <= 0:
            continue
        origem, destino = (r[f"AEROPORTO DE {lado} SIGLA"].upper() for lado in ("ORIGEM","DESTINO"))
        if origem == destino or not grafos[ano].has_edge(origem, destino):
            continue
        for lado, codigo in (("ORIGEM", origem), ("DESTINO", destino)):
            prefixo = f"AEROPORTO DE {lado}"
            dados[(ano,codigo)][(r[prefixo+" NOME"], r[prefixo+" UF"].upper(), normalizar(r[prefixo+" REGIAO"]))] += 1
    return dados

def conciliar(codigo, observacoes, cadastro):
    ufs = {uf for (_,uf,_), n in observacoes.items() if uf}
    nomes = sorted({nome for (nome,_,_), n in observacoes.items() if nome})
    correspondencias = cadastro.get(codigo, [])
    atual = correspondencias[0] if len(correspondencias) == 1 else {}
    uf = next(iter(ufs)) if len(ufs) == 1 and ufs <= REGIOES.keys() else None
    regiao = REGIOES.get(uf)
    divergencia_regiao = bool(regiao and any(r and r != normalizar(regiao) for _,_,r in observacoes))
    uf_cadastro = normalizar_uf(atual.get("UF", ""))
    divergencia_cadastro = bool(uf and uf_cadastro and uf_cadastro != uf)
    nome = nomes[0] if len(nomes) == 1 else None
    return {"codigo":codigo, "nome_historico":nome, "nomes_observados":nomes,
            "ufs_observadas":sorted(ufs), "uf_historica":uf, "regiao":None if divergencia_regiao else regiao,
            "divergencia_regiao":divergencia_regiao, "divergencia_cadastro":divergencia_cadastro,
            "uf_cadastro_normalizada":uf_cadastro, "uf_cadastro_original":atual.get("UF") or None,
            "correspondencias_cadastro":len(correspondencias),
            "municipio_cadastro_atual":atual.get("MUNICIPIO") or None}

def comparar(grafo, metadados, limite=52):
    h = grafo.copy()
    h.remove_edges_from([(a,b) for a,b,v in h.edges(data=True) if v["operacoes"] < limite])
    ativos = h.subgraph(sorted(n for n in h if h.degree(n)>0)).copy()
    comunidades, _ = particionar(ativos,42,1.0)
    comparaveis = {n: metadados[n]["regiao"] for n in comunidades if metadados[n]["regiao"]}
    matriz = defaultdict(Counter)
    for n, regiao in comparaveis.items():
        matriz[str(comunidades[n])][regiao] += 1
    return {"aeroportos_agrupados":len(comunidades), "com_regiao_validada":len(comparaveis),
            "ari_com_regioes":indice_rand_ajustado({n:comunidades[n] for n in comparaveis}, comparaveis) if len(comparaveis)>1 else None,
            "comunidades_por_regiao":{k:dict(v) for k,v in sorted(matriz.items())}}

def main():
    perfis = json.loads(Path("reports/perfil.json").read_text(encoding="utf-8"))
    with Path("data/processed/rotas_mensais.csv").open(encoding="utf-8", newline="") as f:
        grafos = grafos_anuais(csv.DictReader(f))
    cadastro = indexar_cadastro(ler(Path("data/raw/AerodromosPublicos.csv"), perfis["AerodromosPublicos.csv"]))
    historico = observar(ler(Path("data/raw/Dados_Estatisticos.csv"), perfis["Dados_Estatisticos.csv"]), grafos)
    relatorio, detalhes = {}, {}
    por_codigo = defaultdict(set)
    for ano,g in sorted(grafos.items()):
        meta = {n:conciliar(n,historico[(ano,n)],cadastro) for n in sorted(g)}
        for n,v in meta.items():
            por_codigo[n].update(v["ufs_observadas"])
        detalhes[str(ano)] = meta
        relatorio[str(ano)] = {"codigos":len(meta),
            "com_cadastro_unico":sum(v["correspondencias_cadastro"]==1 for v in meta.values()),
            "sem_cadastro":sum(v["correspondencias_cadastro"]==0 for v in meta.values()),
            "cadastro_ambiguo":sum(v["correspondencias_cadastro"]>1 for v in meta.values()),
            "sem_regiao_validada":sum(v["regiao"] is None for v in meta.values()),
            "divergencias_cadastro":sum(v["divergencia_cadastro"] for v in meta.values()),
            "cadastro_uf_nao_reconhecida":sum(v["correspondencias_cadastro"]==1 and v["uf_cadastro_normalizada"] is None for v in meta.values()),
            "multiplos_nomes":sum(len(v["nomes_observados"])>1 for v in meta.values()),
            "comparacao_regional":{str(l):comparar(g,meta,l) for l in (1,12,52,365)}}
    resultado = {"anos":relatorio,"codigos_com_mais_de_uma_uf_no_periodo":sum(len(v)>1 for v in por_codigo.values()),
                 "fusoes_automaticas":0}
    Path("reports/aeroportos.json").write_text(json.dumps(resultado,ensure_ascii=False,indent=2),encoding="utf-8")
    Path("data/processed/aeroportos_historicos.json").write_text(json.dumps(detalhes,ensure_ascii=False,indent=2),encoding="utf-8")

if __name__ == "__main__":
    main()
