# Relatório — 2027-01-01_arthurwelle_domicilio-2024-fora

Tipo `pendencia` · autor arthurwelle · fechada em 2027-01-01

38 células de 2024 dos quadros 385, 389 e 391 voltam para a alimentação no domicílio, como no tradutor do IBGE; 3 refrigerantes zero do quadro 402 vão para a alimentação fora.

## Decisões (6: aceita 5, modificada 1)
| id | tipo | veredito | células | de → para | motivo IA | motivo humano | revisor |
|---|---|---|---|---|---|---|---|
| p01 | MOVER | **aceita** | 3 | 16205;16208 → 16104 | Comida comprada pronta para levar para casa; as três eram as únicas do quadro fora de Alimentos preparados. |  | arthur |
| p02 | MOVER | **aceita** | 29 | 16204;16205;16206;16208 → 01199;01299;01101;01208;05105;05303;02309;12103;02212;02107;03118;08104;10202;11106;11304;06104;06303;14104;15209;15206;16103;13103;13210 | Os itens do quadro 389 são aquisições para casa; a entrada de 2024 os atribuiu à alimentação fora sem base. |  | arthur |
| p03 | MOVER | **modificada** | 5 | 16204;16205;16208 → 04104;07103;09109;15301 | Nenhum grupo reúne exatamente o genérico; escolhi o 'outros' mais próximo do tipo. | Arthur: OUTRA CARNE em 07103 Carne não especificada em vez de 07602; demais destinos da p03 aceitos. | arthur |
| p04 | MOVER | **aceita** | 1 | 16208 → 16103 | Taxa paga na compra de comida para casa; não há grupo de serviços de entrega no domicílio. |  | arthur |
| p05 | MOVER | **aceita** | 3 | 15203;15205;15206 → 16206 | Quadro 402 é alimentação fora; a entrada de 2024 casou pela descrição com o refrigerante do domicílio. |  | arthur |
| p06 | MANTER | **aceita** | 0 |  →  | Registro da divergência com o IBGE; mudar exigiria rever as seis edições. |  | arthur |

## Efeito
- Itens do de-para que mudaram de grupo: 41
- Regras novas: 0 · pendências resolvidas: 1 · pendências criadas: 0
- Decisões estruturais aplicadas: nenhuma

## Cobertura dos grupos tocados (células 1987 1995 2002 2008 2017 2024)
| grupo | nome | antes | depois |
|---|---|---|---|
| 01101 | Arroz | 5 5 7 10 14 14 | 5 5 7 10 14 15 |
| 01199 | Outros cereais e amendoim | 4 4 2 4 5 5 | 4 4 2 4 5 6 |
| 01208 | Outros feijões | 10 10 7 9 11 11 | 10 10 7 9 11 12 |
| 01299 | Outras leguminosas | 1 1 1 4 5 5 | 1 1 1 4 5 6 |
| 02107 | Outras hortaliças folhosas e florais | 23 22 25 34 59 59 | 23 22 25 34 59 60 |
| 02212 | Outras; Maxixe; Azeitona em conserva; Outros feijõ | 19 19 19 30 35 35 | 19 19 19 30 35 36 |
| 02309 | Outras hortaliças tuberosas | 9 9 8 9 11 11 | 9 9 8 9 11 13 |
| 03118 | Outras frutas tropicais | 32 34 35 43 49 49 | 32 34 35 43 49 50 |
| 04104 | Outros cocos, castanhas e nozes | 18 18 24 25 27 27 | 18 18 24 25 27 28 |
| 05105 | Outras farinhas | 13 8 8 13 21 20 | 13 8 8 13 21 21 |
| 05303 | Outras massas | 10 11 11 16 20 21 | 10 11 11 16 20 22 |
| 06104 | Outros pães (exceto doces) | 21 18 22 38 50 50 | 21 18 22 38 50 52 |
| 06303 | Biscoitos e roscas | 2 2 5 13 28 28 | 2 2 5 13 28 29 |
| 07103 | Carne não especificada | 3 2 8 3 5 5 | 3 2 8 3 5 6 |
| 08104 | Outras vísceras | 2 2 12 13 14 14 | 2 2 12 13 14 15 |
| 09109 | Outros pescados de água salgada | 404 391 357 358 363 363 | 404 391 357 358 363 365 |
| 10202 | Outros ovos | 3 4 5 8 8 8 | 3 4 5 8 8 9 |
| 11106 | Outros leites | 6 4 4 5 10 10 | 6 4 4 5 10 11 |
| 11304 | Outros laticínios | 2 2 2 4 10 10 | 2 2 2 4 10 11 |
| 12103 | Outros açúcares e adoçantes | 4 4 10 13 13 13 | 4 4 10 13 13 14 |
| 13103 | Outros sais | 5 5 5 5 8 8 | 5 5 5 5 8 9 |
| 13210 | Outros condimentos | 39 52 63 95 116 117 | 39 52 63 95 116 120 |
| 14104 | Outros óleos | 17 18 23 27 27 27 | 17 18 23 27 27 28 |
| 15203 | Refrigerante de guaraná | 3 3 2 4 4 5 | 3 3 2 4 4 4 |
| 15205 | Refrigerante de limão | 2 2 2 3 4 5 | 2 2 2 3 4 4 |
| 15206 | Outros refrigerantes e bebidas energéticas | 18 21 25 58 65 66 | 18 21 25 58 65 66 |
| 15209 | Outras bebidas não alcoólicas | 3 2 3 6 14 15 | 3 2 3 6 14 17 |
| 15301 | Café moído | 1 1 1 2 2 2 | 1 1 1 2 2 3 |
| 16103 | Outros produtos alimentícios | 27 21 28 34 42 42 | 27 21 28 34 42 45 |
| 16104 | Refeição pronta | 21 31 61 108 137 127 | 21 31 61 108 137 130 |
| 16204 | Café, leite e chocolate | 2 3 3 13 8 10 | 2 3 3 13 8 8 |
| 16205 | Sanduíches, salgados e lanches | 3 5 8 16 6 12 | 3 5 8 16 6 8 |
| 16206 | Refrigerantes, sucos e outras bebidas não alcoólic | 7 9 17 36 45 56 | 7 9 17 36 45 56 |
| 16208 | Outros alimentos fora do domicílio (doces, pães, f | 16 18 21 49 40 75 | 16 18 21 49 40 46 |

## Validação após fechar
# Validação
ERRO: 0 | ALERTA: 2 | INFO: 1

- **ALERTA A01** 6 grupos com ano vazio sem regra de ausência estrutural (R4)
  - 36011[1987], 37007[1987], 38011[1987,1995], 44005[1987], 49001[1987,1995], 49002[1987,1995]
- **ALERTA A03** 5 linhas duplicadas exatas no de-para
- **INFO I01** 6 pendências abertas/em onda

## Commit sugerido
`onda 2027-01-01_arthurwelle_domicilio-2024-fora: 6 decisões (aceita 5, modificada 1)`
