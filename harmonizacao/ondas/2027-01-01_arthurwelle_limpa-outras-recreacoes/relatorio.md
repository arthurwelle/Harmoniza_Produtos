# Relatório — 2027-01-01_arthurwelle_limpa-outras-recreacoes

Tipo `familia` · autor arthurwelle · fechada em 2027-01-01

Tira de 38005 fotografia, filmagem e óptica (grupo novo 38013), álbum e confete (R1, para 37005), prostituta (39005), disquete (38010) e passatempos (38003); motel, hotel e cartucho ficam.

## Decisões (8: aceita 8)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | CRIAR | **aceita** | 57 | 32004;38005 → 38013 | Fotografia é a maior parte de 38005 (de 26% a 71% do grupo conforme a edição) e tem série própria nas seis edições. Separá-la dá granularidade sem quebrar a R1  |  | arthur |
| p02 | MOVER | **aceita** | 5 | 38005 → 37005 | Hoje a série do álbum viola a R1: está em 38005 em cinco edições e em 37005 em 2008. |  | arthur |
| p03 | MOVER | **aceita** | 2 | 38005 → 37005 | Mesma violação da R1 do álbum. |  | arthur |
| p04 | MOVER | **aceita** | 6 | 38005 → 39005 | Serviço pessoal, não recreação; segue o tradutor de 2017 e põe as seis edições no mesmo grupo (R6). Confiança média porque 2008 diz o contrário. |  | arthur |
| p05 | MOVER | **aceita** | 5 | 38005 → 38010 | Mídia de gravação vai com as outras mídias. |  | arthur |
| p06 | MOVER | **aceita** | 4 | 38005 → 38003 | Oficial decisivo nas duas edições com tradutor; revista de passatempo é periódico. |  | arthur |
| p07 | MANTER | **aceita** | 11 | 38005 →  | O IBGE mantém na recreação nas duas edições; mover para serviços pessoais ou viagens contrariaria o oficial. |  | arthur |
| p08 | MANTER | **aceita** | 6 | 38005 →  | Sem destino melhor que respeite o oficial; alternativa seria 32004, junto do computador, contra o IBGE. |  | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 120
- Regras novas: 0 · pendências resolvidas: 1 · pendências criadas: 0
- Decisões estruturais aplicadas: 2027-01-01_arthurwelle_limpa-outras-recreacoes#p01 ⇒ PR com label `estrutural` e aprovação de outro membro

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 32004 | Eletrodomesticos | 101 126 153 157 140 158 | 100 125 151 155 138 156 |
| 37005 | Artigos escolares | 14 16 24 12 74 74 | 15 17 25 12 76 76 |
| 38003 | Periodicos livros e revistas | 7 7 6 21 28 31 | 7 7 7 22 29 32 |
| 38005 | Outras recreações | 22 28 30 32 34 39 | 10 16 18 20 24 28 |
| 38010 | Mídia, streaming e jogos eletrônicos | 3 13 15 15 19 29 | 3 14 16 16 20 30 |
| 38013 | Fotografia, filmagem e óptica | 0 0 0 0 0 0 | 11 10 10 11 7 8 |
| 39005 | Outras servicos pessoais | 13 19 25 26 29 31 | 14 20 26 27 30 32 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 2 | INFO: 1

- **ALERTA A01** 6 grupos com ano vazio sem regra de ausência estrutural (R4)
  - 36011[1987], 37007[1987], 38011[1987,1995], 44005[1987], 49001[1987,1995], 49002[1987,1995]
- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 76 pendências abertas/em onda

## Commit sugerido
`onda 2027-01-01_arthurwelle_limpa-outras-recreacoes: 8 decisões (aceita 8)`
