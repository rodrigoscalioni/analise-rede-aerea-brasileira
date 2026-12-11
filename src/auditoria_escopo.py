"""Discrimina os indicadores domésticos por critérios de inclusão."""
import json
from collections import defaultdict, Counter
from pathlib import Path
from src.aeroportos import ler
from src.consolidacao import inteiro
from src.perfil import normalizar

def auditar(linhas):
    grupos = defaultdict(Counter)
    for r in linhas:
        ano = inteiro(r["ANO"])
        if not 2015 <= ano <= 2025 or normalizar(r["NATUREZA"]) not in {"DOMESTICO","DOMESTICA"}:
            continue
        tipo = normalizar(r["GRUPO DE VOO"]) or "AUSENTE"
        ops = inteiro(r["DECOLAGENS"]) if r["DECOLAGENS"] else None
        pax = inteiro(r["PASSAGEIROS PAGOS"]) if r["PASSAGEIROS PAGOS"] else None
        gratuitos = inteiro(r["PASSAGEIROS GRATIS"]) if r["PASSAGEIROS GRATIS"] else None
        a,b = (r[f"AEROPORTO DE {lado} SIGLA"].upper() for lado in ("ORIGEM","DESTINO"))
        if ops is None: classe = "decolagens_ausentes"
        elif not ops: classe = "decolagens_zero"
        elif pax is None: classe = "passageiros_pagos_ausentes"
        elif not a or not b: classe = "codigo_ausente"
        elif a == b: classe = "mesmo_aeroporto"
        elif not pax: classe = "passageiros_pagos_zero"
        else: classe = "decolagens_e_passageiros_pagos_positivos"
        g = grupos[(ano,tipo,classe)]
        g["registros"] += 1
        g["decolagens_informadas"] += ops or 0
        g["passageiros_pagos_informados"] += pax or 0
        g["passageiros_gratis_informados"] += gratuitos or 0
        g["registros_sem_passageiros_gratis"] += gratuitos is None
    return [{"ano":a,"grupo_voo":t,"classe":c,**v} for (a,t,c),v in sorted(grupos.items())]

def main():
    p = json.loads(Path("reports/perfil.json").read_text(encoding="utf-8"))["Dados_Estatisticos.csv"]
    resultado = auditar(ler(Path("data/raw/Dados_Estatisticos.csv"),p))
    selecionados = [v for v in resultado if v["grupo_voo"] in {"REGULAR","REGULARES"} and v["classe"]=="decolagens_e_passageiros_pagos_positivos"]
    e = json.loads(Path("reports/exploracao.json").read_text(encoding="utf-8"))
    for ano, ref in e.items():
        grupo = [v for v in selecionados if v["ano"]==int(ano)]
        for campo, ref_campo in [("decolagens_informadas","operacoes"),("passageiros_pagos_informados","passageiros_pagos")]:
            if sum(v[campo] for v in grupo)!=ref[ref_campo]:
                raise ValueError(f"Auditoria não reconciliada: {ano} {campo}")
    Path("reports/auditoria_escopo.json").write_text(json.dumps(resultado,ensure_ascii=False,indent=2),encoding="utf-8")

if __name__=="__main__":
    main()
