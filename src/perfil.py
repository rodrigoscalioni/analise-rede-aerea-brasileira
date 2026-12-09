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
        # A ANAC antecede o cabeçalho com uma linha de data de atualização.
        # Ignorar exclusivamente o preâmbulo conhecido, preservando seu conteúdo.
        preambulo = []
        while True:
            posicao = arquivo.tell()
            linha = arquivo.readline()
            if not linha:
                raise ValueError("Cabeçalho ausente")
            if not linha.strip() or normalizar(linha).startswith("ATUALIZADO EM:"):
                preambulo.append(linha.strip())
                continue
            arquivo.seek(posicao)
            break
        amostra = arquivo.read(65536)
        dialeto = csv.Sniffer().sniff(amostra, delimiters=";,\t")
        arquivo.seek(posicao)
        leitor = csv.reader(arquivo, dialeto, strict=True)
        colunas = next(leitor)
        if len(colunas) < 2:
            raise ValueError("Cabeçalho inválido: apenas uma coluna")
        nomes = [normalizar(c) for c in colunas]
        if len(set(nomes)) != len(nomes):
            raise ValueError("Colunas duplicadas após normalização")
        dominios = {n: Counter() for n in nomes if n in {"NATUREZA", "NATUREZA DO VOO", "GRUPO DE VOO", "TIPO DE ETAPA", "TIPO DE VOO", "ANO", "MES"}}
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
        return {"preambulo": preambulo, "codificacao": codificacao, "delimitador": dialeto.delimiter, "colunas": colunas,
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
