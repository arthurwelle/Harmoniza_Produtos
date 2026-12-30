# 0018 — Recreação: assistir, praticar, mídia e outras

Onda: 2026-12-30_arthurwelle_recreacao-assistir-praticar · Decisões: #p01–#p07 · Status: aceita (aprovação de outro membro dispensada pelo dono em 2026-12-30)

## Contexto

38004 Diversões e esportes e 38005 Outras recreações não têm fronteira estável entre edições.

- Até 2008 os ingressos ficam em 38004. Em 2017 e 2024 a maioria vai para 38005: em 2024 são 69 linhas com "INGRESSO" em 38005 e 21 em 38004.
- Danceteria, boliche, museu e natação estão em 38004 até 2008 e em 38005 em 2017 e 2024.
- Caça e pesca, aparelhos de ginástica e CD/DVD se dividem entre os dois grupos dentro da mesma edição.
- Em 2024 a recreação do quadro de viagem (q421) caiu em 38004 e 38005. Nas outras edições ela está em 38006 Gastos com viagens. No mesmo quadro, SHOW (INGRESSO) estava em 38006 e CINEMA (INGRESSO) em 38005.

A pendência 2026-11-21_arthurwelle#q3 já pedia regra única para ingressos.

## Opções consideradas

1. Devolver os ingressos de 2017 e 2024 para 38004 e manter os dois grupos.
2. Unir 38004 e 38005.
3. Reclassificar pelo tipo de uso: assistir, praticar, mídia e jogos, outras; academia à parte.

## Decisão

Opção 3, pedida pelo dono do projeto na conversa de 2026-12-30. A academia ganhou grupo próprio na mesma conversa, depois de ver a série.

| Código | Grupo | Conteúdo |
|---|---|---|
| 38008 | Espetáculos, eventos e passeios | Pagar para assistir ou visitar: cinema, teatro, show, circo, museu, exposição, rodeio, boate e danceteria, couvert artístico, parque, zoológico, ponto turístico e ingresso de evento esportivo (futebol, vôlei, basquete, automobilismo, luta, atletismo, tênis) |
| 38009 | Esporte e lazer ativo | Pagar para praticar: clube e associação recreativa, aluguel de quadra, bicicleta e bote, ingresso para usar o espaço (natação, boliche, kart, patinação, paintball, surfe), artigos esportivos, ginástica em casa, caça e pesca, camping e praia |
| 38011 | Academia | Academia, ginástica e musculação em academia, treino funcional (2002 em diante) |
| 38010 | Mídia, streaming e jogos eletrônicos | Disco, fita, CD, DVD, blu-ray, aluguel de fita e videoclube, streaming, download, jogos eletrônicos, mídia virgem e armazenamento |
| 38005 | Outras recreações | Fotografia, artesanato, carnaval, passatempos, óptica de hobby, artigos eróticos e itens sem classe de recreação |

38004 é extinto. A recreação do quadro de viagem de 2024 vai para 38006.

As células foram classificadas por regras de texto aplicadas à descrição, em ordem de precedência. A célula `Ano:Codigo` é indivisível e vai pela classe da maioria de seus itens. Cinco células misturam classes; a maior é 2008:45014 (carnaval: baile, ingresso e desfile contra abadá e produtos). As regras estão em `ondas/2026-12-30_arthurwelle_recreacao-assistir-praticar/apoio/classifica.py`.

Parte de cada classe no valor monetário de 38004 + 38005 (regiões metropolitanas):

| Classe | 1987 | 1995 | 2002 | 2008 | 2017 | 2024 |
|---|---|---|---|---|---|---|
| Espetáculos | 24,0 | 28,8 | 36,0 | 45,3 | 50,8 | 23,1 |
| Esporte e lazer ativo | 19,5 | 15,4 | 17,9 | 19,5 | 9,4 | 3,7 |
| Academia | – | – | 1,6 | 5,6 | 17,2 | 40,0 |
| Mídia e jogos | 22,1 | 33,3 | 23,3 | 15,6 | 13,3 | 30,7 |
| Outras | 34,4 | 22,6 | 21,2 | 14,0 | 9,3 | 1,8 |
| Viagem 2024 (para 38006) | – | – | – | – | – | 0,8 |

