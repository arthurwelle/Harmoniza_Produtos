# Relatório — 2027-01-01_arthurwelle_pendencias-finais

Tipo `pendencia` · autor arthurwelle · fechada em 2027-01-01

Arruma a família suína pelo conceito, tira itens de outras carnes dela, corrige dois itens sem lactose e fecha quatro pendências de coleta sem mudança.

## Decisões (10: aceita 10)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | MOVER | **aceita** | 22 | 07405;07506 → 08103 | Cada conceito num grupo só, nas seis edições. |  | arthur |
| p02 | MOVER | **aceita** | 14 | 07506;08103 → 07405 | Carnes frescas sem corte definido vão para o grupo de outras carnes suínas. |  | arthur |
| p03 | REGRA | **aceita** | 0 |  →  | Sem a exceção, a R1 levaria as vísceras para 07405. |  | arthur |
| p04 | MOVER | **aceita** | 12 | 07403;07506;08103 → 08102;07106;07501;07103;16103;16104 | Cada item no grupo do seu produto. |  | arthur |
| p05 | MOVER | **aceita** | 4 | 11304;12203 → 11302;12201 | Sem lactose segue o produto, como no resto do quadro. |  | arthur |
| p06 | MANTER | **aceita** | 2 | 11304 →  | Já seguem o produto. |  | arthur |
| p07 | MANTER | **aceita** | 1 | 31007 →  | A coleta é comparável; a diferença restante não vem da classificação. |  | arthur |
| p08 | MANTER | **aceita** | 0 |  →  | Separar por forma de aquisição é um recorte da análise, não um grupo de produto. |  | arthur |
| p09 | MANTER | **aceita** | 0 |  →  | A quebra vem de onde cada edição guarda o registro. |  | arthur |
| p10 | MANTER | **aceita** | 0 |  →  | A classificação está certa; incluir esses registros é decisão de construção da base de 2002. |  | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 94
- Regras novas: 1 · pendências resolvidas: 6 · pendências criadas: 0
- Decisões estruturais aplicadas: 2027-01-01_arthurwelle_pendencias-finais#p03 ⇒ PR com label `estrutural` e aprovação de outro membro

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 07103 | Carne não especificada | 3 2 8 3 5 6 | 3 2 8 3 6 7 |
| 07106 | Filé mignon | 1 1 1 2 2 2 | 1 1 1 2 3 3 |
| 07403 | Lombo | 3 3 4 4 5 5 | 3 3 4 4 4 4 |
| 07405 | Outras carnes suínas | 2 2 6 9 15 15 | 4 4 10 10 16 16 |
| 07501 | Mortadela | 1 2 2 3 3 3 | 1 2 2 4 4 4 |
| 07506 | Outras carnes suínas salgadas e embutidos | 16 17 17 19 26 27 | 13 14 13 14 17 17 |
| 08102 | Outras vísceras bovinas | 14 16 17 16 17 17 | 14 17 18 16 17 17 |
| 08103 | Vísceras suínas | 19 20 22 17 17 17 | 20 20 21 20 22 22 |
| 11302 | Leite fermentado | 1 1 1 3 3 3 | 1 1 1 3 4 4 |
| 11304 | Outros laticínios | 2 2 2 4 10 11 | 2 2 2 4 9 10 |
| 12201 | Doce a base de leite | 7 8 9 21 24 23 | 7 8 9 21 25 24 |
| 12203 | Sorvete | 2 2 2 6 10 10 | 2 2 2 6 9 9 |
| 16103 | Outros produtos alimentícios | 27 21 28 34 42 45 | 27 21 28 34 43 46 |
| 16104 | Refeição pronta | 21 31 61 108 137 130 | 21 31 61 108 137 131 |
| 31007 | Outros servicos etc | 12 25 27 29 32 33 | 12 25 27 29 32 33 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 2 | INFO: 0

- **ALERTA A01** 6 grupos com ano vazio sem regra de ausência estrutural (R4)
  - 36011[1987], 37007[1987], 38011[1987,1995], 44005[1987], 49001[1987,1995], 49002[1987,1995]
- **ALERTA A03** 5 linhas duplicadas exatas no de-para

## Commit sugerido
`onda 2027-01-01_arthurwelle_pendencias-finais: 10 decisões (aceita 10)`
