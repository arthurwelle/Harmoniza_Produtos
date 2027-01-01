# Relatório — 2026-12-31_arthurwelle_deducoes

Tipo `global` · autor arthurwelle · fechada em 2026-12-31

Deduções da renda com código próprio: códigos novos de 2002, 2017 e 2024 nos grupos de imposto e contribuição; IR de 1987 e 1995 e deduções de 1995 ajustados (ADR 0024).

## Decisões (6: aceita 6)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | ATRIBUIR | **aceita** | 18 |  → 41002 | Contribuição para a previdência pública descontada da renda é contribuição trabalhista, como a previdência paga por carnê (48xx) e as deduções de 1987 (5404) e  | Arthur, conversa de 2026-12-31: desenho das deduções com código próprio aceito ('Aceito as sugestões, outras deduções e aluguel'; 'Faça seu plano'; 'seguir com  | arthur |
| p02 | ATRIBUIR | **aceita** | 183 |  → 41001 | IR retido é imposto. "Outras" e a dedução de outros rendimentos seguem 2008 e o pedido do Arthur (todas as outras em 41001). | Arthur, conversa de 2026-12-31: desenho das deduções com código próprio aceito ('Aceito as sugestões, outras deduções e aluguel'; 'Faça seu plano'; 'seguir com  | arthur |
| p03 | MOVER | **aceita** | 5 | 47004 → 41001 | IR retido na fonte, carnê-leão e complementação do IR são imposto pago, não renda recebida. | Arthur, conversa de 2026-12-31: desenho das deduções com código próprio aceito ('Aceito as sugestões, outras deduções e aluguel'; 'Faça seu plano'; 'seguir com  | arthur |
| p04 | MOVER | **aceita** | 1 | 47004 → 41001 | Imposto pago, não renda. | Arthur, conversa de 2026-12-31: desenho das deduções com código próprio aceito ('Aceito as sugestões, outras deduções e aluguel'; 'Faça seu plano'; 'seguir com  | arthur |
| p05 | MOVER | **aceita** | 3 | 46001 → 41001;41002 | Dedução do aluguel é imposto ou contribuição pagos, não rendimento de aluguel. Decisão do Arthur em 2026-12-31. | Arthur, conversa de 2026-12-31: desenho das deduções com código próprio aceito ('Aceito as sugestões, outras deduções e aluguel'; 'Faça seu plano'; 'seguir com  | arthur |
| p06 | MOVER | **aceita** | 6 | 41002 → 41001 | Contribuição sindical e ISS são mais tributo do que previdência. Decisão do Arthur em 2026-12-31: todas as outras deduções em 41001. | Arthur, conversa de 2026-12-31: desenho das deduções com código próprio aceito ('Aceito as sugestões, outras deduções e aluguel'; 'Faça seu plano'; 'seguir com  | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 216
- Regras novas: 0 · pendências resolvidas: 0 · pendências criadas: 0
- Decisões estruturais aplicadas: nenhuma

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 41001 | Impostos | 9 35 13 133 18 17 | 14 44 41 133 88 102 |
| 41002 | Contribuicoes trabalhistas | 4 55 35 44 3 3 | 4 50 41 44 9 9 |
| 46001 | Aluguel de bens imoveis | 1 4 1 1 1 1 | 1 1 1 1 1 1 |
| 47004 | Outros renda | 17 19 16 19 23 36 | 12 18 16 19 23 36 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 2 | INFO: 1

- **ALERTA A01** 4 grupos com ano vazio sem regra de ausência estrutural (R4)
  - 36011[1987], 37007[1987], 38011[1987,1995], 44005[1987]
- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 81 pendências abertas/em onda

## Commit sugerido
`onda 2026-12-31_arthurwelle_deducoes: 6 decisões (aceita 6)`
