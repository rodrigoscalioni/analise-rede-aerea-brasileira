import csv
import pytest
from src.perfil import perfil
from src.consolidacao import CAMPOS, consolidar, inteiro

def base(tmp_path, extras=()):
    caminho = tmp_path / "base.csv"
    colunas = [v[0] for v in CAMPOS.values()]
    with caminho.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(colunas)
        for mes in range(1,13):
            w.writerow([2025,mes,"Doméstico","Regular","SAAA","SBBB","BRASIL","BRASIL",2,20])
        w.writerows(extras)
    return caminho

def test_consolida_sem_deduplicar(tmp_path):
    a = base(tmp_path, [[2025,1,"Doméstico","Regular","SAAA","SBBB","BRASIL","BRASIL",2,20],
                        [2025,1,"Doméstico","Regular","SBBB","SAAA","BRASIL","BRASIL",1,10],
                        [2025,1,"Doméstico","Regular","SAAA","SBBB","BRASIL","BRASIL",1,0]])
    rotas, r = consolidar(a, perfil(a), 2025, 2025)
    assert rotas[(2025,1,"SAAA","SBBB")] == [4,40]
    assert rotas[(2025,1,"SBBB","SAAA")] == [1,10]
    assert r["contagens"]["operacoes"] == 27
    assert r["contagens"]["sem_passageiros_pagos"] == 1

def test_rejeita_valor_invalido():
    for valor in ("", "-1", "1.5"):
        with pytest.raises(ValueError):
            inteiro(valor)

def test_rejeita_pais_incompativel(tmp_path):
    a = base(tmp_path, [[2025,1,"Doméstico","Regular","SAAA","SBBB","BRASIL","CHILE",1,10]])
    with pytest.raises(ValueError, match="incompatível"):
        consolidar(a, perfil(a), 2025, 2025)

def test_rejeita_periodo_incompleto(tmp_path):
    a = base(tmp_path)
    with pytest.raises(ValueError, match="Cobertura"):
        consolidar(a, perfil(a), 2024, 2025)

def test_esquema_real_anac(tmp_path):
    a = base(tmp_path)
    texto = a.read_text(encoding="utf-8")
    cabecalho, resto = texto.split("\n", 1)
    from src.consolidacao import chave_campo
    cabecalho = ";".join(chave_campo(c).replace(" ", "_") for c in cabecalho.split(";"))
    a.write_text("Atualizado em: 2026-12-10\n" + cabecalho + "\n" + resto, encoding="utf-8")
    rotas, relatorio = consolidar(a, perfil(a), 2025, 2025)
    assert relatorio["campos"]["tipo"] == "GRUPO_DE_VOO"
    assert rotas[(2025,1,"SAAA","SBBB")] == [2,20]

def test_registros_sem_evidencia_de_operacao(tmp_path):
    a = base(tmp_path, [[2025,1,"Doméstico","Regular","SAAA","SCCC","BRASIL","BRASIL","",100],
                        [2025,1,"Doméstico","Regular","SAAA","SCCC","BRASIL","BRASIL",0,20],
                        [2025,1,"Doméstico","Regular","SAAA","SCCC","BRASIL","BRASIL",1,""]])
    rotas, r = consolidar(a, perfil(a), 2025, 2025)
    assert (2025,1,"SAAA","SCCC") not in rotas
    assert r["contagens"]["decolagens_ausentes"] == 1
    assert r["contagens"]["passageiros_em_registros_sem_decolagens"] == 120
    assert r["contagens"]["passageiros_ausentes"] == 1
