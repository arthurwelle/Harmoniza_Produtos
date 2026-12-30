# 0017 — Conceitos rotulados e cor de comparabilidade na árvore de grupos

Onda: nenhuma (decisão de método) · Decisões: nenhuma · Status: **proposta** · Data: 2026-12-29

## Contexto

A harmonização tem uma árvore próxima à das tabelas de despesa do IBGE: nível 1, nível 2 e grupo (`Cod_harmo`), em
`grupos.csv`. A árvore existe para que os resultados se comparem com os do IBGE, e esta ADR a mantém.

Hoje a árvore diz o que é cada nó, mas não diz em que edições ele é comparável. A R1 estrita em cadeia (ADR 0003) só
admite duas saídas para uma divisão útil na maioria das edições e não em todas:

- juntar os grupos;
- abrir uma `excecao_r1`, que esconde o custo da divisão.

O caso típico é 37007 Aulas de esporte (ADR 0016, ainda fora da main). Ele tem código próprio de 1995 a 2024, mas está
fundido com cursos em 1987:4302 e 2002:49040.

Medição exploratória de 2026-12-29, em `harmonizacao/estado/`, com despesa monetária das regiões metropolitanas. A
medição tratou como mesmo produto as descrições de texto idêntico depois de normalizado.

- O de-para tem 329 grupos, 25.683 células, 53.758 linhas e 19.776 descrições distintas.
- 221 grupos, com 47,8% do consumo, não têm valor em célula mista em nenhum ano.
- 248 grupos, com 61,0% do consumo, têm no máximo 5% do valor em célula mista.
- Em cadeia, essa identidade gera um componente de 115 grupos, quase todo de alimentos, com 63,9% do consumo.
- As células mistas somam cerca de 4% do consumo por edição.

A identidade por texto erra nos dois sentidos:

- Sinônimos de grafia diferente ficam separados.
- Descrições iguais ligam o que não é mistura. Um exemplo é a célula 2008:78011, com "moela de frango" e "moela de
  galinha ou frango". Erros de classificação também contam como mistura.
- Só parte do que ela aponta é mistura real. São exemplos 2002:29015 (creme para corpo junto de remédios) e 1987:6420
  (complemento alimentar com proteína de soja).

O julgamento de identidade já é feito em cada onda, nos arquivos `conceitos_regras.csv` das ondas de cirurgia e de
cursos, mas fica preso à onda. Na cirurgia, 55 regras rotularam 665 linhas.

## Opções consideradas

1. **Manter só a R1 binária e documentar as quebras em notas.** Não mede a quebra e não orienta quem compara um
   subconjunto de anos.
2. **Colorir pela identidade de texto.** É barato, mas o ruído descrito acima entra na cor.
3. **Julgar a identidade com a IA a cada medição.** Não é reproduzível nem auditável, e o custo se repete.
4. **Construir uma árvore nova de baixo para cima, com os componentes da R1 como nível.** Um componente pode atravessar
   categorias do IBGE: 2002:29015 liga Higiene a Saúde. A árvore deixaria de encaixar nas tabelas do IBGE.
5. **Rotular conceitos num dicionário persistente e colorir os nós da árvore atual.**

## Decisão (proposta)

Opção 5. A árvore, os grupos, o de-para e os valores publicados não mudam com esta ADR.

### Conceito

- **O que é.** O conceito é a unidade de identidade de produto entre edições. Cada linha do de-para (Ano, Codigo,
  Descri_Item) recebe um conceito. O conceito fica abaixo do grupo, como folha da árvore. Não altera nada acima dele.
- **Granularidade.** Duas descrições recebem conceitos distintos se alguma edição as põe em células diferentes. Se
  nenhuma edição as separa, podem dividir o conceito. O dicionário distingue só o que alguma edição distingue, e por
  isso o conceito nasce no nível mais fino desde a primeira onda. Não há segunda passada por subfamília ou item.
- **Linha de total.** A linha de código-total de quadro recebe o conceito `agregado` e não liga outros conceitos.
- **Grupo nativo.** É o grupo que recebe o conceito no maior número de edições. Empate se decide pelo valor somado e,
  depois, pelo número de linhas. É calculado, não declarado. Na primeira execução, o critério pelo valor somado fez a
  edição de 2017 ou de 2024 decidir sozinha quando o conceito muda de grupo entre edições. O número de edições segue
  o princípio da série.
- **Granularidade na prática.** O conceito precisa distinguir o que alguma edição separa e que está, ou poderia
  estar, em grupos diferentes. Distinguir dentro do mesmo grupo não muda as medidas. O nó nativo de um conceito em qualquer nível da árvore é o ancestral
  do seu grupo nativo naquele nível.

### Dicionário

