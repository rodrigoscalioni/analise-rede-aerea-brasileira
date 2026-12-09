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
