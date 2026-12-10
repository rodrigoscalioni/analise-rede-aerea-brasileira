"""Consolida etapas comerciais domésticas em rotas direcionadas mensais."""
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from src.perfil import normalizar

INICIO, FIM = 2015, 2025
CAMPOS = {
    "ano": ("ANO",),
    "mes": ("MES",),
    "natureza": ("NATUREZA", "NATUREZA DO VOO"),
    "tipo": ("GRUPO DE VOO", "TIPO DE VOO"),
    "origem": ("AEROPORTO DE ORIGEM (SIGLA)",),
    "destino": ("AEROPORTO DE DESTINO (SIGLA)",),
    "pais_origem": ("AEROPORTO DE ORIGEM (PAIS)",),
    "pais_destino": ("AEROPORTO DE DESTINO (PAIS)",),
    "operacoes": ("DECOLAGENS",),
    "passageiros": ("PASSAGEIROS PAGOS",),
}

def chave_campo(valor):
    return normalizar(re.sub(r"[_()]+", " ", valor))

def resolver_campos(colunas):
    nomes = {chave_campo(c): c for c in colunas}
    if len(nomes) != len(colunas):
        raise ValueError("Cabeçalho duplicado")
    resultado = {}
    for campo, alternativas in CAMPOS.items():
        presentes = [nomes[chave_campo(n)] for n in alternativas if chave_campo(n) in nomes]
        if len(presentes) != 1:
            raise ValueError(f"Campo ausente ou ambíguo: {campo}: {presentes}")
        resultado[campo] = presentes[0]
    # O arquivo oficial documenta decolagens por etapa básica. Se houver
    # classificação explícita de etapa, é obrigatório filtrar essa dimensão.
    if "TIPO DE ETAPA" in nomes:
        resultado["etapa"] = nomes["TIPO DE ETAPA"]
    return resultado

def inteiro(valor):
    valor = valor.strip()
    if not re.fullmatch(r"[0-9]+", valor):
        raise ValueError(f"Inteiro não negativo esperado: {valor!r}")
    return int(valor)

