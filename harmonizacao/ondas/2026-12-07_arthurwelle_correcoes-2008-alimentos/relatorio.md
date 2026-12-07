# Relatório — 2026-12-07_arthurwelle_correcoes-2008-alimentos

Tipo `familia` · autor arthurwelle · fechada em 2026-12-07

Erros de atribuição herdados da base em 2008/2017 e copiados para 2024: linguiça em carne bovina e em salsicha, leite integral industrializado em leite fresco, achocolatado em laticínios, frutas secas e pó de flan em Outros. Mais vísceras como subgrupo de Carnes.

## Decisões (10: aceita 8, adiada 2)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | MOVER | **aceita** | 3 | 07208 → 07601 | Mesmo produto em todas as edições; 07601 cai de ~95% para ~28% do subgrupo em 2008 só por causa da atribuição. | Arthur (2026-12-07), via conversa: apontou os erros de linguiça, leite e chocolate em pó e pediu verificar e corrigir; pediu vísceras dentro de Carnes. | arthur |
| p02 | MOVER | **aceita** | 3 | 07503 → 07601 | Variante light do mesmo produto; salsicha é outro produto (R1). | Arthur (2026-12-07), via conversa: apontou os erros de linguiça, leite e chocolate em pó e pediu verificar e corrigir; pediu vísceras dentro de Carnes. | arthur |
| p03 | MOVER | **aceita** | 3 | 11103 → 11104 | O critério de 1987-2002 é fresco (in natura) × industrializado; 2008 passou a separar integral × desnatado. Fresco sobe de 2% para 58% do subgrupo em 2008 só po | Arthur (2026-12-07), via conversa: apontou os erros de linguiça, leite e chocolate em pó e pediu verificar e corrigir; pediu vísceras dentro de Carnes. | arthur |
| p04 | MOVER | **aceita** | 3 | 11103 → 11104 | Mesmo critério de p03. | Arthur (2026-12-07), via conversa: apontou os erros de linguiça, leite e chocolate em pó e pediu verificar e corrigir; pediu vísceras dentro de Carnes. | arthur |
| p05 | MANTER | **aceita** | 6 | 11103 →  | Já está no grupo certo; com p03/p04, 11103 fica só com leite in natura em todas as edições. | Arthur (2026-12-07), via conversa: apontou os erros de linguiça, leite e chocolate em pó e pediu verificar e corrigir; pediu vísceras dentro de Carnes. | arthur |
| p06 | MOVER | **aceita** | 3 | 11106 → 12301 | Mesmo produto; 12301 cai de ~68% para ~1% do subgrupo em 2008 só por causa da atribuição. | Arthur (2026-12-07), via conversa: apontou os erros de linguiça, leite e chocolate em pó e pediu verificar e corrigir; pediu vísceras dentro de Carnes. | arthur |
| p07 | MOVER | **adiada** | 3 | 12302 → 12202 | Mesmo produto e mesmo sufixo de código (quadro 67/69, 024); parte do salto de 12302 de 1% para 23% em 2008. | Achado da IA fora do pedido; aguarda confirmação do Arthur. | claude-ia |
| p08 | MOVER | **adiada** | 3 | 12302 → 12204 | Mesmo produto e mesmo sufixo de código; outra parte do salto de 12302. | Achado da IA fora do pedido; aguarda confirmação do Arthur. | claude-ia |
| p09 | MANTER | **aceita** | 3 | 12305 →  | O salto de Gelatina no % do subgrupo vem do denominador: o chocolate em pó saiu de 12301 em 2008 (p06) e 12302 inchou (p07, p08). | Arthur (2026-12-07), via conversa: apontou os erros de linguiça, leite e chocolate em pó e pediu verificar e corrigir; pediu vísceras dentro de Carnes. | arthur |
| p10 | RENOMEAR | **aceita** | 0 |  →  | Só hierarquia: nenhum item muda de grupo; os códigos 081xx ficam. | Arthur (2026-12-07), via conversa: apontou os erros de linguiça, leite e chocolate em pó e pediu verificar e corrigir; pediu vísceras dentro de Carnes. | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 151
- Regras novas: 0 · pendências resolvidas: 0 · pendências criadas: 0
- Decisões estruturais aplicadas: nenhuma

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 07208 | Outros Capa de filé; Carne não especificada; Carne | 18 15 26 26 31 31 | 18 15 26 25 30 30 |
| 07503 | Salsicha; Salsicha comum | 2 2 2 4 4 4 | 2 2 2 3 3 3 |
| 07601 | Linguiça | 6 4 3 2 2 2 | 6 4 3 4 4 4 |
| 08101 | Bovina Fígado | 3 3 3 3 4 4 | 3 3 3 3 4 4 |
| 08102 | Bovina Outras; Bucho; Língua | 14 15 16 16 17 17 | 14 15 16 16 17 17 |
| 08103 | Vísceras suínas | 19 21 22 15 15 15 | 19 21 22 15 15 15 |
| 08104 | Outras vísceras | 1 1 15 17 18 18 | 1 1 15 17 18 18 |
| 11103 | Leite de vaca fresco | 1 1 1 4 4 4 | 1 1 1 2 2 2 |
| 11104 | Leite de vaca pasteurizado | 2 1 1 5 6 6 | 2 1 1 7 8 8 |
| 11106 | Outros | 9 7 6 10 12 12 | 9 7 6 9 11 11 |
| 12301 | Chocolate em pó | 1 1 1 1 1 1 | 1 1 1 2 2 2 |
| 12305 | Gelatina | 1 1 1 3 3 3 | 1 1 1 3 3 3 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 1 | INFO: 1

- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 9 pendências abertas/em onda

## Commit sugerido
`onda 2026-12-07_arthurwelle_correcoes-2008-alimentos: 10 decisões (aceita 8, adiada 2)`
