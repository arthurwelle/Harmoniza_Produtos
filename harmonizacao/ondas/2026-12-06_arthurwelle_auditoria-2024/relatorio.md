# Relatório — 2026-12-06_arthurwelle_auditoria-2024

Tipo `global` · autor arthurwelle · fechada em 2026-12-06

Auditoria do de-para de 2024 contra a classificação do IBGE e contra descrições iguais de 2017: dois erros pequenos (contrabaixo, softwares) e quatro atribuições conferidas e mantidas.

## Decisões (5: aceita 5)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | MOVER | **aceita** | 1 | 38001 → 38005 | Mesmo produto, mesmo quadro (424 = 43 de 2017); a diferença é só de grafia. | Arthur (2026-12-06), via conversa: aceitou as duas mudanças e os três MANTER como propostos. | arthur |
| p02 | MOVER | **aceita** | 2 | 37006 → 38001 | Segue a célula análoga de 2017 (R7). O nome do grupo 38001 não descreve bem software, mas a série fica comparável; renomear é outra discussão. | Arthur (2026-12-06), via conversa: aceitou as duas mudanças e os três MANTER como propostos. | arthur |
| p03 | MANTER | **aceita** | 4 | 33004;38001 →  | Seguir o análogo de 2017 (quadro de equipamentos esportivos). A classificação do IBGE mudou, mas a R8 manda manter o grupo. | Arthur (2026-12-06), via conversa: aceitou as duas mudanças e os três MANTER como propostos. | arthur |
| p04 | MANTER | **aceita** | 28 | 37003 →  | Mudar o grupo só em 2024 quebraria a série de 37003; mudar em todos os anos é decisão de taxonomia, fora desta onda. | Arthur (2026-12-06), via conversa: aceitou as duas mudanças e os três MANTER como propostos. | arthur |
| p05 | MANTER | **aceita** | 4 | 36010;38001 →  | Seguem o análogo de 2017. | Arthur (2026-12-06), via conversa: aceitou as duas mudanças e os três MANTER como propostos. | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 3
- Regras novas: 0 · pendências resolvidas: 0 · pendências criadas: 0
- Decisões estruturais aplicadas: nenhuma

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 33004 | Calcados e apetrechos | 48 44 54 73 54 59 | 48 44 54 73 54 59 |
| 36010 | Outras assistencia saude | 15 15 13 13 12 14 | 15 15 13 13 12 14 |
| 37003 | Outros cursos | 3 15 15 52 87 64 | 3 15 15 52 87 64 |
| 37006 | Outras educacao | 15 14 23 23 27 30 | 15 14 23 23 27 28 |
| 38001 | Brinquedos e jogos | 8 9 8 8 36 43 | 8 9 8 8 36 44 |
| 38005 | Outras recreacao etc | 29 29 43 71 84 150 | 29 29 43 71 84 151 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 1 | INFO: 1

- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 9 pendências abertas/em onda

## Commit sugerido
`onda 2026-12-06_arthurwelle_auditoria-2024: 5 decisões (aceita 5)`
