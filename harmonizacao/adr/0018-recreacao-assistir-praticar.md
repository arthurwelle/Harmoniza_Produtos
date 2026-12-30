# 0018 — Recreação: assistir, praticar, mídia e outras

Onda: 2026-12-30_arthurwelle_recreacao-assistir-praticar · Decisões: #p01–#p06 · Status: proposta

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
3. Reclassificar pelo tipo de uso: assistir, praticar, mídia e jogos, outras.

## Decisão

Opção 3, pedida pelo dono do projeto na conversa de 2026-12-30.

| Código | Grupo | Conteúdo |
|---|---|---|
| 38008 | Espetáculos, eventos e passeios | Pagar para assistir ou visitar: cinema, teatro, show, circo, museu, exposição, rodeio, boate e danceteria, couvert artístico, parque, zoológico, ponto turístico e ingresso de evento esportivo (futebol, vôlei, basquete, automobilismo, luta, atletismo, tênis) |
| 38009 | Esporte e lazer ativo | Pagar para praticar: clube e associação recreativa, academia, aluguel de quadra, bicicleta e bote, ingresso para usar o espaço (natação, boliche, kart, patinação, paintball, surfe), artigos esportivos, ginástica em casa, caça e pesca, camping e praia |
| 38010 | Mídia, streaming e jogos eletrônicos | Disco, fita, CD, DVD, blu-ray, aluguel de fita e videoclube, streaming, download, jogos eletrônicos, mídia virgem e armazenamento |
| 38005 | Outras recreações | Fotografia, artesanato, carnaval, passatempos, óptica de hobby, artigos eróticos e itens sem classe de recreação |

38004 é extinto. A recreação do quadro de viagem de 2024 vai para 38006.

As células foram classificadas por regras de texto aplicadas à descrição, em ordem de precedência. A célula `Ano:Codigo` é indivisível e vai pela classe da maioria de seus itens. Cinco células misturam classes; a maior é 2008:45014 (carnaval: baile, ingresso e desfile contra abadá e produtos). As regras estão em `ondas/2026-12-30_arthurwelle_recreacao-assistir-praticar/apoio/classifica.py`.

Parte de cada classe no valor monetário de 38004 + 38005 (regiões metropolitanas):

| Classe | 1987 | 1995 | 2002 | 2008 | 2017 | 2024 |
|---|---|---|---|---|---|---|
| Espetáculos | 24,0 | 28,8 | 36,0 | 45,3 | 50,8 | 23,1 |
| Esporte e lazer ativo | 19,5 | 15,4 | 19,5 | 25,1 | 26,6 | 43,7 |
| Mídia e jogos | 22,1 | 33,3 | 23,3 | 15,6 | 13,3 | 30,7 |
| Outras | 34,4 | 22,6 | 21,2 | 14,0 | 9,3 | 1,8 |
| Viagem 2024 (para 38006) | – | – | – | – | – | 0,8 |

## Motivos (IA)

- **Critério estável.** A pergunta "o domicílio pagou para assistir ou para praticar?" tem a mesma resposta em todas as edições. "Diversão" contra "outra recreação" não tem.
- **Mídia à parte.** É a série que mais muda: de fita cassete em 1987 a streaming em 2024, que é 27% de 38004 + 38005 nessa edição.
- **Viagem.** A série de 38006 prevalece sobre o quadro de 2024 (R6).

## Motivos (humanos)

_Revisor na página de revisão; aprovador do PR._

## Consequências

- **Academia.** Existe como item de recreação só de 2002 em diante; em 1987 e 1995 está em cursos (37003). Em 2024 tem quadro próprio (q429) e pesa 39% de 38004 + 38005. O salto de Esporte e lazer ativo em 2024 é sobretudo isso.
- **Mídia e jogos em 1987.** Tem só duas células: disco e fita, e aluguel de fita de vídeo.
- **Outras recreações.** Cai de 34% para 2% porque revelação de fotografia e os agregados de quadro somem. É resíduo; não serve como série.
- **Ambiguidade.** Linhas antigas sem "ingresso" nos quadros de diversões (FUTEBOL, VOLEIBOL, BASQUETEBOL ETC.) foram lidas como ingresso. Em 2008 o quadro diz explicitamente "ingressos para eventos esportivos".
- **Itens que não são recreação** ficam em Outras recreações até uma onda própria (pendência criada por #p06): motel, hotel, prostituta, papelaria, impressora, disquete, armas fora de caça.
- **Conflito com o Form.** 1987:3218 EXPOSIÇÃO (INGRESSO) estava em 38006 por ação do Form. O quadro 32 de 1987 é o de diversões, então a célula vai para Espetáculos. As 14 pendências do Form sobre a fronteira 38004/38005 ficam superadas.
- **Decisão estrutural.** Entra na main com a aprovação de outro membro ou com a dispensa expressa do dono do projeto.
