import pytest
from src.exploracao import explorar

def linha(a,b,ops,mes=1):
    return {"ano":2025,"mes":mes,"origem":a,"destino":b,"operacoes":ops,"passageiros_pagos":ops*10}

def test_soma_sentidos_e_preserva_isolados():
    r = explorar([linha("A","B",30),linha("B","A",30),linha("B","C",1)])["2025"]
    assert r["operacoes"] == 61
    assert r["rotas_direcionadas"] == 3
    assert r["sensibilidade"]["1"]["ligacoes"] == 2
    assert r["sensibilidade"]["1"]["media_trechos_maior_componente"] == pytest.approx(4/3)
    assert r["sensibilidade"]["52"]["ligacoes"] == 1
    assert r["sensibilidade"]["52"]["isolados"] == 1
    assert r["sensibilidade"]["52"]["fracao_pares_conectados"] == pytest.approx(1/3)

def test_rejeita_chave_repetida():
    with pytest.raises(ValueError):
        explorar([linha("A","B",1),linha("A","B",1)])
