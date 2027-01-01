# Relatório — 2027-01-01_arthurwelle_renda-nao-monetaria

Tipo `global` · autor arthurwelle · fechada em 2027-01-01

Grupos para a renda não monetária gravada no arquivo de rendas (aquisições e aluguel estimado líquido).

## Decisões (2: aceita 2)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | CRIAR | **aceita** | 5 |  → 49001 | Grupo próprio separa a renda não monetária da monetária em qualquer tabela por grupo. 2017:59003 (serviços dos registros SERVICO_NAO_MONETARIO, fora do total do | Arthur, conversa de 2027-01-01: 'Pode fazer a versão completa nos quatro anos'. | arthur |
| p02 | CRIAR | **aceita** | 4 |  → 49002 | O aluguel estimado líquido é a maior parte da renda não monetária e tem regra própria; grupo separado permite ver a renda não monetária sem ele, como nas séries | Arthur, conversa de 2027-01-01: 'Pode fazer a versão completa nos quatro anos'. | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 9
- Regras novas: 0 · pendências resolvidas: 0 · pendências criadas: 0
- Decisões estruturais aplicadas: 2027-01-01_arthurwelle_renda-nao-monetaria#p01, 2027-01-01_arthurwelle_renda-nao-monetaria#p02 ⇒ PR com label `estrutural` e aprovação de outro membro

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 49001 | Rendimento nao monetario: aquisicoes | 0 0 0 0 0 0 | 0 0 1 1 2 1 |
| 49002 | Rendimento nao monetario: aluguel estimado liquido | 0 0 0 0 0 0 | 0 0 1 1 1 1 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 2 | INFO: 1

- **ALERTA A01** 6 grupos com ano vazio sem regra de ausência estrutural (R4)
  - 36011[1987], 37007[1987], 38011[1987,1995], 44005[1987], 49001[1987,1995], 49002[1987,1995]
- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 81 pendências abertas/em onda

## Commit sugerido
`onda 2027-01-01_arthurwelle_renda-nao-monetaria: 2 decisões (aceita 2)`
