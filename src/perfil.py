"""Diagnóstico inicial, sem descarte ou deduplicação de registros."""
import csv
import json
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

def normalizar(valor):
    return " ".join(unicodedata.normalize("NFKD", valor).encode("ascii", "ignore").decode().upper().split())

def perfil(caminho):
    # Detecta a codificação sem substituir caracteres silenciosamente.
    codificacao = "utf-8-sig"
    try:
        with caminho.open(encoding=codificacao) as arquivo:
            while arquivo.read(1024 * 1024):
                pass
    except UnicodeDecodeError:
        codificacao = "cp1252"
    with caminho.open(encoding=codificacao, newline="") as arquivo:
        dialeto = csv.Sniffer().sniff(arquivo.read(65536), delimiters=";,\t")
        arquivo.seek(0)
        leitor = csv.reader(arquivo, dialeto)
        colunas = next(leitor)
        nomes = [normalizar(c) for c in colunas]
        if len(set(nomes)) != len(nomes):
            raise ValueError("Colunas duplicadas após normalização")
        dominios = {n: Counter() for n in nomes if n in {"NATUREZA", "GRUPO DE VOO", "TIPO DE ETAPA", "TIPO DE VOO", "ANO", "MES"}}
        vazios = Counter()
        cobertura = defaultdict(set)
        total = irregulares = 0
        for linha in leitor:
            total += 1
            if len(linha) != len(nomes):
                irregulares += 1
                continue
            registro = dict(zip(nomes, linha))
            for nome, valor in registro.items():
                if not valor.strip():
                    vazios[nome] += 1
                if nome in dominios:
                    dominios[nome][valor] += 1
            if "ANO" in registro and "MES" in registro:
                cobertura[registro["ANO"]].add(registro["MES"])
        return {"codificacao": codificacao, "delimitador": dialeto.delimiter, "colunas": colunas,
                "registros": total, "linhas_irregulares": irregulares, "vazios": dict(vazios),
                "dominios": {n: dict(c) for n,c in dominios.items()},
                "meses_observados": {a: sorted(m) for a,m in sorted(cobertura.items())}}

def main():
    resultado = {p.name: perfil(p) for p in sorted(Path("data/raw").glob("*.csv"))}
    if "Dados_Estatisticos.csv" not in resultado:
        raise FileNotFoundError("Base estatística ausente")
    Path("reports").mkdir(exist_ok=True)
    Path("reports/perfil.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=2), encoding="utf-8")
    if any(r["linhas_irregulares"] for r in resultado.values()):
        raise ValueError("Linhas com quantidade irregular de campos; consultar relatório")

if __name__ == "__main__":
    main()