## Motivos (IA)

- **Critério estável.** A pergunta "o domicílio pagou para assistir ou para praticar?" tem a mesma resposta em todas as edições. "Diversão" contra "outra recreação" não tem.
- **Mídia à parte.** É a série que mais muda: de fita cassete em 1987 a streaming em 2024, que é 27% de 38004 + 38005 nessa edição.
- **Viagem.** A série de 38006 prevalece sobre o quadro de 2024 (R6).

## Motivos (humanos)

Arthur aceitou #p01 a #p05 e #p07 na página de revisão em 2026-12-30, sem trocar a classe de nenhuma célula. Rejeitou #p06: "Acho q vale um grupo para arma, porte e etc relacionado a armas de fogo" (pendência 2026-12-30_arthurwelle#q1).

## Consequências

- **Academia (38011).** Tem código próprio só de 2002 em diante; em 1987 e 1995 a ginástica aparece só como curso (37003), e o grupo fica sem dado nessas edições (alerta A01 esperado). A coleta muda duas vezes: 2002 e 2008 no quadro de diversões, com 30 dias de referência (170 e 468 registros); 2017 no quadro de educação, com 12 meses (3.996); 2024 em quadro próprio, com 12 meses (19.265). O valor vai de 0,07 (2008) a 0,24 (2017) e 0,70 (2024), na unidade de `valores.csv`. Parte do aumento é real; o resto é efeito do quadro. Personal trainer continua em 39005, onde está em 2008, 2017 e 2024.
- **Couvert artístico.** BAR (COUVERT ARTISTICO) existe de 1987 a 2017 e não existe no questionário de 2024. Valia 0,27 em 2008 e 0,18 em 2017 (em 2008 e 2017 divide célula com boate e forró). Explica cerca de metade da queda de Espetáculos em 2024 (de 0,70 para 0,42); a outra metade é o cinema (de 0,24 para 0,08). Em 2024 o gasto deve estar na conta do bar, em alimentação fora, sem como separar. Não há correção possível pelo de-para: a célula de 2008 e 2017 é indivisível. A série de Espetáculos tem quebra de coleta em 2024.
- **Esporte e lazer ativo sem academia** cai de 0,26 (2008) para 0,13 (2017) e 0,07 (2024), sobretudo por clube e associação recreativa (0,16; 0,09; 0,04).
- **Mídia e jogos em 1987.** Tem só duas células: disco e fita, e aluguel de fita de vídeo.
- **Outras recreações.** Cai de 34% para 2% porque revelação de fotografia e os agregados de quadro somem. É resíduo; não serve como série.
- **Ambiguidade.** Linhas antigas sem "ingresso" nos quadros de diversões (FUTEBOL, VOLEIBOL, BASQUETEBOL ETC.) foram lidas como ingresso. Em 2008 o quadro diz explicitamente "ingressos para eventos esportivos".
- **Itens que não são recreação** ficam em Outras recreações até uma onda própria (pendência 2026-12-30_arthurwelle#q1, que pede grupo para armas): motel, hotel, prostituta, papelaria, impressora, disquete, armas fora de caça.
- **Conflito com o Form.** 1987:3218 EXPOSIÇÃO (INGRESSO) estava em 38006 por ação do Form. O quadro 32 de 1987 é o de diversões, então a célula vai para Espetáculos. As 14 pendências do Form sobre a fronteira 38004/38005 ficam superadas.
- **Decisão estrutural.** O dono do projeto dispensou a aprovação de outro membro em 2026-12-30, para esta e para as decisões estruturais seguintes.
