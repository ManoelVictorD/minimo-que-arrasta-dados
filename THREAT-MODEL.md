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
