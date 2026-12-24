# Relatório — 2026-12-24_cinthya-beneducci_despesas

Tipo `familia` · autor cinthya-beneducci · fechada em 2026-12-24

Renda do trabalho (Empregado), taxas administrativas, IPVA e emplacamento de veículo: 4 ajustes de série.

## Decisões (4: aceita 4)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | MOVER | **aceita** | 10 | 45005;47004 → 44001 | Empregado: o oficial classifica estes itens em Rendimento do Trabalho / Empregado em 2008 (cód. 55011 e 55040, '1.1.1 - Empregado') e em 2017 (cód. 55058 e 5504 |  | cinthya beneducci |
| p02 | MOVER | **aceita** | 4 | 34004;41001 → 34007 | Outros transporte: são taxas administrativas de veículo (transferência, habilitação, perícia, licenciamento), não impostos, e nenhuma outra folha descreve bem e |  | cinthya beneducci |
| p03 | MOVER | **aceita** | 2 | 34004 → 41001 | Impostos: o IPVA é imposto sobre a propriedade de veículos e está em 41001 em 2002, 2008, 2017 e 2024. Em 1987 e 1995 estava em 34004 (Manutenção de veículo). A |  | cinthya beneducci |
| p04 | MOVER | **aceita** | 18 | 34004;41001 → 34007 | Outros transporte: emplacamento e licença são taxas, não impostos, e ficam junto das demais taxas administrativas de veículo (34007). Em 1987 e 1995 estavam em  |  | cinthya beneducci |

## Efeito
- Itens do de-para que mudaram de grupo: 101
- Regras novas: 0 · pendências resolvidas: 1 · pendências criadas: 0
- Decisões estruturais aplicadas: nenhuma

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 34004 | Manutencao de veiculo proprio | 40 37 37 22 69 70 | 37 35 37 22 69 70 |
| 34007 | Outros transporte | 3 12 12 11 13 17 | 5 13 17 17 17 21 |
| 41001 | Impostos | 4 35 17 75 19 18 | 5 36 12 69 15 14 |
| 44001 | Empregado | 1 6 14 25 15 20 | 1 8 16 25 17 24 |
| 45005 | Transferencias transitorias | 10 15 21 26 9 16 | 10 15 21 26 8 14 |
| 47004 | Outros renda | 28 21 15 19 58 80 | 28 19 13 19 57 78 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 1 | INFO: 1

- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 8 pendências abertas/em onda
