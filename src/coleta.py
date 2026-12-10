"""Coleta pública da ANAC, com verificação de integridade e proveniência."""
import argparse
import hashlib
import json
import time
from datetime import datetime, timezone
from http.client import HTTPException
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

FONTES = {
    "Dados_Estatisticos.csv": "https://sistemas.anac.gov.br/dadosabertos/Voos%20e%20opera%C3%A7%C3%B5es%20a%C3%A9reas/Dados%20Estat%C3%ADsticos%20do%20Transporte%20A%C3%A9reo/Dados_Estatisticos.csv",
    "AerodromosPublicos.csv": "https://sistemas.anac.gov.br/dadosabertos/Aerodromos/Aer%C3%B3dromos%20P%C3%BAblicos/Lista%20de%20aer%C3%B3dromos%20p%C3%BAblicos/AerodromosPublicos.csv",
}

class TransferenciaIncompleta(ValueError):
    """Transferência interrompida ou tamanho divergente."""

def baixar(url, destino):
    destino.parent.mkdir(parents=True, exist_ok=True)
    temporario = destino.with_suffix(".part")
    digest = hashlib.sha256()
    tamanho = 0
    try:
        requisicao = Request(url, headers={"User-Agent": "Laboratorio-de-Dados/0.1", "Accept-Encoding": "identity"})
        with urlopen(requisicao, timeout=120) as resposta, temporario.open("wb") as arquivo:
            tipo = resposta.headers.get("Content-Type", "")
            if resposta.status != 200 or "text/html" in tipo.lower():
                raise ValueError(f"Resposta não aceita: HTTP {resposta.status}, tipo {tipo}")
            for bloco in iter(lambda: resposta.read(1024 * 1024), b""):
                arquivo.write(bloco)
                digest.update(bloco)
                tamanho += len(bloco)
            esperado = resposta.headers.get("Content-Length")
            if not tamanho or (esperado is not None and tamanho != int(esperado)):
                raise TransferenciaIncompleta(f"Recebidos {tamanho} bytes; esperados {esperado}")
            metadados = {"url": url, "url_final": resposta.geturl(), "bytes": tamanho,
                         "sha256": digest.hexdigest(), "last_modified": resposta.headers.get("Last-Modified"),
                         "etag": resposta.headers.get("ETag"), "content_length": esperado,
                         "extraido_em": datetime.now(timezone.utc).isoformat()}
        temporario.replace(destino)
        return metadados
    finally:
        temporario.unlink(missing_ok=True)

def baixar_com_tentativas(url, destino, tentativas=3):
    # Não insistir em bloqueios, limites ou erros permanentes.
    for tentativa in range(1, tentativas + 1):
        try:
            return baixar(url, destino)
        except HTTPError as erro:
            if erro.code not in (500, 502, 503, 504) or erro.headers.get("Retry-After"):
                raise
            causa = str(erro)
        except (TransferenciaIncompleta, URLError, TimeoutError, ConnectionError, HTTPException) as erro:
            causa = str(erro)
        print(f"Coleta de {destino.name}: tentativa {tentativa}/{tentativas}: {causa}", flush=True)
        if tentativa == tentativas:
            raise TransferenciaIncompleta(f"Coleta não concluída: {destino.name}: {causa}")
        time.sleep(60 * tentativa)

def copia_valida(caminho, metadados, url):
    if not metadados or metadados.get("url") != url or not caminho.is_file():
        return False
    if caminho.stat().st_size != metadados.get("bytes") or caminho.stat().st_size == 0:
        return False
    digest = hashlib.sha256()
    with caminho.open("rb") as arquivo:
        for bloco in iter(lambda: arquivo.read(1024 * 1024), b""):
            digest.update(bloco)
    return digest.hexdigest() == metadados.get("sha256")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--atualizar", action="store_true", help="Baixar nova versão, mesmo se houver cópia local íntegra")
    args = parser.parse_args()
    relatorio = Path("reports/fontes.json")
    relatorio.parent.mkdir(exist_ok=True)
    manifesto = json.loads(relatorio.read_text(encoding="utf-8")) if relatorio.exists() else {}
    for nome, url in FONTES.items():
        destino = Path("data/raw") / nome
        if not args.atualizar and copia_valida(destino, manifesto.get(nome), url):
            print(f"{nome}: reutilizando cópia local íntegra", flush=True)
            continue
        print(f"{nome}: iniciando coleta oficial", flush=True)
        manifesto[nome] = baixar_com_tentativas(url, destino)
        temporario = relatorio.with_suffix(".tmp")
        temporario.write_text(json.dumps(manifesto, indent=2, ensure_ascii=False), encoding="utf-8")
        temporario.replace(relatorio)
        print(f"{nome}: {manifesto[nome]['bytes']} bytes recebidos", flush=True)

if __name__ == "__main__":
    main()
