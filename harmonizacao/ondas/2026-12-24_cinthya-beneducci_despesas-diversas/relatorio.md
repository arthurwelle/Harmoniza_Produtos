# Relatório — 2026-12-24_cinthya-beneducci_despesas-diversas

Tipo `familia` · autor cinthya-beneducci · fechada em 2026-12-24

Itens de 40006 (Outras despesas diversas) que ainda não tinham ido para o grupo certo: serviços para animais, papelaria, aluguel de aparelhos e apetrechos pessoais.

## Decisões (4: aceita 4)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | MOVER | **aceita** | 2 | 40006 → 48002 | Serviços para animais: transporte e funeral de animal doméstico são serviços para animais, como veterinário, banho e tosa, adestramento e hospedagem, que já est |  | cinthya beneducci |
| p02 | MOVER | **aceita** | 5 | 40006 → 37005 | Artigos escolares: fotocópia, pasta suspensa e cartão de aniversário, natal e postal são papelaria e material de escritório, do mesmo tipo dos itens que as outr |  | cinthya beneducci |
| p03 | MOVER | **aceita** | 3 | 40006 → 32005 | Consertos de artigos do lar: aluguel de botijão de gás e de cortador de grama é aluguel de aparelho de uso doméstico, o grupo em que os demais aluguéis de apare |  | cinthya beneducci |
| p04 | MOVER | **aceita** | 6 | 40006 → 33004 | Calçados e apetrechos: porta-óculos, chapéu e lente de contato colorida são apetrechos de uso pessoal, como boné, viseira e guarda-chuva, que as outras edições  |  | cinthya beneducci |

## Efeito
- Itens do de-para que mudaram de grupo: 19
- Regras novas: 0 · pendências resolvidas: 0 · pendências criadas: 0
- Decisões estruturais aplicadas: nenhuma

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 32005 | Consertos de artigos do lar | 24 83 92 177 227 234 | 24 83 94 178 227 234 |
| 33004 | Calcados e apetrechos | 48 44 54 73 54 59 | 50 44 55 74 55 60 |
| 37005 | Artigos escolares | 12 22 24 12 74 73 | 12 24 25 12 75 74 |
| 40006 | Outras despesas diversas | 25 18 19 16 12 11 | 23 16 15 13 9 9 |
| 48002 | Serviços para animais | 1 1 1 3 5 5 | 1 1 1 4 6 5 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 1 | INFO: 1

- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 8 pendências abertas/em onda
