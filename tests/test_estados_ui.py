from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
HTML = (RAIZ / "docs/index.html").read_text(encoding="utf-8")
JS = (RAIZ / "docs/app.js").read_text(encoding="utf-8")


def test_estados_vazio_erro_carregando():
    assert "Nenhuma linha" in HTML
    assert "Carregando dados" in HTML
    assert "Dados carregados" in JS
