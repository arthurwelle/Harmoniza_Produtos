# Relatório — 2026-12-24_cinthya-beneducci_saude-materiais-e-remedios

Tipo `familia` · autor cinthya-beneducci · fechada em 2026-12-24

Material de tratamento e remédios: 7 ajustes de células de 1987 a 2017 alinhados ao cadastro e ao tradutor oficial de 2008 e 2017.

## Decisões (7: aceita 7)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | MOVER | **aceita** | 2 | 36001 → 36009 | Material de tratamento: o oficial classifica o mesmo produto nessa faixa em 2008 (cód. 29307, '6.9 - Material de tratamento') e em 2017 (cód. 29034, Nivel_4 'Ma |  | cinthya beneducci |
| p02 | MOVER | **aceita** | 1 | 36001 → 36009 | Material de tratamento: em 2008 o mesmo conjunto (cód. 29311) está na faixa '6.9 - Material de tratamento' e o Tradutor 2017 classifica o cód. 29039 com Nivel_4 |  | cinthya beneducci |
| p03 | MOVER | **aceita** | 3 | 36009 → 36001 | Remédios: o oficial classifica VASELINA em Remédios em 2008 (cód. 29026, '6.1 - Remédios') e em 2017 (cód. 29019, Nivel_4 'Remedios'). Em 1987, 1995 e 2002 os 3 |  | cinthya beneducci |
| p04 | MOVER | **aceita** | 1 | 36009 → 36001 | Remédios: o produto está no mesmo conjunto de VASELINA (2008 cód. 29026; 2017 cód. 29019), classificado pelo oficial em Remédios. Em 2002 a célula estava em 360 |  | cinthya beneducci |
| p05 | MOVER | **aceita** | 2 | 36009 → 36001 | Remédios: o oficial classifica CANFORA em Remédios em 2008 (cód. 29044) e 2017 (cód. 29059). Em 1995 e 2002 está em 36009. |  | cinthya beneducci |
| p06 | MOVER | **aceita** | 2 | 36009 → 36001 | Remédios: o oficial classifica ENXOFRE em Remédios em 2008 (cód. 29300). Em 1995 e 2002 está em 36009; 2008 já está correto. |  | cinthya beneducci |
| p07 | MOVER | **aceita** | 4 | 36010 → 36005 | Tratamento ambulatorial: o oficial 2008 classifica o código 42021 na faixa nomeada '6.5 - Tratamento médico e ambulatorial', que corresponde a 36005. As células |  | cinthya beneducci |

## Efeito
- Itens do de-para que mudaram de grupo: 32
- Regras novas: 0 · pendências resolvidas: 0 · pendências criadas: 0
- Decisões estruturais aplicadas: nenhuma

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 36001 | Remedios | 4 37 90 48 74 74 | 4 40 94 48 72 74 |
| 36005 | Tratamento ambulatorial | 3 3 8 13 15 15 | 4 4 9 14 15 15 |
| 36009 | Material de tratamento | 11 32 39 15 22 39 | 11 29 35 15 24 39 |
| 36010 | Outras assistencia saude | 15 15 13 13 12 14 | 14 14 12 12 12 14 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 1 | INFO: 1

- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 9 pendências abertas/em onda
