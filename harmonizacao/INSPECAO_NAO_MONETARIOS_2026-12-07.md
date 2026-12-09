# Inspeção das aquisições não monetárias na harmonização (POF 2002 a 2024)

**Tales Alonso** · 07/12/2026 · pedido do Arthur · harmonização: main do Arthur (30ae4ed) · script `harmonizacao/fonte/inspecao/nao_monetarios/inspecao_nao_monetarios.py`, saídas na pasta `saidas/` ao lado

## Resumo

1. **A parte monetária do consumo encolhe:** 81,8% em 2002, 82,0% em 2008, 78,4% em 2017 e
   73,2% em 2024. A queda de 2024 vem de uma novidade: a POF passou a dar valor ao que o governo fornece de
   graça (8,1% do consumo) e separou a doação de outros (4,7%).
2. **Serviços públicos só existem como não monetário em 2024.**
   - **Grupos afetados:** cursos regulares (75,6% não monetário em 2024, 0% antes), consulta médica (63,5%), cirurgia (70,5%),
     hospitalização (86,4%), exames (53,1%), transporte urbano (17,2%), energia elétrica (4,0%).
   - **Consequência:** na versão "total", esses grupos dão um salto em 2024 que é de método, não de consumo. Só a monetária é comparável.
3. **Plano de saúde:** em 2024, 19,6% do valor é não monetário, quase todo "doação de outros" (plano pago pela empresa). Em
   2002, 2008 e 2017 o grupo não tem nenhum valor não monetário. A versão total do plano de saúde sobe em 2024 em parte por isso.
4. **Comida fora de casa: o registro de refeições recebidas mudou.** A parte da alimentação fora do domicílio recebida
   sem pagar (doação) foi de 9,9% em 2002, 16,6% em 2008, 30,1% em 2017 e 18,7% em 2024.
   - **Itens:** são sobretudo almoço, prato feito e bandejão. A hipótese mais provável é refeição do empregador ou vale-refeição
     anotados ora como doação, ora como compra.
   - **Consequência:** mesmo a série **monetária** de comida fora cai em 2017 por mudança de registro.
   - **Para a análise de consumo fora do domicílio:** mostrar a monetária e também a monetária mais doação de outros (sem o governo, que
     em 2024 inclui merenda), e conferir os manuais de 2008 e 2017.
5. **Remédios:** 0,0% não monetário em 2002, 21,3% em 2008, 20,7% em 2017 e 25,5% em 2024 (em 2024, sobretudo do
   governo). Em 2002 não há nenhum remédio recebido de graça; a série total quebra entre 2002 e 2008.
6. **Outras despesas de educação:** 2,0% não monetário em 2008, 38,7% em 2017 e 58,2% em 2024 (livro didático, transporte e
   alimentação escolar recebidos).
7. **Veículos:** a troca (parte do carro antigo dada como pagamento) é 6,9% do valor em 2002, 6,3% em 2008, 9,7% em 2017 e
   4,7% em 2024, e fica fora da monetária.
8. **Produção própria e retirada do negócio** são pequenas (0,6% e 0,3% do consumo em 2002, menos depois) e se concentram
   em alimentos da roça, como leite fresco (cerca de metade não monetária em todas as edições).

## A definição do site confere

- **Forma vazia:** carrega 6% a 7% do valor em toda edição, mas são só deduções (IR, previdência), que já ficam fora do
  consumo.
- **Forma "outra":** carrega 11% a 13% do valor; é quase toda o aluguel estimado, com os mesmos códigos que `gerar_valores.py`
  exclui (10090 em 2002 e 2008, 1 em 2017, 102001 em 2024).
- **Faixas não monetárias:** as que o Arthur deduziu (2002: 5 a 9; 2008 e 2017: 7 a 11; 2024: 7 a 12) batem com o que os itens
  mostram: refeições recebidas, remédios do SUS, escola pública, produção própria de leite.

## Pendências sugeridas para o repositório (REVISAR)

| # | Assunto | Por quê |
|---|---|---|
| n1 | Refeições recebidas sem pagar (16201) | Doação de 16,6% (2008) para 30,1% (2017) da comida fora; afeta também a série monetária. Conferir no manual como vale-refeição e refeição do empregador são anotados. |
| n2 | Plano de saúde pago pela empresa (36002) | Só aparece como não monetário em 2024. Conferir se em 2017 era anotado (e como). |
| n3 | Remédios recebidos em 2002 (36001) | Zero não monetário em 2002, contra cerca de 21% em 2008 e 2017. |
| n4 | Serviços públicos de 2024 | Educação, saúde, passe, energia e água "doados pelo governo" não têm equivalente antes de 2024. Sugestão: no site, deixar claro que a versão total não é comparável nesses grupos. |

## 1. Composição do consumo por forma de aquisição (% do consumo total de cada edição)

