# Plano — 2027-01-01_arthurwelle_renda-nao-monetaria

Tipo: `global` · grupos: 31001 · células extras: —
· pendências: — · total de células no escopo: 34

## Por que esta onda agora (IA)
O arquivo de rendas só tinha renda monetária (e variação patrimonial); o rendimento não monetário do IBGE existia só
no RENDA_TOTAL dos moradores. Pedido do Arthur: um arquivo de rendas completo, nos quatro anos com aquisição não
monetária (2002, 2008, 2017, 2024). Os scripts 3 passam a gravar as linhas de renda não monetária com código próprio
(59001/590001 aquisições, 59002/590002 aluguel estimado líquido, 59003 serviços não monetários de 2017) e a origem em
Codigo_origem. Faltam grupos para essas células. Alternativa: pôr em 47004 Outros renda (mistura conceito); ou usar o
código do produto (misturaria grupos de consumo na renda, o problema que a ADR 0024 resolveu nas deduções).

## Por que esta onda agora (humano)
Arthur (2027-01-01): "Pode fazer a versão completa nos quatro anos" (toda a renda não monetária no arquivo de rendas).

## Hipóteses iniciais
Nenhum valor de despesa muda. O arquivo de rendas ganha linhas novas; as antigas não mudam.
