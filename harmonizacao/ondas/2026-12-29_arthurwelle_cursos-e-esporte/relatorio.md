# Relatório — 2026-12-29_arthurwelle_cursos-e-esporte

Tipo `pendencia` · autor arthurwelle · fechada em 2026-12-29

Devolve a Outros cursos dez células de curso livre que estavam em Outras educação e cria o grupo Aulas de esporte e atividade física (37007) com 72 células de 1995 a 2024, com exceção R1 para os códigos genéricos 1987:4302 e 2002:49040.

## Decisões (4: aceita 4)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | MOVER | **aceita** | 10 | 37006 → 37003 | A série de Outros cursos perde e a de Outras educação ganha valor conforme a edição por efeito de classificação herdada da base. Pôr o mesmo curso no mesmo grup | Arthur pediu na conversa de 2026-12-29 a onda das células de curso fora do lugar (a lista de 12 incluía capoeira 2002:49058 e canoagem 2024:429021, que vão para | arthur |
| p02 | CRIAR | **aceita** | 72 | 37003;37006 → 37007 | As aulas de esporte crescem num ritmo diferente dos cursos e, em 2024, passaram a ser perguntadas no quadro da academia; dentro de 37003 essa mudança de quadro  | Arthur pediu separar as aulas de esporte agora (conversa de 2026-12-29), com a fronteira do quadro 29 de 2024 (inclui dança, balé, ioga, pilates e xadrez) e o g | arthur |
| p03 | REGRA | **aceita** | 0 |  →  | Sem a exceção, a R1 estrita impede separar aulas de esporte de cursos em qualquer edição por causa de um código genérico de 1987. A junção não é absurda no sent | Arthur escolheu a exceção R1 nas duas células genéricas, ciente de que 37007 fica sem dado em 1987 (conversa de 2026-12-29); aprovação como dono do projeto. | arthur |
| p04 | REGRA | **aceita** | 0 |  →  | Mesmo caso de p03: código genérico de 2002 que impediria a separação em todas as edições. Em 2008 o IBGE desfez a junção (49059-49064 só esporte), sinal de que  | Arthur escolheu a exceção R1 nas duas células genéricas, ciente de que 37007 fica subestimado em 2002 (conversa de 2026-12-29); aprovação como dono do projeto. | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 102
- Regras novas: 2 · pendências resolvidas: 1 · pendências criadas: 0
- Decisões estruturais aplicadas: 2026-12-29_arthurwelle_cursos-e-esporte#p02, 2026-12-29_arthurwelle_cursos-e-esporte#p03, 2026-12-29_arthurwelle_cursos-e-esporte#p04 ⇒ PR com label `estrutural` e aprovação de outro membro

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 37003 | Outros cursos | 3 15 15 52 87 64 | 3 11 13 40 70 39 |
| 37006 | Outras educacao | 14 15 23 23 21 23 | 14 15 20 22 17 19 |
| 37007 | Aulas de esporte e atividade fisica | 0 0 0 0 0 0 | 0 4 5 13 21 29 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 2 | INFO: 1

- **ALERTA A01** 1 grupos com ano vazio sem regra de ausência estrutural (R4)
  - 37007[1987]
- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 13 pendências abertas/em onda

## Commit sugerido
`onda 2026-12-29_arthurwelle_cursos-e-esporte: 4 decisões (aceita 4)`
