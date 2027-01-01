# Relatório — 2027-01-01_arthurwelle_retirada-liquida-2008

Tipo `global` · autor arthurwelle · fechada em 2027-01-01

Grupo da retirada líquida de aplicações de 2008 (linha nova do arquivo de rendas).

## Decisões (1: aceita 1)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | ATRIBUIR | **aceita** | 1 |  → 47003 | Mesmo grupo das linhas de origem; o Tipo separa a linha líquida das brutas. | Arthur, conversa de 2027-01-01: 'Pode fazer a versão completa nos quatro anos'. | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 1
- Regras novas: 0 · pendências resolvidas: 0 · pendências criadas: 0
- Decisões estruturais aplicadas: nenhuma

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 47003 | Aplicacoes de capital | 8 10 10 10 10 17 | 8 10 10 11 10 17 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 2 | INFO: 1

- **ALERTA A01** 6 grupos com ano vazio sem regra de ausência estrutural (R4)
  - 36011[1987], 37007[1987], 38011[1987,1995], 44005[1987], 49001[1987,1995], 49002[1987,1995]
- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 81 pendências abertas/em onda

## Commit sugerido
`onda 2027-01-01_arthurwelle_retirada-liquida-2008: 1 decisões (aceita 1)`
