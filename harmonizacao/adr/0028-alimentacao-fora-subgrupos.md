# 0028 — Alimentação fora do domicílio em seis subgrupos

Onda: 2027-01-01_arthurwelle_alimentacao-fora-subgrupos · Decisões: #p01 a #p07 · Status: aceita (aprovação de outro membro dispensada pelo dono em 2026-12-31)

## Contexto

16201 Alimentação fora do domicílio tinha 587 células num grupo só: refeições, lanches, salgados, doces, café, bebidas alcoólicas e não alcoólicas. Isso contrariava a R2 e impedia, por exemplo, somar a cerveja comprada para casa e a consumida fora. O IBGE separa o quadro em linhas próprias no tradutor de 2008 (2.1 a 2.9) e de 2017 (201 a 208).

A partição da R1 (hp_particao.py sobre 16201 e 16202, regras em `conceitos_regras.csv` da onda) separa os conceitos, com quatro células do IBGE que juntam itens de conceitos diferentes:

- 2002:24043, célula de salgados e petiscos, tem cinco doces (algodão-doce, arroz-doce, bolinho doce, barra de cereal, sucrilhos) e sopa, arroz com carne e angu;
- 2008:24096, célula de doces light, tem torta salgada light;
- 2002:24003, célula de pão, tem pão de queijo;
- 2002:24004, célula de sanduíches, tem o combo sanduíche e suco.

## Opções consideradas

1. Manter 16201 como está.
2. Sete subgrupos, como as linhas do IBGE, com lanches (combos e café da manhã) separados. Lanches não têm código em 1987.
3. Seis subgrupos, com lanches junto de sanduíches e salgados.

## Decisão

Opção 3. 16201 é extinto e suas células vão para:

| Código | Nome | Células |
|---|---|---|
| 16203 | Refeições (almoço e jantar, caldos e sopas) | 44 |
| 16204 | Café, leite e chocolate | 39 |
| 16205 | Sanduíches, salgados e lanches | 50 |
| 16206 | Refrigerantes, sucos e outras bebidas não alcoólicas | 170 |
| 16207 | Cervejas, chopes e outras bebidas alcoólicas | 65 |
| 16208 | Outros alimentos fora do domicílio (doces, pães, frutas, biscoitos) | 219 |

Todos têm células nas seis edições. Além disso:

- os itens minoritários das células 2002:24043, 2008:24096 e 2002:24003 ficam como exceção à R1 (ADR 0003); a célula segue o conceito da maioria;
- caldo e sopa vão para refeições, como no tradutor de 2017 (em 2008 estão na linha de bebidas não alcoólicas);
- a linha light e diet do IBGE é repartida pelo produto;
- milk shake fica com sorvete em 16208, porque 2008:24045 junta os dois;
- AGREGADO do quadro, título do quadro e taxa de entrega vão para 16208 (ADR 0026);
- 16202 Alimentação escolar não muda.

## Motivos (IA)

- Os subgrupos seguem as linhas do IBGE e dão séries de refeição, salgado e bebidas fora de casa nas seis edições.
- As exceções à R1 são itens isolados; sem elas, a R1 juntaria salgados, doces e refeições em todas as edições.

## Motivos (humanos)

Arthur escolheu a onda ("Vamos para a alimentação fora do domicílio"), aceitou as propostas e juntou lanches com sanduíches e salgados ("Lanches junta"), o que evita o vazio de 1987.

## Consequências

- Com lanches em 16205, a exceção do combo sanduíche e suco (2002:24004) deixa de ser necessária.
- O peso de lanches varia muito entre edições (de 3% a 14% da alimentação fora), e parte desse consumo é anotada como sanduíche ou salgado; a junção reduz esse efeito.
- Em 2024, 37 itens genéricos do quadro 389, três itens para viagem ou delivery do quadro 385 e a taxa de entrega (391001) estão na alimentação fora; ficam em pendência (#p07).
- Quem usava 16201 deve usar o nível 2 "16.2 Alimentação fora do domicílio" menos 16202.
- Resolve a pendência 2026-11-21_arthurwelle#q1.
