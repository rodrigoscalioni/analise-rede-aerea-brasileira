from collections import Counter
import networkx as nx
from src.aeroportos import conciliar, indexar_cadastro, comparar

def test_uf_historica_nao_substituida_pelo_cadastro():
    cadastro = indexar_cadastro([{"CODIGO OACI":"SAAA","UF":"SP","MUNICIPIO":"Exemplo"}])
    r = conciliar("SAAA",Counter({("Nome","AM","NORTE"):2}),cadastro)
    assert r["regiao"] == "Norte"
    assert r["divergencia_cadastro"]
    assert r["correspondencias_cadastro"] == 1

def test_conflito_nao_inferido():
    r = conciliar("SAAA",Counter({("Nome","AM","NORTE"):2,("Outro","SP","SUDESTE"):1}),{})
    assert r["regiao"] is None
    assert r["nome_historico"] is None
    assert r["correspondencias_cadastro"] == 0

def test_regiao_incompativel_excluida():
    r = conciliar("SAAA",Counter({("Nome","AM","SUL"):1}),{})
    assert r["divergencia_regiao"]
    assert r["regiao"] is None

def test_comparacao_regional():
    g = nx.Graph()
    g.add_edge("A","B",operacoes=52,passageiros=10)
    g.add_edge("C","D",operacoes=52,passageiros=10)
    g.add_node("E")
    meta = {n:{"regiao":"Norte" if n in "AB" else "Sul"} for n in g}
    r = comparar(g,meta)
    assert r["aeroportos_agrupados"] == 4
    assert r["com_regiao_validada"] == 4
    assert r["ari_com_regioes"] == 1

def test_normaliza_nome_completo_do_estado():
    cadastro = indexar_cadastro([{"CODIGO OACI":"SAAA","UF":"São Paulo"}])
    r = conciliar("SAAA",Counter({("Nome","SP","SUDESTE"):1}),cadastro)
    assert r["uf_cadastro_normalizada"] == "SP"
    assert not r["divergencia_cadastro"]

def test_uf_desconhecida_nao_e_conflito_confirmado():
    cadastro = indexar_cadastro([{"CODIGO OACI":"SAAA","UF":"indeterminado"}])
    r = conciliar("SAAA",Counter({("Nome","SP","SUDESTE"):1}),cadastro)
    assert r["uf_cadastro_normalizada"] is None
    assert not r["divergencia_cadastro"]