O dicionário é global: toda regra vale para toda linha do de-para, qualquer que seja o grupo atual da linha. Assim o
conceito não depende de `Cod_harmo`, e uma linha alocada no grupo errado recebe o conceito certo.

- **Onde fica.** As regras ficam em `harmonizacao/conceitos/<NN>_<familia>.csv`, com as colunas
  `padrao,conceito,escopo,classe,nota`. A divisão em arquivos por família de nível 1 serve só para editar e revisar.
  Na aplicação, todos os arquivos valem juntos. O arquivo `00_geral.csv` guarda as regras comuns, como a de agregado.
- **Como casa.** O `padrao` é uma regex aplicada ao texto normalizado, como em `hp_particao.py`: minúsculo, sem acento,
  pontuação vira espaço.
- **Escopo.** O `escopo` é opcional: uma lista `ANO:QUADRO;...` sobre `Quadro_H`, ou `*:QUADRO` para todas as edições.
  Ele resolve homônimos pelo questionário do IBGE. Por exemplo, "creme" só nos quadros de higiene, enquanto "creme de
  leite" fica nos de alimentos.
- **Precedência.**
  1. Vence a primeira regra normal que casa com a linha, na ordem dos arquivos e das linhas. O escopo só restringe
     onde a regra vale.
  2. Se nenhuma regra normal casa, vale a primeira regra com `classe` = `resto`. Essas regras são residuais, para o
     que sobrou num quadro, como os artigos de papelaria.
  3. Quando outra família também casa a linha com outro conceito, há conflito. `hp_conceitos.py` lista o conflito e
     não o resolve. O autor decide a ordem ou estreita o padrão.

  Na primeira execução, a precedência "com escopo antes de sem escopo" falhou: uma regra residual com escopo
  engolia as regras específicas de outras famílias. Por isso a ordem passou a ser pura e ganhou a classe `resto`.
- **Termo genérico.** O conceito `-` decide a linha mas não a rotula. Serve para termos que atravessam famílias, como
  conserto e mão de obra: sem ele, um conceito único teria um só grupo nativo e marcaria erro de alocação em todos os
  outros. A linha fica como sem conceito.
- **Saída.** `hp_conceitos.py aplicar` gera `harmonizacao/estado/conceitos.csv`, com as colunas Ano, Codigo,
  Descri_Item, conceito e arquivo_regra. O arquivo é gerado e nunca editado à mão.

### Medidas por nó × ano

A mesma conta vale em todo nó n da árvore (nível 1, nível 2 e grupo) e em toda edição a. Para cada célula do nó n na
edição a, seja N(c) o conjunto dos nós nativos, no nível de n, dos conceitos da célula, sem contar `agregado`.

- **Célula limpa:** N(c) = {n}.
- **Mistura estrutural:** n ∈ N(c) e N(c) tem outro nó. O IBGE juntou, na mesma célula, produtos de nós diferentes.
  Mudar o item de grupo não conserta isso. Células com `excecao_r1` entram aqui: a exceção permite a divisão, e a medida
  mostra o custo.
- **Erro de alocação:** n ∉ N(c). A célula pertence a outro nó, e o problema se corrige com MOVER.

Medidas:

- **E(n,a):** parcela do valor de n em a que está em células com mistura estrutural.
- **M(n,a):** parcela do valor de n em a que está em células com erro de alocação.
- **F(n,a), a parte que falta:** valor dos conceitos nativos de n que está em células mistas de outros nós, dividido
  pelo valor de n mais essa parte. E mede o que entra no nó, e F mede o que fica fora dele.
- **F_aloc(n,a):** o mesmo que F, mas para células de outros nós compostas só de conceitos de n. É erro de alocação
  visto do outro lado.

Sem F, um grupo cujo conceito o IBGE juntou com outro numa célula de outro grupo sairia azul ou cinza. A primeira
execução mostrou isso: 37007 Aulas de esporte saía azul em 2002 e cinza em 1987, embora as aulas estejam em 1987:4302 e,
em parte, em 2002:49040.

A mistura entre filhos do mesmo nó não conta contra o pai, porque no nível do pai os conceitos têm o mesmo nó nativo.
Quanto mais alto o nó, menor tende a ser E. No caso dos cursos: 37003 e 37007 têm E alto em 1987 e 2002, e 37. Educação
não tem.

A base de valor é `valores.csv`, com despesa monetária das regiões metropolitanas. O valor da célula vem de
`coleta_celulas.csv`. Dentro da célula, o valor se divide entre os conceitos pelo número de linhas de cada um, porque
não há valor por item. Célula sem valor na amostra entra pela contagem de itens, com aviso.

Nó sem valor próprio na edição (rendas, ativo e passivo, nó sem valor no recorte) mede E, M, F e F_aloc pela contagem
de itens. Sem isso, F compara o valor de células alheias com valor próprio zero e sai 100.

