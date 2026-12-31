import pytest

from minimo_que_arrasta_dados.demo import dados_demo
from minimo_que_arrasta_dados.ingestao import ingerir_csv

CAB = "id;item;grupo;estado;valor_centavos;formula;fonte;vigencia\n"


def test_ingerir_csv_fechado():
    linhas = ingerir_csv(CAB + "x;Item;piso;certo;100;formula;fonte;2027-01-01\n")
    assert linhas[0]["valor_centavos"] == 100
    linhas = ingerir_csv(CAB + "y;Item;pendente;pendente;;formula;fonte;2027-01-12\n")
    assert linhas[0]["valor_centavos"] is None


def test_cabecalho_errado_reprova():
    with pytest.raises(ValueError):
        ingerir_csv("id;item\nx;Item\n")


def test_demo_mesma_cascata():
    dados = dados_demo()
    assert dados["resumo"]["piso_centavos"] == 174300
    assert len(dados["linhas"]) >= 15
