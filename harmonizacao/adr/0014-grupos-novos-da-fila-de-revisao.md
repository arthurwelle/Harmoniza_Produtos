# 0014 — Grupos novos e convenções da fila de revisão de 2026-12

Onda: 2026-12-28_arthurwelle_fila-revisao · Decisões: #p10, #p11, #p13, #p19, #p26, #p30, #p32, #p42, #p50 · Status: aceita

## Contexto

A fila de revisão (página de celular) pediu nomes curtos para os grupos de alimentos. Nos comentários, o revisor pediu também mudanças de conteúdo. Seis delas exigem grupo novo. Duas pedem convenções que valem para todas as edições.

## Opções consideradas

Para cada grupo novo, a alternativa era manter o produto no residual onde ele estava. A IA conferiu se cada produto tem código próprio nas seis edições. Essa é a condição da R2 para criar a distinção.

## Decisão

Grupos novos, com código próprio em 1987, 1995, 2002, 2008, 2017 e 2024:

| Código sugerido | Grupo | Saem de |
|---|---|---|
| 38007 | Instrumentos musicais | 38001 Brinquedos e jogos, 38005 Outras recreações |
| 03119 | Outras laranjas | 03118 Outras frutas tropicais |
| 06202 | Tortas doces e salgadas | 06303 Biscoitos, 06201 Bolos, 06104 Pães |
| 11107 | Leite com sabor e achocolatado | 11106 Outros leites |
| 13211 | Outros vinagres | 13210 Outros condimentos, 13208 Vinagre de álcool |
| 16113 | Carne vegetal e proteína de soja | 05303 Outras massas, 05105 Outras farinhas, 05206 Flocos, 16103 |

Convenções:

1. **AGREGADO e cabeçalho de quadro.** Vão para o grupo residual ("Outros ...") do próprio quadro, sem ser forçados num produto. Nesta onda a regra só foi aplicada a dois cabeçalhos de 1987. As demais células ficam para uma onda própria (pendência aberta).
2. **Linha telefônica.** Fica em 32004 Eletrodomésticos em todas as edições. O IBGE 2008 a trata como aumento do ativo (42003). O revisor preferiu o uso mais recente: a linha deixou de ser um direito revendável. A documentação do grupo avisa o leitor.

## Motivos (IA)

- Os seis produtos têm código próprio nas seis edições, então a distinção é observável (R2).
- Nos residuais, eles ficavam misturados com produtos sem relação. Por exemplo: carne vegetal em "Outras massas", violino em "Brinquedos" e vinagre de maçã em "Vinagre de álcool" (1987/1995).
- Internet e linha telefônica tinham grupos diferentes em cada edição.

## Motivos (humanos)

Comentários de Arthur na fila de revisão, citados em `decisoes.csv` (itens `nome#...`, `2026-12-06_claude-ia#q1`, `2026-11-21_arthurwelle#q6` e `#q9`, e p11 da onda pendencias-formulario).

## Consequências

- **Grupos que perdem conteúdo.** 38001, 38005, 03118, 06303, 11106, 13210 e 42003. Nenhum fica vazio em nenhum ano.
- **Linha telefônica.** O valor que estava em 42003 em 2002 e 2008 passa a contar como consumo (Eletrodomésticos), contrariando o oficial.
- **Proposta p13 do PR #2 (Tales).** Ia no sentido oposto (linha em 42003) e fica superada.
- **Propostas absorvidas.** As propostas p05 e p06 do PR #2 entram nesta onda. A p07 entra só na parte das tortas.