### Conceito automático

Linha que nenhuma regra decide recebe um conceito automático, `~chave`:

- **Chave.** A descrição normalizada, sem palavras vazias (artigos, preposições, "domicílio principal", unidades como
  kg e litro), com cada palavra no singular aproximado e as palavras em ordem alfabética. "CAJU" e "CAJÚ" dão a mesma
  chave; "CALÇA COMPRIDA (HOMEM)" e "CALÇA COMPRIDA" não.
- **Sem família no contexto.** A chave não leva a família do quadro. Essa família sai da classificação atual: quando o
  quadro muda de família entre edições, o mesmo produto viraria dois conceitos e o erro de alocação sumiria. A primeira
  execução fazia isso e partia 813 chaves entre edições, entre elas walkman, filmadora e veterinário, que passam da
  família 32 para a 38 ou a 40 em 2017, e o coco bacabuçu, cujo quadro tinha mais itens da família 5 em 1987 e 2002 e
  da família 4 depois.
- **Classe do quadro.** Leva só a classe do quadro quando o texto muda de despesa: alimentação fora do domicílio
  (`~fora:chave`) e inventário de bens (`~inv:chave`). Sem isso, "LEITE" fora de casa se juntaria ao leite para casa e
  "AUTOMÓVEL" do inventário à compra de automóvel.
- **Quadro que dá o sentido.** Se a chave aparece na mesma edição em quadros diferentes e em grupos diferentes, o
  quadro carrega parte do significado (conserto de microcomputador, transporte por bicicleta). O conceito passa a
  levar o grupo dominante do quadro, `~GGGGG:chave`.
- **Descrição genérica.** "Outros", "diversos", "não especificado", "código truncado" e semelhantes ficam sem chave e
  viram conceito próprio do grupo atual.

O conceito automático liga a mesma descrição entre edições. Ele acha o item que o IBGE manteve com o mesmo nome e que a
harmonização pôs em grupos diferentes, como caju em 03205 em 1987 e 1995 e em 03118 depois. Ele não liga sinônimos nem
descrições reescritas. Por isso é um piso da mistura, não uma medida completa. A parcela de linhas cuja chave aparece em
uma só edição mede a falta de ligação: é baixa em alimentos (até 7%) e alta em rendas e despesas não monetárias, onde a
redação muda a cada edição. Nessas famílias o dicionário escrito é necessário.

O dicionário escrito vale sobre o automático. O automático também erra onde o quadro define o produto e o texto não: a
mesma "calça comprida" está nos quadros de roupa de homem, de mulher e de criança. Para isso, o dicionário de vestuário
rotula pelo quadro.

Linha sem conceito do dicionário e sem chave automática vira o conceito próprio do seu grupo atual. A coluna `rotulado`
diz quanto do nó tem conceito do dicionário.

### Cor

A cor vem da parte estrutural, o maior valor entre E e F:

| Cor | Critério |
|---|---|
| azul | max(E, F) < 1% |
| amarelo | 1% ≤ max(E, F) ≤ 5% |
| vermelho | max(E, F) > 5% |
| cinza | nó sem item na edição e sem parte em outro nó |

- **Arquivos.** `hp_cores.py` gera `harmonizacao/estado/cores.csv`, com as colunas no, nivel, ano, valor, E, F, M,
  F_aloc, rotulado e cor. Gera também `conceitos/_celulas.csv`, a lista das células mistas ou mal alocadas.
- **Série.** A cor de uma série é a pior cor nas edições escolhidas. 37007 é vermelho com 2002 e azul em 1995, 2008,
  2017 e 2024.
- **M e F_aloc ficam fora da cor.** São a fila de limpeza e a medida do progresso dela.
- **Função no pacote.** O pacote ganha `nivel_comparavel(anos)`, que devolve, para cada grupo, o nó mais baixo da árvore
  sem vermelho nas edições pedidas. O usuário fica sempre numa categoria que também existe no IBGE.
- **Site e documentação.** O site e as fichas do PDF passam a mostrar E, M e a cor por edição em cada nó.

### Componentes R1 como diagnóstico

Os componentes da rede conceito–célula, ligados em cadeia e respeitando as `excecao_r1`, são calculados e publicados em
`harmonizacao/estado/componentes.csv`. Eles não são nível da árvore.

O arquivo serve para encontrar pontes: células que ligam nós distantes, como Higiene e Saúde em 2002:29015. Cada ponte é
candidata a `excecao_r1` ou a pendência.

### Rotulagem

- **Onda própria.** A rotulagem é feita em ondas do tipo `conceitos`, uma família de nível 1 por onda, ou um par de
  famílias. A onda de rotulagem não move item nem muda grupo.
- **Revisão.** A IA propõe as regras. O humano revisa:
  - as regras;
  - uma amostra de linhas por conceito;
  - a lista de descrições sob cada conceito;
  - os conflitos de precedência.
