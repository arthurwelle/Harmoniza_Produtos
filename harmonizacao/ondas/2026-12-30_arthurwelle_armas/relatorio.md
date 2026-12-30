# Relatório — 2026-12-30_arthurwelle_armas

Tipo `familia` · autor arthurwelle · fechada em 2026-12-30

Grupo próprio para armas de fogo, munição, porte e registro (38012); caça e pesca de 2017/2024 sai de brinquedos.

## Decisões (3: aceita 3)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | CRIAR | **aceita** | 14 | 38001;38005 → 38012 | Tira armas do resto (38005) e de brinquedos (38001, em 2017 e 2024) e dá uma série própria. Fica em Recreação, como no IBGE. | Arthur, conversa de 2026-12-30 (perguntas da onda): criar 38012; arma de caça fica com caça e pesca; taxa de manutenção fica em 41006. | arthur |
| p02 | MOVER | **aceita** | 2 | 38001 → 38009 | Série prevalece: caça e pesca é prática esportiva (ADR 0018), não brinquedo. | Arthur, conversa de 2026-12-30 (perguntas da onda): 'Sim, corrigir junto' (armas para 38012, caça e pesca para 38009). | arthur |
| p03 | MANTER | **aceita** | 6 | 38009;41006 →  | Arma de caça em 38012 quebraria a série em 2017. A taxa fora do consumo segue o IBGE. | Arthur, conversa de 2026-12-30 (perguntas da onda): 'Fica com caça e pesca' e 'Fica em 41006'. | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 53
- Regras novas: 0 · pendências resolvidas: 1 · pendências criadas: 0
- Decisões estruturais aplicadas: 2026-12-30_arthurwelle_armas#p01 ⇒ PR com label `estrutural` e aprovação de outro membro

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 38001 | Brinquedos e jogos | 8 9 8 8 17 25 | 8 9 8 8 15 23 |
| 38005 | Outras recreações | 26 27 31 32 32 32 | 23 24 28 29 32 32 |
| 38009 | Esporte e lazer ativo | 12 22 30 27 30 37 | 12 22 30 27 31 38 |
| 38012 | Armas de fogo, munição, porte e registro | 0 0 0 0 0 0 | 3 3 3 3 1 1 |
| 41006 | Outras despesas | 9 13 16 83 17 18 | 9 13 16 83 17 18 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 2 | INFO: 1

- **ALERTA A01** 2 grupos com ano vazio sem regra de ausência estrutural (R4)
  - 37007[1987], 38011[1987,1995]
- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 81 pendências abertas/em onda

## Commit sugerido
`onda 2026-12-30_arthurwelle_armas: 3 decisões (aceita 3)`
