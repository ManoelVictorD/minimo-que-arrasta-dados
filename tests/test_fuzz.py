import random

from minimo_que_arrasta_dados.calculo import filtrar, linhas_cascata
from minimo_que_arrasta_dados.ingestao import ingerir_csv


def test_fuzz_filtros_e_csv():
    rng = random.Random(20261231)
    linhas = linhas_cascata()
    for _ in range(1000):
        estado = rng.choice(["todos", "certo", "derivado", "cenario", "pendente", "x"])
        busca = "".join(rng.choice("abcINSS ") for _ in range(rng.randrange(8)))
        resultado = filtrar(linhas, estado=estado, busca=busca)
        assert isinstance(resultado, list)
    for _ in range(200):
        try:
            ingerir_csv("".join(rng.choice("abc;\n") for _ in range(60)))
        except ValueError:
            pass