- **Família pronta.** Uma família está rotulada quando duas condições valem: toda linha dos seus grupos atuais tem
  conceito, e nenhuma linha fica em conflito. Rotular uma família pode recolher linhas de outras famílias, as que estão
  alocadas no lugar errado. Essas linhas viram M nos nós onde estão.
- **Validador.** Passa a alertar linha sem conceito em família rotulada.
- **Pilotos.** Pares de famílias vizinhas:
  - 35 Higiene + 36 Saúde: regras da cirurgia e caso 2002:29015;
  - 37 Educação + 38 Recreação: regras de cursos e esporte, mais academia;
  - 6 Panificados + 12 Açúcares e confeitaria: pão francês, biscoitos e pior caso do componente gigante.
- **Calibração.** Os pilotos medem quanto da mistura apontada pela identidade de texto era ruído. Essa medida ordena as
  outras famílias pelo peso no consumo vezes a mistura estimada.
- **Execução.** Depois dos pilotos 35+36 e 37+38, todas as famílias passaram a ter cor pelo conceito automático.
  Ganharam dicionário escrito as famílias em que o automático falhava: vestuário (33, pelo quadro), serviços e taxas
  (31), outras despesas correntes (41), ativo e passivo (42 e 43) e rendas (44 a 47, com as deduções de 1995 e 2008
  separadas dos rendimentos). Alimentos, habitação, transporte e despesas diversas seguem no automático até a revisão
  humana.

### Correção dos erros de alocação

Cada caso de M vira pendência e segue o caminho de uma onda normal, sem atalho. Isso inclui a ADR 0013 (oficial
decisivo vence a série) e a conferência dos totais com o IBGE pela flag `in_total_IBGE`. Um MOVER que afaste um nó do
total do IBGE precisa de justificativa própria.

### Fora desta ADR

Esta ADR mede e colore. Não muda a R1 nem a R2.

Fica para uma ADR futura, depois dos pilotos, uma pergunta: pode existir grupo mais fino que a R1 permite, sem
`excecao_r1`, desde que publicado em vermelho nas edições em que mistura? A resposta relaxaria a R2, que hoje exige
distinção comparável em todos os anos relevantes.

## Motivos (IA)

- **Compatibilidade com o IBGE.** A cor vai na árvore que já existe. Todo nó recomendado por `nivel_comparavel` é uma
  categoria comparável com as tabelas do IBGE.
- **Erros separados.** A conta sobre conceitos separa o que vem do instrumento (E) do que vem do de-para (M). E fica
  estável enquanto os grupos são consertados, e M cai.
- **Ordem de trabalho.** Medir antes de limpar é a ordem certa, porque a rotulagem é o que encontra os erros de alocação.
  Limpar antes seria limpar sem saber onde está o erro.
- **Dicionário reproduzível.** O dicionário global guarda o julgamento de identidade num formato revisável. Algumas
  centenas de regras cobrem cerca de 20 mil descrições, o resultado se reproduz e se aplica a uma POF nova.
- **Granularidade mínima.** O critério de granularidade distingue só o que alguma edição distingue.

## Motivos (humanos)

Arthur, dono do projeto, propôs na conversa de 2026-12-29 colorir os ramos da hierarquia: azul para o que é comparável
no tempo, vermelho para a divisão útil que não vale para todos os anos. Usou cursos e esporte como paradigma.

Pediu ainda:

- que a análise considere que ainda há erros na formação dos grupos e que parte do erro é consertável;
- que a estrutura continue comparável à do IBGE.

Falta revisar os cortes de cor, os pilotos e a regra para célula sem valor na amostra.

## Consequências

- **Arquivos novos:**
  - `harmonizacao/conceitos/`;
  - `estado/conceitos.csv`;
  - `estado/cores.csv`;
  - `estado/componentes.csv`;
  - `hp_conceitos.py`;
  - `hp_cores.py`.
- **Validador:** alerta de linha sem conceito em família rotulada e alerta de conflito de precedência.
- **Constituição:** ganha a definição de conceito, o critério de granularidade, as medidas E e M e a cor. R1 a R6 não
  mudam.
- **Skill:** ONDAS.md ganha o tipo `conceitos`.
- **Estrutura atual:** a árvore, os grupos, o de-para e os valores publicados não mudam com esta ADR.
- **Onda pendente:** a onda 2026-12-29_arthurwelle_cursos-e-esporte (ADR 0016) fica fora da main até o piloto 37+38.
  Depois, ela entra como está ou vira o primeiro caso da ADR futura sobre grupos vermelhos.
- **Aprovação:** é decisão estrutural de método. Entra na main com a aprovação de outro membro ou com a dispensa
  expressa do dono do projeto.
