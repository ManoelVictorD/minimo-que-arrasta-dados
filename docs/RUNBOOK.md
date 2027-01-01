# Mínimo que Arrasta em Dados: operação até o INPC sair

## Calendário que manda neste painel

O Decreto 13.219, de 23/12/2026, fixa o salário mínimo em R$ 1.743 a
partir de 01/01/2027. O INPC acima do piso só sai em 12/01/2027, e é
ele que fecha INSS, BPC, MEI e seguro-desemprego. Até lá, o painel
separa certo, derivado com fórmula, cenário hipotético de 0%, 2% e 4%
e pendente sem valor. Recorte válido até 28/02/2027. O dia crítico da
operação é 12/01/2027: é quando pendente vira número, ou vira erro
publicado se alguém antecipar o índice.

## Subida e reprodução do painel

O painel é estático em `docs/`, gerado pelo pipeline Python. Para
reproduzir do zero: `python scripts/reproduzir.py`, que regenera dados
em `data/processed/`, relatório e painel do mesmo núcleo em
`src/minimo_que_arrasta_dados/`. Antes de publicar, `python -m pytest -q`
e a conferência das sete visões no navegador, com filtros de estado do
número, grupo e busca cruzando KPIs, ranking e tabela exportável. A
publicação é o GitHub Pages a partir da main; CI verde no HEAD é
pré-requisito, incluindo ruff, mypy, axe e regressão visual.

## Saúde e frescor

O workflow `.github/workflows/frescor-dados.yml` roda semanalmente,
cron `17 9 * * 1`, e o gate de `scripts/check_frescor.py` reprova
quando a validade de 28/02/2027 vencer. Uptime vigia o painel no ar e
abre issue se ele cair. Saúde de conteúdo se lê em
https://manoelvictord.github.io/minimo-que-arrasta-dados/ : piso de
R$ 1.743 como certo, pendentes exibidos como não publicado e fora dos
gráficos de valor, cenário sempre rotulado como hipótese. Se qualquer
benefício aparecer com valor final antes do INPC, isso é defeito
bloqueante de conteúdo, mesmo com HTTP 200.

## Diagnóstico por sintoma

Número de benefício diferente entre tabela e cartão: o cálculo tem
fonte única em `src/minimo_que_arrasta_dados/calculo.py`, então
divergência aponta dado processado velho; rode
`python scripts/reproduzir.py` e confira o diff de
`data/processed/metricas.json`. Ingestão recusando arquivo novo: o
cabeçalho é fechado e a validação de estado fica em
`src/minimo_que_arrasta_dados/validate.py`; erro nomeado ali é o
contrato funcionando, não defeito. CSV exportado executando fórmula:
a neutralização de célula perigosa é testada, procure regressão em
`tests/test_report.py`. Tabela larga estourando no celular: o
contêiner rolável focável de `docs/styles.css` é a contenção aprovada,
com matriz de larguras em `tests/test_regressao_overflow_320_2026_12_21.py`.

## Rollback

Rollback é reverter o commit na main e republicar o painel pelo
Pages, regenerando `data/processed/` do núcleo revertido com
`python scripts/reproduzir.py`. Não há banco nem conta de usuário para
restaurar. Se o erro publicado foi valor de benefício, a volta vem com
correção explícita no painel e registro no `CHANGELOG.md`, porque
folha e contribuição podem ter sido montadas sobre o número errado.
Resumo em `docs/ROLLBACK.md`.

## Quem chamar e o que nunca fazer

Dúvida e erro pelas issues do repositório, trazendo fonte e data se
for dado novo. Vulnerabilidade pelo canal privado de `SECURITY.md`,
com resposta inicial em até 7 dias. A decisão de incorporar o INPC,
mudar cenário ou aposentar o recorte é do mantenedor, dono do
repositório. Na ausência dele, ninguém preenche pendente com estimativa
de mercado: o estado seguro é pendente visível, fórmula ao lado do
derivado e o aviso de conferir o oficial antes de pagar ou cobrar.
