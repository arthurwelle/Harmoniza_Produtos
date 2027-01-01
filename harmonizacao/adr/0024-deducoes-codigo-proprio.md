# 0024 — Deduções da renda com código próprio

Onda: `2026-12-31_arthurwelle_deducoes` · Status: aceita por Arthur (2026-12-31); aprovação de outro membro dispensada
pelo dono em 2026-12-31

## Contexto

A dedução da renda (IR retido na fonte, contribuição para a previdência pública e outras deduções, como contribuição
sindical e ISS) é coletada junto com cada rendimento: o informante dá o valor bruto e, ao lado, quanto foi descontado.

- **1987:** as deduções têm quadros e códigos próprios (54, deduções dos rendimentos habituais; 56, dos outros
  rendimentos). Não há `Tipo`.
- **1995 a 2024:** os scripts `3_POF_<ano>_DespesasRendas.Rmd` gravam cada dedução como uma linha do arquivo de despesas,
  com valor positivo e `Tipo` `Deducao_*`. Até esta ADR a linha levava no `Codigo` o código da renda descontada
  (ex.: 53001, empregado privado). Por isso caía num grupo de renda (44001, 45001...): uma tabela por item ou por grupo
  sem filtro de `Tipo` somava salário bruto e IR do salário no mesmo grupo.
- Na renda, o valor é sempre bruto. Em 2017 e 2024 o arquivo de rendas traz também a coluna `Deducoes`, com a soma das
  deduções daquela renda. Ela é cópia exata das linhas de dedução (0 divergências em 66.449 pares pessoa x renda em 2017
  e 81.031 em 2024).
- O IBGE trata a dedução como despesa ("outras despesas correntes", junto com impostos e contribuições), não como renda
  negativa. Em 2024 todas as linhas de dedução têm `in_total_IBGE` verdadeiro.

Os cadastros de produtos do IBGE de 1995 e 2008 têm códigos para cada dedução, que estavam no de-para mas nunca
apareciam nos microdados:

- 1995: 56xx (IR), 57xx (INSS), 58xx (outras), espelhando os 53xx: renda + 300, + 400, + 500;
- 2008: 535xx (previdência), 536xx (IR), 537xx (outras) para a renda do trabalho (renda + 500, + 600, + 700) e um
  código único por renda para os outros rendimentos (54xxx e 55xxx + 500), que corresponde ao `Tipo`
  `Deducao_Individua_OutrosRendimentos` (um valor só, sem separar IR e previdência).

Todas as combinações renda x tipo observadas nos microdados de 1995 (37) e 2008 (73) têm código no cadastro. Os
cadastros de 2002, 2017 e 2024 não têm códigos de dedução.

## Opções consideradas

1. Manter o código da renda e exigir que toda análise separe as deduções por `Tipo`.
2. Um arquivo único de despesas, rendas e deduções, com uma coluna indicando o tipo de registro. Rejeitada: somar
   `Valor_Mensal` por grupo misturaria renda e dedução em qualquer conta, a dedução de 2017/2024 apareceria duas vezes,
   o arquivo ficaria grande para quem só quer renda, e todos os leitores (pacote, site, treemap, relatório, análises)
   teriam de mudar.
3. Dedução como linha do arquivo de despesas, com código próprio e grupo de imposto ou contribuição.

## Decisão

Opção 3.

- **Código.** Os scripts 3 de 1995 a 2024 (e o pacote `harmonizaPOF`) trocam o `Codigo` da linha de dedução:
  - 1995: código do cadastro do IBGE (IR + 300, previdência + 400, outras + 500);
  - 2008: código do cadastro do IBGE (previdência + 500, IR + 600, outras + 700; outros rendimentos + 500);
  - 2002, 2017 e 2024: a mesma regra de 2008. Nenhum código gerado existe no de-para nem nos microdados desses anos.
- **`Codigo_origem`.** Coluna nova do arquivo de despesas com o código da renda descontada (vazia nas demais linhas).
- **`Tipo`** não muda. Continua sendo o jeito de separar dedução de consumo de 1995 em diante.
- **Grupos.** Previdência pública → 41002 Contribuições trabalhistas; IR, outras deduções e deduções de outros
  rendimentos → 41001 Impostos. Isso inclui:
  - 201 códigos novos de 2002 (34), 2017 (76) e 2024 (91), acrescentados ao de-para por
    `fonte/deducoes/entrada_deducoes.py` e atribuídos pela onda (tipo ATRIBUIR);
  - IR de 1987 (5401, 5402, 5403, 5601, 5602) e 1995:5490, que estavam em 47004 Outros renda;
  - deduções do aluguel de 1995 (5621 e 5821 → 41001; 5721 → 41002), que estavam em 46001 Aluguel;
  - outras deduções do trabalho de 1995 (5801-5806), que estavam em 41002. Todas as "outras" ficam em 41001, como em
    1987 (5405 sindical, 5406 ISS) e 2008.
- **Coluna `Deducoes` de rendas.** Fica em 2017 e 2024 e passa a existir em 1995, 2002 e 2008, calculada linha a linha
  com as mesmas variáveis e filtros das linhas de dedução (em 1995 só para a renda do trabalho; nos outros rendimentos
  de 1995 fica vazia, porque não há dedução coletada). É a mesma informação das linhas `Deducao_*` de despesas: não se
  somam as duas na mesma conta.

