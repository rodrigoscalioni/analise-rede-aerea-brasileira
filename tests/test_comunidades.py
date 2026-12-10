import networkx as nx
import pytest
from src.comunidades import indice_rand_ajustado, analisar, grafos_anuais

def test_rand_independe_rotulos():
    assert indice_rand_ajustado({"A":0,"B":0,"C":1},{"A":8,"B":8,"C":9}) == 1
    assert indice_rand_ajustado({"A":0,"B":0,"C":1,"D":1},{"A":0,"B":1,"C":0,"D":1}) == pytest.approx(-0.5)
    with pytest.raises(ValueError):
        indice_rand_ajustado({"A":0},{"B":0})

def test_comunidades_excluem_isolados_do_algoritmo():
    g = nx.Graph()
    for a,b in [("A","B"),("C","D")]:
        g.add_edge(a,b,operacoes=52,passageiros=100,meses={1,2})
    g.add_node("E")
    r = analisar(g,52)
    assert r["aeroportos"] == 5
    assert r["aeroportos_com_ligacoes"] == 4
    assert r["tamanhos_comunidades"] == [2,2]
    assert r["modularidade"] == pytest.approx(0.5)
    assert r["estabilidade"]["1.0"]["ari_medio_entre_sementes"] == 1
    assert r["distribuicao_meses_por_ligacao"] == {2:2}

def test_soma_direcoes_sem_duplicar_meses():
    linhas = [{"ano":2025,"mes":1,"origem":a,"destino":b,"operacoes":26,"passageiros_pagos":100}
              for a,b in [("A","B"),("B","A")]]
    g = grafos_anuais(linhas)[2025]
    assert g["A"]["B"]["operacoes"] == 52
    assert g["A"]["B"]["meses"] == {1}