def consolidar(caminho, diagnostico, inicio=INICIO, fim=FIM):
    if diagnostico["linhas_irregulares"]:
        raise ValueError("Diagnóstico estrutural não aprovado")
    campos = resolver_campos(diagnostico["colunas"])
    totais = Counter()
    dominios = defaultdict(Counter)
    rotas = defaultdict(lambda: [0, 0])
    cobertura = defaultdict(set)
    with caminho.open(encoding=diagnostico["codificacao"], newline="") as arquivo:
        for _ in diagnostico["preambulo"]:
            arquivo.readline()
        leitor = csv.DictReader(arquivo, delimiter=diagnostico["delimitador"], strict=True)
        if leitor.fieldnames != diagnostico["colunas"]:
            raise ValueError("Cabeçalho diverge do diagnóstico")
        for linha in leitor:
            totais["lidas"] += 1
            if None in linha or any(v is None for v in linha.values()):
                raise ValueError("Registro irregular")
            r = {k: linha[v].strip() for k, v in campos.items()}
            ano, mes = inteiro(r["ano"]), inteiro(r["mes"])
            if not 1 <= mes <= 12:
                raise ValueError("Mês inválido")
            if not inicio <= ano <= fim:
                totais["fora_periodo"] += 1
                continue
            natureza, tipo = normalizar(r["natureza"]), normalizar(r["tipo"])
            dominios["natureza"][natureza] += 1
            dominios["tipo"][tipo] += 1
            if natureza not in {"DOMESTICO", "DOMESTICA", "INTERNACIONAL"}:
                raise ValueError(f"Natureza desconhecida: {natureza}")
            if not tipo:
                totais["tipo_ausente"] += 1
                continue
            if tipo not in {"REGULAR", "REGULARES", "NAO REGULAR", "NAO REGULARES", "IMPRODUTIVO", "IMPRODUTIVA", "IMPRODUTIVOS", "IMPRODUTIVAS"}:
                raise ValueError(f"Tipo desconhecido: {tipo}")
            if natureza not in {"DOMESTICO", "DOMESTICA"} or tipo not in {"REGULAR", "REGULARES"}:
                totais["fora_escopo_operacional"] += 1
                continue
            if "etapa" in r:
                etapa = normalizar(r["etapa"])
                if etapa in {"COMBINADA", "COMBINADO", "ETAPA COMBINADA"}:
                    totais["etapa_combinada"] += 1
                    continue
                if etapa not in {"BASICA", "BASICO", "ETAPA BASICA"}:
                    raise ValueError(f"Etapa desconhecida: {etapa}")
            # Sem decolagens informadas, não há evidência de ligação direta.
            # Não afirmar que todo registro desse grupo seja etapa combinada.
            if not r["operacoes"]:
                totais["decolagens_ausentes"] += 1
                if r["passageiros"]:
                    totais["passageiros_em_registros_sem_decolagens"] += inteiro(r["passageiros"])
                continue
            ops = inteiro(r["operacoes"])
            if not ops:
                totais["sem_decolagens"] += 1
                if r["passageiros"]:
                    totais["passageiros_em_registros_sem_decolagens"] += inteiro(r["passageiros"])
                continue
            if not r["passageiros"]:
                totais["passageiros_ausentes"] += 1
                totais["operacoes_com_passageiros_ausentes"] += ops
                continue
            if any(normalizar(r[p]) not in {"BRASIL", "BRAZIL", "BRA", "BR"} for p in ("pais_origem", "pais_destino")):
                raise ValueError("Natureza doméstica incompatível com país da etapa")
            origem, destino = r["origem"].upper(), r["destino"].upper()
            if not all(re.fullmatch(r"[A-Z0-9]{3,4}", c) for c in (origem, destino)):
                raise ValueError("Identificador de aeroporto inválido")
            if origem == destino:
                totais["mesmo_aeroporto"] += 1
                continue
            pax = inteiro(r["passageiros"])
            if not pax:
                totais["sem_passageiros_pagos"] += 1
                totais["operacoes_sem_passageiros_pagos"] += ops
                continue
            valores = rotas[(ano, mes, origem, destino)]
            valores[0] += ops
            valores[1] += pax
            cobertura[ano].add(mes)
            totais["selecionadas"] += 1
            totais["operacoes"] += ops
            totais["passageiros_pagos"] += pax
    faltantes = {ano: sorted(set(range(1,13)) - cobertura[ano]) for ano in range(inicio, fim+1)}
    if any(faltantes.values()):
        raise ValueError(f"Cobertura mensal incompleta: {faltantes}")
    if totais["lidas"] != diagnostico["registros"]:
        raise ValueError("Contagem de registros diverge do diagnóstico")
    categorias = ("fora_periodo","fora_escopo_operacional","tipo_ausente","etapa_combinada","mesmo_aeroporto","decolagens_ausentes","sem_decolagens","passageiros_ausentes","sem_passageiros_pagos","selecionadas")
    if sum(totais[k] for k in categorias) != totais["lidas"]:
        raise ValueError("Reconciliação das linhas falhou")
    if sum(v[0] for v in rotas.values()) != totais["operacoes"] or sum(v[1] for v in rotas.values()) != totais["passageiros_pagos"]:
        raise ValueError("Reconciliação dos totais falhou")
    relatorio = {"periodo":[inicio,fim], "campos":campos, "contagens":dict(totais),
                 "dominios":{k:dict(v) for k,v in dominios.items()},
                 "cobertura":{str(a):sorted(m) for a,m in cobertura.items()},
                 "rotas_mensais_direcionadas":len(rotas)}
    return rotas, relatorio

def main():
    perfil = json.loads(Path("reports/perfil.json").read_text(encoding="utf-8"))["Dados_Estatisticos.csv"]
    rotas, relatorio = consolidar(Path("data/raw/Dados_Estatisticos.csv"), perfil)
    pasta = Path("data/processed")
    pasta.mkdir(parents=True, exist_ok=True)
    with (pasta / "rotas_mensais.csv").open("w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["ano","mes","origem","destino","operacoes","passageiros_pagos"])
        for chave, valores in sorted(rotas.items()):
            escritor.writerow([*chave,*valores])
    Path("reports/consolidacao.json").write_text(json.dumps(relatorio, ensure_ascii=False, indent=2), encoding="utf-8")

if __name__ == "__main__":
    main()
