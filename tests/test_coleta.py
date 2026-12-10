import hashlib
import io
from urllib.error import HTTPError
import pytest
from src import coleta

class Resposta(io.BytesIO):
    status = 200
    def __init__(self, corpo, tamanho):
        super().__init__(corpo)
        self.headers = {"Content-Length": str(tamanho), "Content-Type": "text/csv"}
    def geturl(self):
        return "https://sistemas.anac.gov.br/dadosabertos/teste.csv"

def test_transferencia_incompleta_preserva_copia(tmp_path, monkeypatch):
    destino = tmp_path / "dados.csv"
    destino.write_bytes(b"anterior")
    monkeypatch.setattr(coleta, "urlopen", lambda *a, **k: Resposta(b"abc", 10))
    with pytest.raises(coleta.TransferenciaIncompleta):
        coleta.baixar("https://sistemas.anac.gov.br/teste", destino)
    assert destino.read_bytes() == b"anterior"
    assert not destino.with_suffix(".part").exists()

def test_coleta_e_reutilizacao(tmp_path, monkeypatch):
    destino = tmp_path / "dados.csv"
    url = "https://sistemas.anac.gov.br/teste"
    monkeypatch.setattr(coleta, "urlopen", lambda *a, **k: Resposta(b"abc", 3))
    meta = coleta.baixar(url, destino)
    assert meta["sha256"] == hashlib.sha256(b"abc").hexdigest()
    assert coleta.copia_valida(destino, meta, url)
    destino.write_bytes(b"xyz")
    assert not coleta.copia_valida(destino, meta, url)

def test_repeticao_limitada(tmp_path, monkeypatch):
    chamadas = []
    def falha(*a):
        chamadas.append(1)
        raise coleta.TransferenciaIncompleta("teste")
    monkeypatch.setattr(coleta, "baixar", falha)
    monkeypatch.setattr(coleta.time, "sleep", lambda _: None)
    with pytest.raises(coleta.TransferenciaIncompleta):
        coleta.baixar_com_tentativas("url", tmp_path / "dados.csv")
    assert len(chamadas) == 3

@pytest.mark.parametrize("codigo", [401, 403, 429])
def test_nao_insiste_em_restricao(tmp_path, monkeypatch, codigo):
    chamadas = []
    def falha(*a):
        chamadas.append(1)
        raise HTTPError("url", codigo, "restrição", {}, None)
    monkeypatch.setattr(coleta, "baixar", falha)
    with pytest.raises(HTTPError):
        coleta.baixar_com_tentativas("url", tmp_path / "dados.csv")
    assert len(chamadas) == 1