| Forma | 2002 | 2008 | 2017 | 2024 |
|---|---|---|---|---|
| monetária | 81,8 | 82,0 | 78,4 | 73,2 |
| aluguel estimado | 14,1 | 13,2 | 15,8 | 13,0 |
| doação | 2,3 | 3,6 | 4,5 | — |
| doação do governo | — | — | — | 8,1 |
| doação de outros | — | — | — | 4,7 |
| produção própria | 0,6 | 0,3 | 0,2 | 0,2 |
| retirada do negócio | 0,3 | 0,2 | 0,2 | 0,1 |
| troca | 0,5 | 0,6 | 0,7 | 0,3 |
| outra | 0,2 | 0,2 | 0,1 | 0,4 |

Consumo: grupos de consumo da harmonização (níveis 1 a 16 e 31 a 40), sem INSS e deduções, média mensal por família com
peso final.

## 2. Grupos com mais valor não monetário em 2024 (sem o aluguel)

| Grupo | % não monetário 2002 | 2008 | 2017 | 2024 | 2024: R$/mês por família não monetário (jan/2018) | do governo | de outros |
|---|---|---|---|---|---|---|---|
| 37001 Cursos regulares | 0,0 | 0,0 | 0,0 | 75,6 | 180,45 | 172,62 | 7,25 |
| 16201 Alimentação fora do domicílio | 11,4 | 17,7 | 31,4 | 20,2 | 43,71 | 9,73 | 30,66 |
| 36002 Plano Seguro saude | 0,0 | 0,0 | 0,0 | 19,6 | 42,17 | 2,87 | 37,03 |
| 36001 Remedios | 0,0 | 21,3 | 20,7 | 25,5 | 36,58 | 32,38 | 4,02 |
| 36004 Consulta medica | 0,0 | 0,0 | 0,0 | 63,5 | 35,67 | 28,35 | 5,52 |
| 37002 Curso superior | 0,0 | 0,0 | 0,0 | 37,3 | 30,80 | 22,84 | 7,38 |
| 37006 Outras educacao | 10,8 | 2,0 | 38,7 | 58,2 | 21,61 | 19,66 | 1,83 |
| 34005 Aquisicao de veiculos | 9,1 | 9,2 | 12,0 | 7,7 | 20,83 | 0,07 | 5,56 |
| 36006 Servicos de cirurgia | 0,0 | 0,0 | 0,0 | 70,5 | 19,26 | 12,99 | 5,32 |
| 38006 Gastos com viagens | 1,9 | 2,5 | 5,1 | 14,2 | 13,63 | 1,02 | 11,70 |
| 34001 Urbano | 0,0 | 0,0 | 0,0 | 17,2 | 13,55 | 7,42 | 5,86 |
| 36008 Exames diversos | 0,0 | 0,0 | 0,0 | 53,1 | 11,24 | 8,14 | 2,33 |
| 36007 Hospitalizacao | 0,0 | 0,0 | 0,0 | 86,4 | 10,76 | 9,27 | 1,02 |
| 32004 Eletrodomesticos | 11,1 | 12,1 | 14,7 | 14,0 | 8,73 | 0,58 | 7,74 |
| 32003 Mobiliarios e artigos do lar | 8,6 | 8,4 | 14,2 | 12,8 | 6,83 | 0,07 | 6,26 |
| 32001 Manutencao do lar, reparos e reforma | 3,8 | 2,1 | 2,2 | 4,8 | 6,55 | 0,42 | 4,13 |
| 36005 Tratamento ambulatorial | 0,0 | 0,0 | 0,0 | 54,5 | 6,54 | 4,67 | 1,29 |
| 37003 Outros cursos | 0,0 | 0,0 | 0,0 | 23,8 | 5,91 | 2,59 | 3,18 |
| 31002 Energia eletrica | 0,0 | 0,0 | 0,0 | 4,0 | 5,17 | 0,52 | 2,91 |
| 36003 Consulta e tratamento dentario | 0,0 | 0,0 | 1,2 | 23,9 | 3,66 | 1,87 | 1,67 |
| 31006 Agua e esgoto | 0,0 | 0,0 | 0,0 | 5,9 | 3,49 | 0,67 | 1,10 |
| 40004 Servicos profissionais | 0,0 | 0,0 | 0,0 | 7,0 | 3,37 | 1,48 | 1,46 |
| 31007 Outros servicos etc | 0,0 | 0,0 | 0,0 | 3,1 | 3,23 | 0,05 | 2,99 |
| 38002 Celular e acessorios | 10,1 | 17,6 | 10,1 | 10,5 | 3,21 | 0,02 | 2,97 |
| 35001 Perfume | 9,8 | 10,1 | 14,3 | 11,2 | 3,00 | 0,03 | 2,85 |

