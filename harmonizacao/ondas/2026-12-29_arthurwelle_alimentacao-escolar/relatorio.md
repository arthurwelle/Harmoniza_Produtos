# Relatório — 2026-12-29_arthurwelle_alimentacao-escolar

Tipo `pendencia` · autor arthurwelle · fechada em 2026-12-29

Cria o grupo Alimentação escolar (16202) dentro de Alimentação fora do domicílio, com as 16 células de merenda e alimentação escolar das seis edições.

## Decisões (1: aceita 1)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | CRIAR | **aceita** | 16 | 16201;37001;37005;37006 → 16202 | O valor é quase todo não monetário (merenda recebida de graça) e mudou de quadro em 2017; por isso a série de 16201 perde cerca de R$ 5 a partir de 2017 e a de  | Arthur escolheu a opção C (grupo próprio dentro de Alimentação fora) na conversa de 2026-12-29, depois de ver os valores por edição. Como dono do projeto, dispe | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 27
- Regras novas: 0 · pendências resolvidas: 1 · pendências criadas: 0
- Decisões estruturais aplicadas: 2026-12-29_arthurwelle_alimentacao-escolar#p01 ⇒ PR com label `estrutural` e aprovação de outro membro

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 16201 | Alimentação fora do domicílio | 35 42 64 140 129 186 | 35 42 60 136 128 186 |
| 16202 | Alimentação escolar | 0 0 0 0 0 0 | 1 1 5 5 3 1 |
| 37001 | Cursos regulares | 5 7 7 5 8 9 | 4 7 7 5 8 9 |
| 37005 | Artigos escolares | 12 21 25 12 75 74 | 12 20 24 11 75 74 |
| 37006 | Outras educacao | 14 15 23 23 23 24 | 14 15 23 23 21 23 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 1 | INFO: 1

- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 14 pendências abertas/em onda

## Commit sugerido
`onda 2026-12-29_arthurwelle_alimentacao-escolar: 1 decisões (aceita 1)`
