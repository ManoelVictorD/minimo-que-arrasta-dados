# Design e identidade: Mínimo que Arrasta em Dados


## Contexto

O salário mínimo de R$ 1.743 a partir de 01/01/2027 arrasta INSS, BPC, MEI e seguro-desemprego, mas o INPC acima do piso só sai em 12/01/2027. A cascata mistura número certo com número pendente e quem paga ou recebe erra a conta. Este dashboard completo separa certo, derivado com fórmula, cenário hipotético e pendente sem valor inventado.

Fonte e data: Decreto 13.219, 23/12/2026; INPC previsto para 12/01/2027; recorte válido até 28/02/2027. Recorte declarado: o produto trabalha só com o que a fonte publica; o que a fonte não publica entra como não publicado, nunca como zero inventado. Frescor com validade declarada e gate que falha ao vencer, para ninguém usar regra vencida sem perceber.

## Regras do produto

- Certo: só o piso publicado no decreto.
- Derivado: conta direta sobre o piso com fórmula ao lado.
- Cenário: hipótese declarada de divisor ou percentual, nunca fato.
- Pendente: INPC e valores finais dos benefícios, valor null exibido como não publicado.
- Filtros de estado, grupo e busca cruzam KPIs, gráficos, ranking e tabela exportável.

## Stack e operação

Python 3.12 reproduzível, dados CSV e JSON versionados, dashboard estático em holerite pautado com sete visões, sem coleta de dado pessoal. Custo zero, código aberto MIT, português do Brasil, sem coleta de dado pessoal, sem segredo em código e sem rede desnecessária. Estados de carregamento, vazio e erro são tratados na interface; entrada extrema não quebra o fluxo e erro aparece em linguagem comum.

## Verificação

Testes automatizados, cobertura com piso medido, mutação dirigida quando o modelo a traz, fuzz de entradas, lint, typecheck, gate visual com console silencioso e acessibilidade, orçamento de performance e CI completo no GitHub. Detalhe executável em docs/MATRIZ-TESTES.md e vereditos em docs/ESPECIALISTAS.md.

## Arsenal aplicado: referência, decisão e evidência

Referências estudadas no arsenal de 851 referências (31/12/2026, incluindo a fila A108) e aplicadas neste produto. Referência é repertório, não molde: nenhum código foi copiado e a identidade é própria.

| Referência | Decisão que ela sustentou | Evidência no produto |
|---|---|---|
| apache/superset | Dashboard completo estilo Power BI profissional: abas, segmentações cruzadas, drill-down e tabela exportável. | Visões cascata, benefícios, cenários, distribuição e detalhe. |
| spiculedata/saiku | Uma definição de métrica servindo todas as superfícies: piso, derivados e pendentes com a mesma verdade. | Camada semântica do painel com fórmula declarada por indicador. |
| c3js/c3 | Série e comparativo como componente com escala declarada e alternativa em tabela. | Evolução do piso, cascata e barras por benefício. |
| bruin-data/dac | Painel como código: cenário e filtro versionados na URL, análise reproduzível. | Estado compartilhável e exportação CSV e JSON. |
| dbt-labs/metricflow | Métrica versionada com frescor: certo, derivado e pendente separados por definição, nunca misturados. | Qualidade e frescor declarados, INPC pendente até 12/01/2027. |
