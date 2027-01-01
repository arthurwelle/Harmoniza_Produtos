# Relatório — 2027-01-01_arthurwelle_fecha-pendencias-q8-q9

Tipo `pendencia` · autor arthurwelle · fechada em 2027-01-01

Fecha duas pendências já resolvidas por trabalho na main (serviços do governo 2017×2024; deduções de 1995).

## Decisões (2: aceita 2)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | MANTER | **aceita** | 0 |  →  | A pergunta de como tratar esses grupos foi respondida pelas ADRs 0024 e 0025; não há célula a mover. | Arthur, conversa de 2027-01-01: "pode fechar q8 e q9". Aprovação de outro membro dispensada pelo dono em 2026-12-31. | arthur |
| p02 | MANTER | **aceita** | 8 | 41001;41002 →  | A incoerência apontada na pendência não existe mais. | Arthur, conversa de 2027-01-01: "pode fechar q8 e q9". Aprovação de outro membro dispensada pelo dono em 2026-12-31. | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 0
- Regras novas: 0 · pendências resolvidas: 2 · pendências criadas: 0
- Decisões estruturais aplicadas: nenhuma

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 41001 | Impostos | 14 45 41 133 88 102 | 14 45 41 133 88 102 |
| 41002 | Contribuicoes trabalhistas | 4 50 41 44 9 9 | 4 50 41 44 9 9 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 2 | INFO: 1

- **ALERTA A01** 6 grupos com ano vazio sem regra de ausência estrutural (R4)
  - 36011[1987], 37007[1987], 38011[1987,1995], 44005[1987], 49001[1987,1995], 49002[1987,1995]
- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 79 pendências abertas/em onda

## Commit sugerido
`onda 2027-01-01_arthurwelle_fecha-pendencias-q8-q9: 2 decisões (aceita 2)`
