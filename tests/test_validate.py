from datetime import date
from pathlib import Path

from minimo_que_arrasta_dados.calculo import linhas_cascata
from minimo_que_arrasta_dados.validate import (
    frescor_vencido,
    validar_linhas,
    validar_manifesto,
)

RAIZ = Path(__file__).resolve().parent.parent


def test_cascata_valida():
    assert validar_linhas(linhas_cascata()) == []


def test_pendente_com_valor_reprova():
    linhas = linhas_cascata()
    linhas[0] = {**linhas[0], "estado": "pendente"}
    assert validar_linhas(linhas)


def test_manifesto_e_frescor():
    manifesto = validar_manifesto(RAIZ / "data/raw/manifest.json")
    assert manifesto["validade_ate"] == "2027-02-28"
    assert frescor_vencido("2027-02-28", date(2027, 3, 1)) is True
    assert frescor_vencido("2027-02-28", date(2026, 12, 31)) is False