## 3. Pendência #q1: refeições recebidas sem pagar (16201), conferida em 2026-12-08

Valor de 16201 em R$ de janeiro de 2018 por UC ao mês:

| Edição | Total | Monetário | Recebido sem pagar | % recebido |
|---|---:|---:|---:|---:|
| 2002 | 157,48 | 139,51 | 17,97 | 11,4 |
| 2008 | 203,48 | 167,44 | 36,03 | 17,7 |
| 2017 | 184,99 | 126,83 | 58,16 | 31,4 |
| 2024 | 216,34 | 172,63 | 43,71 | 20,2 |

Recebido sem pagar por local de aquisição (2002-2017, pelo Cadastro de Locais da POF 2017; 2024 só separa governo e outros):

| Local | 2002 | 2008 | 2017 | 2024 |
|---|---:|---:|---:|---:|
| Casa ou pessoa ("particular/terceiro") | 4,69 | 17,21 | 32,97 | — |
| Empresa ou refeitório | 0,46 | 6,03 | 6,49 | — |
| Escola ou creche | 1,56 | 5,14 | 6,41 | — |
| Restaurante, bar, lanchonete | 4,31 | 5,23 | 6,92 | — |
| Outros (igreja, ONG, órgão público) | 6,66 | 2,42 | 5,38 | — |
| Doado pelo governo (2024) | | | | 9,73 |
| Doado por outros (2024) | | | | 30,66 |

O que os manuais dizem (Manual do Agente de Pesquisa de cada edição, Quadro 24 do POF 4 em 2008 e 2017, Quadro 02 em 2024):

- 2008: manda registrar as refeições "fornecidas ao informante pela escola", sempre como 07 - doação. Não fala de
  refeição dada pelo empregador nem por parentes.
- 2017: "todas as refeições adquiridas na escola, inclusive as fornecidas de forma não monetária". Passa a dizer que
  doações entre moradores da mesma UC não se registram.
- 2024: "todas as refeições (café, lanche, almoço e jantar) adquiridas, inclusive as fornecidas de forma não monetária,
  como na escola ou no trabalho", e separa 07 governo de 08 outros.

Leitura:

1. O pico de 2017 vem quase todo da refeição dada por particular: R$ 17,21 em 2008, R$ 32,97 em 2017; 8,2% das
   famílias em 2008, 12,2% em 2017. A regra escrita não mudou entre 2008 e 2017.
2. Em 2017, a família que recebe tem 5 a 6 registros de refeição recebida, contra 1,5 a 2,7 em 2002, 2008 e 2024, em
   todos os tipos de local. É a primeira POF coletada no dispositivo eletrônico (DMC); a de 2008 tinha questionário em
   papel. A hipótese mais provável é que o DMC tenha levado a registrar cada refeição recebida, inclusive as feitas
   na casa de parentes, que antes ficavam de fora.
3. No mesmo ano, a parte monetária cai de R$ 167 para R$ 127. O total (pago + recebido) é mais estável: 203, 185, 216.
   Parte da queda monetária de 2017 parece ser reclassificação, não queda de consumo.
4. 2024 escreve "no trabalho" pela primeira vez; mesmo assim, o recebido volta a 20% do grupo.

Sugestão para o site e para as análises: manter 16201 como está no de-para, mas marcar 2017 como quebra de
instrumento na série de alimentação fora (monetária e total). A comparação mais segura é 2008 × 2024, com registro por
família parecido. Mostrar sempre as duas séries (só monetária e monetária + recebida) quando o tema for comer fora.

Reproduz: `python harmonizacao/fonte/inspecao/nao_monetarios/refeicoes_recebidas.py C:/caminho/POF "C:/caminho/Cadastro de Locais de Aquisição.xls"`
(usa os arquivos soltos `POF{ano}__GZ__Despesas_POF_{ano}.gz`; saídas `refeicoes_recebidas_por_local.csv` e
`alimentacao_fora_resumo.csv`).

## Como reproduzir

```
python harmonizacao/fonte/inspecao/nao_monetarios/inspecao_nao_monetarios.py C:/caminho/POF
```

A pasta aceita o arranjo do site (`POF{ano}/GZ/Despesas_POF_{ano}.gz`, `POF{ano}/RDS/MORADORES_H.RDS`) ou os arquivos
soltos usados nas inspeções anteriores. Os números deste relatório usam a base de 2024 harmonizada localmente
(`Despesas_POF_2024.gz` com o código de 6 dígitos), mapeada pelo `depara.csv` da main (30ae4ed).

## Consequência para as análises

A pedido do Arthur, todas as análises do megadossiê POF 2024 foram refeitas só com valores monetários (a mesma regra de
`valores/gerar_valores.py`) e com renda monetária. A renda monetária de 2024 pelo método do IBGE dá R$ 7.036,08 por
UC, igual ao número do pipeline `POF2024/`.
