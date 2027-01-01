# Relatório — 2026-12-31_arthurwelle_titulo-quadro-54-1995

Tipo `global` · autor arthurwelle · fechada em 2026-12-31

Título do quadro 54 de 1995 (sem dados) vai para Impostos, como o título do quadro 53.

## Decisões (1: aceita 1)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | MOVER | **aceita** | 1 | 47004 → 41001 | Sem valor, a escolha só afeta cor e documentação; seguir o título do quadro 53 de 1995 mantém os títulos de quadro de rendimento e dedução juntos. | Arthur, conversa de 2026-12-31: 'faça todas as pendências listadas acima' (inclui 1995:5400). | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 1
- Regras novas: 0 · pendências resolvidas: 0 · pendências criadas: 0
- Decisões estruturais aplicadas: nenhuma

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 41001 | Impostos | 14 44 41 133 88 102 | 14 45 41 133 88 102 |
| 47004 | Outros renda | 12 18 16 19 23 36 | 12 17 16 19 23 36 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 2 | INFO: 1

- **ALERTA A01** 4 grupos com ano vazio sem regra de ausência estrutural (R4)
  - 36011[1987], 37007[1987], 38011[1987,1995], 44005[1987]
- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 81 pendências abertas/em onda

## Commit sugerido
`onda 2026-12-31_arthurwelle_titulo-quadro-54-1995: 1 decisões (aceita 1)`
