import json

from minimo_que_arrasta_dados.build import construir


def test_build_gera_artefatos(tmp_path):
    (tmp_path / "docs").mkdir()
    dados = construir(tmp_path)
    assert dados["resumo"]["piso_centavos"] == 174300
    metricas = json.loads((tmp_path / "data/processed/metricas.json").read_text(encoding="utf-8"))
    assert metricas["resumo"]["inpc_data"] == "2027-01-12"
    assert (tmp_path / "data/processed/cascata.csv").exists()
    assert (tmp_path / "docs/data.js").read_text(encoding="utf-8").startswith("window.DADOS_MINIMO = ")
