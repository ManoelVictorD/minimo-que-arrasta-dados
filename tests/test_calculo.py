from minimo_que_arrasta_dados.calculo import (
    PISO_CENTAVOS,
    csv_seguro,
    filtrar,
    formatar_reais,
    linhas_cascata,
    ordenar,
    resumo,
)


def test_piso_certo_e_inpc_pendente():
    linhas = {l["id"]: l for l in linhas_cascata()}
    assert linhas["piso"]["valor_centavos"] == 174300
    assert linhas["piso"]["estado"] == "certo"
    assert linhas["inpc"]["valor_centavos"] is None
    assert linhas["inpc"]["estado"] == "pendente"


def test_beneficios_pendentes_com_referencia_derivada():
    linhas = {l["id"]: l for l in linhas_cascata()}
    for bid in ("inss", "bpc", "mei", "seguro-desemprego"):
        assert linhas[bid]["valor_centavos"] is None
        assert linhas[bid + "-referencia"]["valor_centavos"] == PISO_CENTAVOS
        assert linhas[bid + "-referencia"]["estado"] == "derivado"


def test_cenarios_declarados():
    linhas = {l["id"]: l for l in linhas_cascata()}
    assert linhas["cenario-inpc-0"]["valor_centavos"] == PISO_CENTAVOS
    assert linhas["cenario-inpc-4"]["valor_centavos"] == round(PISO_CENTAVOS * 1.04)
    assert "hipótese" in linhas["cenario-inpc-4"]["formula"]


def test_formatar_e_resumo():
    assert formatar_reais(174300) == "R$ 1.743,00"
    assert formatar_reais(None) == "não publicado"
    r = resumo()
    assert r["itens_arrastados"] == ["INSS", "BPC", "MEI", "Seguro-desemprego"]
    assert r["por_estado"]["certo"] == 1


def test_filtrar_ordenar_csv():
    linhas = linhas_cascata()
    assert all(l["estado"] == "pendente" for l in filtrar(linhas, estado="pendente"))
    assert filtrar(linhas, busca="inss")
    ordenadas = ordenar(linhas)
    assert ordenadas[0]["valor_centavos"] >= ordenadas[1]["valor_centavos"]
    texto = csv_seguro(linhas)
    assert "piso" in texto and "174300" in texto
