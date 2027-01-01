# Relatório — 2027-01-01_arthurwelle_agregado-por-quadro

Tipo `pendencia` · autor arthurwelle · fechada em 2027-01-01

280 células AGREGADO nos seis anos. A maioria já está no grupo do tema do quadro. Doze mudam para que o mesmo quadro leve o AGREGADO ao mesmo grupo em todas as edições, seguindo o tradutor do IBGE onde ele existe; dois casos ficam para decisão; a r2 é precisada; registra-se a ausência do aluguel estimado em 1995.

## Decisões (11: aceita 11)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | MOVER | **aceita** | 3 | 34007 → 34001 | O AGREGADO do quadro 23 fica em Urbano nas seis edições, como o IBGE faz em 2008 e 2017; hoje muda de grupo em 2008. |  | arthur |
| p02 | MOVER | **aceita** | 2 | 34007 → 34004 | Mesmo quadro, mesmo grupo nas seis edições; o residual 34007 não é o tema do quadro. |  | arthur |
| p03 | MOVER | **aceita** | 2 | 34004 → 34007 | Coerência entre anos e com o IBGE; o AGREGADO de 1987 e 1995 estava em manutenção, que é o quadro 49/43. |  | arthur |
| p04 | MOVER | **aceita** | 2 | 36010 → 36001 | O AGREGADO de farmacêuticos é remédio nas edições com tradutor oficial; 1987 e 1995 ficam iguais às demais. Confiança média porque 1987 e 1995 não têm tradutor  |  | arthur |
| p05 | MOVER | **aceita** | 2 | 38001 → 38005 | O AGREGADO de um quadro com quatro temas não é brinquedo; vai para o residual do mesmo nível 1, como o IBGE faz em 2017. |  | arthur |
| p06 | MOVER | **aceita** | 1 | 41003 → 40006 | Segue a linha oficial; o AGREGADO de um quadro misto não é serviço bancário. |  | arthur |
| p07 | MANTER | **aceita** | 10 | 34004;34005;36001;37005;41003 →  | Mover essas células para um residual de outro tema ou para um grupo novo não aumenta a comparabilidade (R8). |  | arthur |
| p08 | MOVER | **aceita** | 3 | 38003 → 38005 | As duas linhas oficiais discordam. Opções: seguir cada tradutor (2008 → 38005, 2017 fica), pôr tudo em 38005 (r2) ou tudo em 38003 (tema do quadro). Apresentado | Arthur: 'p08 tudo em Outras recreações'. | arthur |
| p09 | MOVER | **aceita** | 2 | 31002 → 31007 | Opções: 31007 Outros serviços (r2: não forçar num produto), 31006 (linha oficial) ou manter. Recomendação: 31007, que não força a junção de energia e água nem e | Arthur: 'p09 Outros serviços'. | arthur |
| p10 | REGRA | **aceita** | 0 |  →  | Registra a ausência como estrutural (R5) e fecha a pendência 2026-11-21_arthurwelle#q5: o 31001 de 1995 só tem aluguel pago. |  | arthur |
| p11 | REGRA | **aceita** | 0 |  →  | Precisa a r2 para que as decisões desta onda e das próximas sigam um critério só. |  | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 18
- Regras novas: 2 · pendências resolvidas: 2 · pendências criadas: 0
- Decisões estruturais aplicadas: 2027-01-01_arthurwelle_agregado-por-quadro#p10, 2027-01-01_arthurwelle_agregado-por-quadro#p11 ⇒ PR com label `estrutural` e aprovação de outro membro

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 31002 | Energia eletrica | 1 1 1 3 4 4 | 1 1 1 3 3 3 |
| 31007 | Outros servicos etc | 12 25 27 29 31 32 | 12 25 27 29 32 33 |
| 34001 | Urbano | 12 20 25 17 21 26 | 12 20 25 18 22 27 |
| 34004 | Manutencao de veiculo proprio | 32 38 38 21 69 70 | 31 38 39 21 69 70 |
| 34005 | Aquisicao de veiculos | 14 21 21 24 26 30 | 14 21 21 24 26 30 |
| 34007 | Outros transporte | 7 11 16 18 16 20 | 8 11 15 17 15 19 |
| 36001 | Remedios | 4 43 94 48 71 73 | 5 44 94 48 71 73 |
| 36010 | Outras assistencia saude | 13 14 12 12 11 14 | 12 13 12 12 11 14 |
| 37005 | Artigos escolares | 14 16 24 12 74 74 | 14 16 24 12 74 74 |
| 38001 | Brinquedos e jogos | 6 8 7 7 13 16 | 6 8 7 7 12 15 |
| 38003 | Periodicos livros e revistas | 7 7 6 22 29 32 | 7 7 6 21 28 31 |
| 38005 | Outras recreações | 22 28 30 31 32 37 | 22 28 30 32 34 39 |
| 40006 | Outras despesas diversas | 20 14 14 11 9 9 | 20 14 14 12 9 9 |
| 41003 | Servicos bancarios | 4 10 13 18 17 17 | 4 10 13 17 17 17 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 2 | INFO: 1

- **ALERTA A01** 6 grupos com ano vazio sem regra de ausência estrutural (R4)
  - 36011[1987], 37007[1987], 38011[1987,1995], 44005[1987], 49001[1987,1995], 49002[1987,1995]
- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 77 pendências abertas/em onda

## Commit sugerido
`onda 2027-01-01_arthurwelle_agregado-por-quadro: 11 decisões (aceita 11)`
