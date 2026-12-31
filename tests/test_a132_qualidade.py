"""A132: contrato de dados executavel sobre a superficie real."""

import csv
import io
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def _tabela(rel, delimitador=","):
    bruto = (RAIZ / rel).read_text(encoding="utf-8")
    return list(csv.DictReader(io.StringIO(bruto), delimiter=delimitador))


def test_contrato_recortes():
    linhas = _tabela("data/raw/recortes.csv")
    assert len(linhas) >= 6
    assert {l["status"] for l in linhas} <= {"publicado", "nao_publicado"}
    publicados = {l["recorte"]: l["valor"] for l in linhas if l["status"] == "publicado"}
    assert publicados["piso_2027"] == "1743"
    for linha in linhas:
        if linha["status"] != "publicado":
            assert linha["valor"] == "", linha
        assert linha["fonte"] and linha["data_fonte"], linha


def test_contrato_cascata_processada():
    linhas = _tabela("data/processed/cascata.csv", ";")
    assert len(linhas) >= 15
    assert {l["estado"] for l in linhas} == {"certo", "derivado", "cenario", "pendente"}
    for linha in linhas:
        if linha["estado"] == "pendente":
            assert linha["valor_centavos"] == "", linha
        assert linha["formula"] and linha["fonte"], linha


def test_contrato_manifesto_e_metricas():
    manifesto = json.loads((RAIZ / "data/raw/manifest.json").read_text(encoding="utf-8"))
    assert manifesto["validade_ate"] == "2027-02-28"
    assert len(manifesto["fontes"]) == 2
    metricas = json.loads((RAIZ / "data/processed/metricas.json").read_text(encoding="utf-8"))
    assert metricas["resumo"]["piso_centavos"] == 174300
    assert metricas["resumo"]["inpc_data"] == "2027-01-12"
    assert metricas["resumo"]["por_estado"]["pendente"] >= 5
