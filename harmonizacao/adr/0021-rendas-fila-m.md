# 0021 — Rendas: PIS/FGTS, auxílios do empregador e benefícios por risco

Onda: 2026-12-30_arthurwelle_fila-m-rendas · Decisões: #p01, #p02, #p03, #p04 · Status: aceita (aprovação de outro membro dispensada pelo dono em 2026-12-30)

## Contexto

A Fila M (ADR 0017) mostrou rendas que trocam de grupo entre edições. PIS/PASEP, FGTS, rescisão e indenização
trabalhista estavam em 44001 Empregado, 45005 Transferências transitórias ou 47004 Outros renda conforme a edição.
Auxílios pagos pelo empregador (alimentação, transporte, moradia, fardamento, plano médico) estavam em 44001 até
2008 e em 47004 em 2017 e 2024. Auxílio-doença e acidente de trabalho passavam por 45001, 45002, 45005 e 47004.
O conceito "dedução" juntava deduções de 2008 que estavam metade em 41001 Impostos (quadro 54) e metade em 41006
Outras despesas (quadro 55).

## Decisão

1. Grupo novo 47005 PIS/PASEP, abono, FGTS, rescisão e indenização (família 47), com as células só desses itens.
2. Grupo novo 44005 Auxílios do empregador (alimentação, transporte, moradia e outros) (família 44).
3. Grupo novo 45006 Benefícios por doença, acidente e outros riscos (família 45).
4. O conceito "dedução" passa a "outras deduções"; as deduções de 2008 do quadro 55 vão para 41001, como as do
   quadro 54.

Códigos finais: ver grupos.csv (o fechar realoca se o sugerido já existir).

## Notas

- Benefícios por risco: em 2002, 2008 e 2017 o auxílio a pessoa com deficiência física vem no mesmo conceito. Não é
  benefício transitório. Auxílio-reclusão (2017, 2024) também entra.
- Auxílios: 2002:53046 traz auxílio-estiagem junto com auxílio-atividade, comunicação e fardamento (1 de 4 itens).
- Células mistas ficam onde estão: 2002:54045 (13º, férias, adicionais), 2002:54097 (agregado 13º, férias, FGTS e
  PIS), 2002:54034 (ação judicial com devoluções), 2008:54017 e 2017:54026 (adicionais com um auxílio),
  2008:55011 e 2017:55058 (ajuda de custo com ganho de viagem).
- Dedução como item só existe em 1987, 1995 e 2008. Em 2024 a dedução é coluna do registro de rendimento
  (V8501 nos outros rendimentos). Não é falha da harmonização.
- 45005 Transferências transitórias: nome antigo do grupo. Herança não é transitória; vai para 47004 Outros renda
  (veredicto do Arthur).

## Consequências

Mudam as séries de renda do trabalho (44), transferências (45) e outros rendimentos (47) em todas as edições. A
renda total não muda.
