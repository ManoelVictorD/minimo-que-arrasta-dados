from minimo_que_arrasta_dados.report import relatorio


def test_relatorio_separa_estados():
    texto = relatorio()
    assert "R$ 1.743,00" in texto
    assert "[pendente]" in texto and "[cenario]" in texto
    assert "12/01/2027" in texto or "2027-01-12" in texto
