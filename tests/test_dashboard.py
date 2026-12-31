from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
HTML = (RAIZ / "docs/index.html").read_text(encoding="utf-8")
JS = (RAIZ / "docs/app.js").read_text(encoding="utf-8")


def test_dashboard_hard_completo():
    for trecho in ["filtro-estado", "filtro-grupo", "busca", "kpis",
                   "grafico-barras", "cascata", "beneficios", "cenarios",
                   "distribuicao", "ranking", "tabela-dados", "detalhe",
                   "exportar-csv", "exportar-json", "vazio-tabela",
                   "estado-dados", "botao-recarregar"]:
        assert trecho in HTML, trecho
    for aba in ["geral", "cascata", "beneficios", "cenarios",
                "distribuicao", "detalhe", "metodologia"]:
        assert f'data-aba="{aba}"' in HTML
    assert "não publicado" in JS
