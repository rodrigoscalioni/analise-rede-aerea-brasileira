from src.auditoria_escopo import auditar

def test_distingue_ausencia_de_zero_e_escopo():
    base={"ANO":"2025","NATUREZA":"DOMÉSTICA","GRUPO DE VOO":"REGULAR",
          "AEROPORTO DE ORIGEM SIGLA":"SAAA","AEROPORTO DE DESTINO SIGLA":"SBBB",
          "DECOLAGENS":"2","PASSAGEIROS PAGOS":"10","PASSAGEIROS GRATIS":"1"}
    linhas=[base,{**base,"DECOLAGENS":""},{**base,"DECOLAGENS":"0"},
            {**base,"PASSAGEIROS PAGOS":""},{**base,"GRUPO DE VOO":"NÃO REGULAR"},
            {**base,"NATUREZA":"INTERNACIONAL"}]
    r=auditar(linhas)
    assert sum(v["registros"] for v in r)==5
    assert len(r)==5
    assert sum(v["passageiros_gratis_informados"] for v in r)==5
    assert {"decolagens_ausentes","decolagens_zero","passageiros_pagos_ausentes"} <= {v["classe"] for v in r}
