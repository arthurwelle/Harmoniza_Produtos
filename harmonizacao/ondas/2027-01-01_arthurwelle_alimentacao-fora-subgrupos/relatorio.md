# Relatório — 2027-01-01_arthurwelle_alimentacao-fora-subgrupos

Tipo `balde` · autor arthurwelle · fechada em 2027-01-01

Divide 16201 Alimentação fora do domicílio em seis subgrupos (16203 a 16208) com quatro exceções à R1; itens de 2024 dos quadros 385, 389 e 391 em revisão.

## Decisões (7: aceita 7)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | DIVIDIR | **aceita** | 587 | 16201 → 16203;16204;16205;16206;16207;16208 | Dá a série de refeição, salgado, bebida alcoólica e não alcoólica fora de casa; hoje o grupo único impede somar, por exemplo, cerveja dentro e fora do domicílio |  | arthur |
| p02 | REGRA | **aceita** | 0 |  →  | Sem a exceção, um item isolado juntaria dois subgrupos em todas as edições. |  | arthur |
| p03 | REGRA | **aceita** | 0 |  →  | Sem a exceção, um item isolado juntaria dois subgrupos em todas as edições. |  | arthur |
| p04 | REGRA | **aceita** | 0 |  →  | Sem a exceção, um item isolado juntaria dois subgrupos em todas as edições. |  | arthur |
| p05 | REGRA | **aceita** | 0 |  →  | Sem a exceção, um item isolado juntaria dois subgrupos em todas as edições. |  | arthur |
| p06 | MANTER | **aceita** | 0 |  →  | Já está separado. |  | arthur |
| p07 | REVISAR | **aceita** | 38 | 16204;16205;16206;16208 →  | Podem ser alimentos para casa; decidir numa onda da entrada de 2024. |  | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 1533
- Regras novas: 4 · pendências resolvidas: 1 · pendências criadas: 1
- Decisões estruturais aplicadas: 2027-01-01_arthurwelle_alimentacao-fora-subgrupos#p01, 2027-01-01_arthurwelle_alimentacao-fora-subgrupos#p02, 2027-01-01_arthurwelle_alimentacao-fora-subgrupos#p03, 2027-01-01_arthurwelle_alimentacao-fora-subgrupos#p04, 2027-01-01_arthurwelle_alimentacao-fora-subgrupos#p05 ⇒ PR com label `estrutural` e aprovação de outro membro

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 16201 | Alimentação fora do domicílio | 35 42 60 136 128 186 | 0 0 0 0 0 0 |
| 16203 | Refeições (almoço e jantar, caldos e sopas) | 0 0 0 0 0 0 | 3 3 7 10 10 11 |
| 16204 | Café, leite e chocolate | 0 0 0 0 0 0 | 2 3 3 13 8 10 |
| 16205 | Sanduíches, salgados e lanches | 0 0 0 0 0 0 | 3 5 8 16 6 12 |
| 16206 | Refrigerantes, sucos e outras bebidas não alcoólic | 0 0 0 0 0 0 | 7 9 17 36 45 56 |
| 16207 | Cervejas, chopes e outras bebidas alcoólicas | 0 0 0 0 0 0 | 4 4 4 12 19 22 |
| 16208 | Outros alimentos fora do domicílio (doces, pães, f | 0 0 0 0 0 0 | 16 18 21 49 40 75 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 2 | INFO: 1

- **ALERTA A01** 6 grupos com ano vazio sem regra de ausência estrutural (R4)
  - 36011[1987], 37007[1987], 38011[1987,1995], 44005[1987], 49001[1987,1995], 49002[1987,1995]
- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 8 pendências abertas/em onda

## Commit sugerido
`onda 2027-01-01_arthurwelle_alimentacao-fora-subgrupos: 7 decisões (aceita 7)`
