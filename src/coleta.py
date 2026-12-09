"""Coleta das fontes oficiais com registro de proveniência."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

FONTES = {
    "Dados_Estatisticos.csv": "https://sistemas.anac.gov.br/dadosabertos/Voos%20e%20opera%C3%A7%C3%B5es%20a%C3%A9reas/Dados%20Estat%C3%ADsticos%20do%20Transporte%20A%C3%A9reo/Dados_Estatisticos.csv",
    "AerodromosPublicos.csv": "https://sistemas.anac.gov.br/dadosabertos/Aerodromos/Aer%C3%B3dromos%20P%C3%BAblicos/Lista%20de%20aer%C3%B3dromos%20p%C3%BAblicos/AerodromosPublicos.csv",
}

def baixar(url, destino):
    destino.parent.mkdir(parents=True, exist_ok=True)
    temporario = destino.with_suffix(".part")
    digest = hashlib.sha256()
    tamanho = 0
    try:
        with urlopen(Request(url, headers={"User-Agent": "Laboratorio-de-Dados/0.1"}), timeout=120) as resposta, temporario.open("wb") as arquivo:
            tipo = resposta.headers.get("Content-Type", "")
            if "text/html" in tipo.lower():
                raise ValueError("Resposta HTML em vez de arquivo de dados")
            for bloco in iter(lambda: resposta.read(1024 * 1024), b""):
                arquivo.write(bloco)
                digest.update(bloco)
                tamanho += len(bloco)
            esperado = resposta.headers.get("Content-Length")
            if not tamanho or (esperado and tamanho != int(esperado)):
                raise ValueError("Arquivo vazio ou incompleto")
            metadados = {"url": url, "url_final": resposta.geturl(), "bytes": tamanho,
                         "sha256": digest.hexdigest(), "last_modified": resposta.headers.get("Last-Modified"),
                         "extraido_em": datetime.now(timezone.utc).isoformat()}
        temporario.replace(destino)
        return metadados
    finally:
        temporario.unlink(missing_ok=True)

def main():
    manifesto = {}
    for nome, url in FONTES.items():
        manifesto[nome] = baixar(url, Path("data/raw") / nome)
    Path("reports").mkdir(exist_ok=True)
    Path("reports/fontes.json").write_text(json.dumps(manifesto, indent=2, ensure_ascii=False), encoding="utf-8")

if __name__ == "__main__":
    main()
