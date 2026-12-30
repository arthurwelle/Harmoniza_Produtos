# Relatório — 2026-12-30_arthurwelle_recreacao-assistir-praticar

Tipo `taxonomia` · autor arthurwelle · fechada em 2026-12-30

Troca 38004 Diversões e esportes / 38005 Outras recreações por quatro grupos: assistir, praticar, mídia e jogos, outras. Leva a recreação do quadro de viagem 2024 para 38006.

## Decisões (7: aceita 6, rejeitada 1)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | CRIAR | **aceita** | 135 | 38004;38005;38006 → 38008 | Reúne o que o domicílio paga para assistir ou visitar, hoje espalhado entre 38004 e 38005 sem critério estável entre edições (pendência 2026-11-21_arthurwelle#q |  | arthur |
| p02 | CRIAR | **aceita** | 158 | 38004;38005 → 38009 | Separa a prática do espetáculo. A academia de 2024 (quadro 429) pesa 39% de 38004+38005 e explica o salto do grupo; a série de academia começa em 2002. |  | arthur |
| p03 | CRIAR | **aceita** | 87 | 38004;38005 → 38010 | Série de conteúdo gravado, de fita cassete (1987) a streaming (2024). Em 2024 o streaming é 27% de 38004+38005; misturado a outros itens a tendência some. |  | arthur |
| p04 | MOVER | **aceita** | 67 | 38004;38005 → 38006 | Série prevalece; o quadro de viagem 2024 fica inteiro em 38006 (salvo os itens de 34001). |  | arthur |
| p05 | UNIR | **aceita** | 58 | 38004 → 38005 | Sem 38004 não sobra grupo de nome enganoso. As pendências do Form sobre 38004/38005 ficam superadas: a fronteira entre os dois grupos deixa de existir. |  | arthur |
| p07 | CRIAR | **aceita** | 6 | 38004 → 38011 | A academia é 0,70 de 0,79 de Esporte e lazer ativo em 2024 e muda de quadro e de período de referência duas vezes. Em grupo próprio a quebra de coleta fica num  |  | arthur |
| p06 | REVISAR | **rejeitada** | 43 | 38005 →  | Ficam em Outras recreações nesta onda para não abrir outras famílias; corrigir numa onda própria. | Acho q vale um grupo para arma, porte e etc relacionado a armas de fogo | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 854
- Regras novas: 0 · pendências resolvidas: 15 · pendências criadas: 0
- Decisões estruturais aplicadas: 2026-12-30_arthurwelle_recreacao-assistir-praticar#p01, 2026-12-30_arthurwelle_recreacao-assistir-praticar#p02, 2026-12-30_arthurwelle_recreacao-assistir-praticar#p03, 2026-12-30_arthurwelle_recreacao-assistir-praticar#p05, 2026-12-30_arthurwelle_recreacao-assistir-praticar#p07 ⇒ PR com label `estrutural` e aprovação de outro membro

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 38004 | Diversoes e esportes | 34 54 58 51 34 61 | 0 0 0 0 0 0 |
| 38005 | Outras recreações | 21 24 38 45 73 139 | 26 27 31 32 32 32 |
| 38006 | Gastos com viagens | 22 26 27 37 72 50 | 21 26 27 37 72 117 |
| 38008 | Espetáculos, eventos e passeios | 0 0 0 0 0 0 | 16 17 19 23 26 34 |
| 38009 | Esporte e lazer ativo | 0 0 0 0 0 0 | 12 22 30 27 30 37 |
| 38010 | Mídia, streaming e jogos eletrônicos | 0 0 0 0 0 0 | 2 12 14 13 18 28 |
| 38011 | Academia | 0 0 0 0 0 0 | 0 0 2 1 1 2 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 2 | INFO: 1

- **ALERTA A01** 1 grupos com ano vazio sem regra de ausência estrutural (R4)
  - 38011[1987,1995]
- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 81 pendências abertas/em onda

## Commit sugerido
`onda 2026-12-30_arthurwelle_recreacao-assistir-praticar: 7 decisões (aceita 6, rejeitada 1)`
