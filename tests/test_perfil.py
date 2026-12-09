from src.perfil import perfil, normalizar

def test_normalizacao():
    assert normalizar("  Mês ") == "MES"

def test_perfil_preserva_repeticoes(tmp_path):
    arquivo = tmp_path / "dados.csv"
    arquivo.write_text("ANO;MÊS;NATUREZA\n2025;1;Doméstica\n2025;1;Doméstica\n", encoding="utf-8")
    resultado = perfil(arquivo)
    assert resultado["registros"] == 2
    assert resultado["meses_observados"] == {"2025": ["1"]}
    assert resultado["dominios"]["NATUREZA"] == {"Doméstica": 2}

def test_preambulo_anac(tmp_path):
    arquivo = tmp_path / "dados.csv"
    arquivo.write_text("Atualizado em: 2026-12-09\n\nANO;MÊS;NATUREZA DO VOO\n2025;1;Doméstica\n2025;2;Doméstica\n", encoding="utf-8-sig")
    resultado = perfil(arquivo)
    assert resultado["preambulo"] == ["Atualizado em: 2026-12-09", ""]
    assert resultado["registros"] == 2
    assert resultado["linhas_irregulares"] == 0
    assert resultado["meses_observados"] == {"2025": ["1", "2"]}

def test_linha_irregular_nao_e_aceita(tmp_path):
    arquivo = tmp_path / "dados.csv"
    arquivo.write_text("ANO;MÊS;NATUREZA\n2025;1;Doméstica\n2025;2;Doméstica\n2025;3\n", encoding="utf-8")
    # Delimitador inconsistente deve falhar ou ser contabilizado, nunca aceito.
    import csv
    try:
        resultado = perfil(arquivo)
    except csv.Error:
        return
    assert resultado["linhas_irregulares"] == 1