Nenhum valor muda. Ao regerar os arquivos de 1995 a 2024, as linhas que não são dedução ficaram idênticas, as de dedução
mantiveram número e valor, e a soma da coluna `Deducoes` é igual à das linhas de dedução em todos os anos.

## Correções feitas junto

- **2002, posição na ocupação.** O script 3 de 2002 (e o pacote) montava o código da renda do trabalho a partir de
  `V5302` com a lista de códigos de 2008. No cadastro de 2002, 53005 é trabalhador voluntário, 53006 empregador e 53007
  conta-própria. A renda de empregador (R$ 5,5 milhões mensais sem peso) caía no código do voluntário (grupo 44004) e a
  de conta-própria (R$ 10,2 milhões) no do empregador (44002). Agora `V5302` 1 a 10 → 53001 a 53010. O total não muda.
- **2017, arquivo principal.** A seção D do script 3 de 2017 gravava por cima de `Despesas_POF_2017.gz` uma montagem
  parcial (1,96 milhão de linhas, em vez de 6,18 milhões); o arquivo principal saía como `Despesas_POF_2017_B.gz` e era
  renomeado à mão. Agora o principal sai com o nome certo e a seção D, incompleta, foi removida (pedido do Arthur em
  2026-12-31). Ela lia os registros `SERVICO_NAO_MONETARIO_POF2` e `POF4` do IBGE, que ficam fora da despesa e do
  rendimento publicados em 2017 (ver Consequências). Em 2017 o `Tipo` das deduções de previdência, IR e outras passa a
  `Deducao_Individual_*`, nome que o script já usava.

## Motivos (IA)

Com código e grupo próprios, a dedução sai do grupo de renda em qualquer tabela por item ou por grupo, sem depender de
filtro, e a série fica igual à de 1987, onde a dedução sempre teve código próprio. Em 1995 e 2008 os códigos são os do
próprio IBGE. A renda descontada não se perde (`Codigo_origem`).

## Motivos (humanos)

Arthur (2026-12-31): "Vamos fazer do jeito difícil mas creio que seja melhor no final, deixar linhas de deduções no
arquivo de despesas"; "daria um código separado para cada dedução, de modo que rodando o arquivo de despesas por item as
deduções não ficariam com os mesmos códigos que as renda"; "Aceito as sugestões, outras deduções e aluguel"; "Deixe a
coluna dedução nos anos atuais, depois pensaremos novamente se tiro. Faça as colunas nos anos anteriores"; "Pode
corrigir o mapeamento de 2002 e seguir com a onda".

## Consequências

- Quem agrupa o arquivo de despesas por `Cod_harmo` vê as deduções em 41001/41002, junto com impostos e contribuições
  pagos diretamente. Para separar consumo, continua valendo `Tipo` (o site, o treemap e o pacote já filtram assim).
- Códigos de dedução gerados por regra (2002, 2017, 2024) não estão nos cadastros do IBGE; a descrição no de-para segue
  o padrão de 2008 ("<renda> (PREVIDENCIA PUBLICA)", "(IMPOSTO DE RENDA)", "(OUTRAS DEDUCOES)", "(DEDUCAO)").
- Os registros de serviços não monetários de 2017 (`SERVICO_NAO_MONETARIO_POF2` e `POF4`, cerca de R$ 24 bilhões por
  mês, R$ 354 por UC, quase tudo educação e saúde recebidas por doação) ficam fora da despesa e do rendimento publicados
  pelo IBGE em 2017 (a memória de cálculo da edição não os lê). Em 2024 o IBGE inclui esses serviços na despesa total
  (formas de aquisição 7 e seguintes) e na renda não monetária. Para a comparação, o script 3 de 2017 põe esses
  registros no fim de `Despesas_POF_2017.gz`, com `Tipo` `Servico_Nao_Monetario_Coletiva`, `_INSS` e `_Individual` e a
  coluna nova `in_total_IBGE` (`FALSE` neles, `TRUE` no resto; filtrar `TRUE` reproduz o IBGE e as linhas de antes).
  `MORADORES_H` de 2017 ganha `RENDA_SERVICOS_NM` (valor desses serviços por UC; `RENDA_TOTAL` segue a do IBGE). Os
  scripts que leem a despesa de 2017 filtram `in_total_IBGE` por padrão (Arthur, 2026-12-31: "Sim renda também,
  filtrar por padrão"). O pacote traz as mesmas linhas, marca e coluna em `despesas` e `socio$moradores`. Somados, a
  educação não monetária é 4,4% da despesa total em
  2017 e em 2024 (relatório de harmonização, seção 5.3).
- 1995:5400 (título do quadro 54, "OUTROS RECEBIMENTOS, RECEITAS, EMPRESTIMOS E DEDUÇÃO", sem linhas nos dados) foi
  para 41001 na onda 2026-12-31_arthurwelle_titulo-quadro-54-1995, como o título 1995:5300; o caso da Fila M se resolve.
