# Relatório — 2027-01-01_arthurwelle_outros-imoveis

Tipo `pendencia` · autor arthurwelle · fechada em 2027-01-01

40005 fica no consumo, como no IBGE; em 2002, seguro de vida e de acidentes pessoais (48007, 48008) saem de 40005 para 41006.

## Decisões (3: aceita 3)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | MANTER | **aceita** | 0 |  →  | Tirar 40005 do consumo quebraria a comparação com as tabelas do IBGE; o gasto é de casa de veraneio ou de segundo imóvel usado pela família. |  | arthur |
| p02 | MOVER | **aceita** | 2 | 40005 → 41006 | Seguro de vida e de acidentes pessoais estão em 41006 nas outras edições; em 2002 entravam no consumo como 40005. |  | arthur |
| p03 | REGRA | **aceita** | 0 |  →  | Sem a exceção, a R1 levaria luz e taxas de outros imóveis de todas as edições para 41006. |  | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 17
- Regras novas: 1 · pendências resolvidas: 1 · pendências criadas: 0
- Decisões estruturais aplicadas: 2027-01-01_arthurwelle_outros-imoveis#p03 ⇒ PR com label `estrutural` e aprovação de outro membro

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 40005 | Imoveis de uso ocasional | 9 10 12 16 23 25 | 9 10 10 16 23 25 |
| 41006 | Outras despesas | 9 14 15 19 13 14 | 9 14 17 19 13 14 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 2 | INFO: 1

- **ALERTA A01** 6 grupos com ano vazio sem regra de ausência estrutural (R4)
  - 36011[1987], 37007[1987], 38011[1987,1995], 44005[1987], 49001[1987,1995], 49002[1987,1995]
- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 7 pendências abertas/em onda

## Commit sugerido
`onda 2027-01-01_arthurwelle_outros-imoveis: 3 decisões (aceita 3)`
