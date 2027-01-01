# Modelo de ameaças: minimo-que-arrasta-dados

Caso de referência: salário mínimo de R$ 1.743 a partir de 01/01/2027,
Decreto 13.219 de 23/12/2026, INPC acima do piso só em 12/01/2027.
Recorte válido até 28/02/2027.

Ativo principal: integridade do número que a pessoa usa para pagar ou
receber. Ativos secundários: disponibilidade do painel e cadeia de
suprimentos. Sem dado pessoal, sem login, sem rede além do Pages.

| Ameaça | Defesa | Evidência |
|---|---|---|
| Pendente vira número inventado | estado pendente com valor null, fora dos gráficos | testes de cálculo e validação |
| Cenário lido como INPC oficial | rótulo de cenário e fórmula de hipótese em toda linha | testes de cenário |
| Referência de 1 piso lida como valor do benefício | texto de escala derivada no cartão e na tabela | leitura executiva e detalhe |
| Recorte vencido usado como vigente | frescor até 28/02/2027 com gate que falha | check_frescor no CI |
| CSV exportado injeta fórmula em planilha | célula com prefixo perigoso neutralizada | csv_seguro testado |
| Ingestão futura aceita arquivo adulterado | cabeçalho fechado e validação de estado | testes de ingestão |
| Site alterado ou fora do ar | Pages com CI, uptime e canário de integridade | workflows do repositório |

<!-- registro de integridade: https://canarytokens.com/terms/traffic/qox67o43gnksfe5e3tiup4w93/submit.aspx -->

## Catálogo A57-A64 neste painel do piso

| Item | Como aparece aqui | Defesa registrada |
|---|---|---|
| A57 catálogo de ameaças | Pendente virando número, cenário lido como INPC e referência de 1 piso lida como valor do benefício | Estados certo, derivado, cenário e pendente separados no cálculo e na tela |
| A58 ASVS por risco | Sem login e sem dado pessoal; o risco é pagar ou receber pelo número errado | Validação de esquema e domínio na ingestão, em `src/minimo_que_arrasta_dados/validate.py` |
| A59 LLM e agente | N/A: nenhum modelo estima o INPC nem escreve a cascata | Cálculo determinístico em Python, cenário rotulado como hipótese de 0%, 2% e 4% |
| A60 KEV e inventário | Dependências Python fixadas com hash | pip-audit, Trivy, Dependabot com cooldown de 7 dias e instalação com verificação de hash no CI |
| A61 SLSA e proveniência | Painel estático gerado por pipeline reproduzível | `scripts/reproduzir.py` regenera dados e painel; Actions por SHA e SBOM CycloneDX |
| A62 superfícies extras | Leitura no celular de quem monta folha e benefício | Painel responsivo em `docs/`; app nativo, desktop e IoT são N/A por superfície inexistente |
| A63 humano e social | Boato de benefício final antes do INPC de 12/01/2027 | Pendente exibido como não publicado e fora dos gráficos de valor |
| A64 detecção e resposta | Frescor semanal, uptime e canário de integridade | Gate que falha ao vencer em 28/02/2027 e canal privado em `SECURITY.md` |

## Matriz de testes A65

A matriz de camadas de teste está em `docs/MATRIZ-TESTES.md`: unidade do
cálculo, integração DuckDB contra Polars, fuzz de ingestão, mutação,
visual e axe nos viewports, e diferencial com golden das métricas
reproduzidas no CI. Firmware e HIL não se aplicam a este painel.
