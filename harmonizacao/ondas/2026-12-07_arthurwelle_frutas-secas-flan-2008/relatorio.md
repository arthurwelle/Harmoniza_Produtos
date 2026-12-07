# Relatório — 2026-12-07_arthurwelle_frutas-secas-flan-2008

Tipo `familia` · autor arthurwelle · fechada em 2026-12-07

Aplica as duas propostas adiadas da onda correcoes-2008-alimentos (p07, p08): frutas secas e pó para flan de 2008-2024 voltam aos grupos de 1987-2002.

## Decisões (2: aceita 2)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | MOVER | **aceita** | 3 | 12302 → 12202 | Mesmo produto e mesmo sufixo de código (quadro 67/69, 024); parte do salto de 12302 de 1% para 23% em 2008. | Arthur (2026-12-07), via conversa, sobre as propostas adiadas p07/p08 da onda correcoes-2008-alimentos: 'aplique os dois'. | arthur |
| p02 | MOVER | **aceita** | 3 | 12302 → 12204 | Mesmo produto e mesmo sufixo de código; outra parte do salto de 12302. | Arthur (2026-12-07), via conversa, sobre as propostas adiadas p07/p08 da onda correcoes-2008-alimentos: 'aplique os dois'. | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 70
- Regras novas: 0 · pendências resolvidas: 0 · pendências criadas: 0
- Decisões estruturais aplicadas: nenhuma

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 12202 | Doce de fruta | 5 5 7 12 17 17 | 5 5 7 13 18 18 |
| 12204 | Outros; Rapadura; Bombom; Chiclete; Chocolate em t | 26 29 39 57 72 71 | 26 29 39 58 73 72 |
| 12302 | Outros; Polpa de fruta; Gelatina; Mel de abelha | 3 4 4 13 14 14 | 3 4 4 11 12 12 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 1 | INFO: 1

- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 9 pendências abertas/em onda

## Commit sugerido
`onda 2026-12-07_arthurwelle_frutas-secas-flan-2008: 2 decisões (aceita 2)`
