# 0013 — Documentação oficial decisiva do IBGE vence a série entre edições

Onda: nenhuma (decisão de método) · Decisões: nenhuma · Status: **aceita**
· Data: 2026-12-12 · Substitui em parte o critério "Série antes do IBGE" da ADR 0007

## Contexto

Na hierarquia de evidência (`CONSTITUICAO.md`) o tradutor do IBGE é nível 4: serve "para confirmar ou contestar, nunca
decide sozinho" (ADR 0006). A ADR 0007 reforça isso: "quando as outras edições concordam entre si no mesmo conceito de
quadro, a série prevalece sobre o tradutor do IBGE". Na prática, a maioria das edições decide.

Esse critério falha quando a maioria carrega um erro de mapeamento herdado. Caso real (auditoria da folha 32,
2026-10-21): VELA DE ANIVERSARIO e VAPORIZADOR ELETRICO (CONTRA INSETOS) estavam em 32003 (Mobiliários) em 1987 e 1995
e em 32002 (Artigos de limpeza) em 2002, 2008 e 2017. A leitura pela maioria mandava tudo para 32002. O
`Tradutor_Despesa_Geral.xls` (2017) e o `Despesa total 2008-2009.doc` classificam os códigos 86067 e 86068 como
"Mobiliário e artigos do lar". A maioria estava errada, e a edição minoritária, certa.

Além disso, o IBGE publica a despesa e a renda em documentos **separados** em 2008 e 2017. Conferir só o documento de
despesa leva a concluir "sem cobertura oficial" para folhas de renda (N1 44 e 47), que na verdade têm fonte própria
(`Renda 2008 - 2009.doc`, `Tradutor_Rendimento.xls`, `Variação Patrimonial.doc`).

## Opções consideradas

1. Manter como está (série antes do IBGE). Mantém o erro herdado quando a maioria está errada.
2. Subir o oficial para o topo sempre que existir. Tradutores de granularidade grossa contradiriam distinções finas
   que a harmonização preserva de propósito (por exemplo, gastos de viagem em 38006, que o IBGE distribui).
3. Subir o oficial **só quando decisivo**, mantendo a R1 como restrição inviolável (escolhida).

## Decisão

1. **Oficial decisivo.** Documentação oficial da POF (Cadastro de Produtos, tradutor de despesa ou de rendimento) é
   decisiva quando traz uma **faixa de código nomeada** ou uma **linha explícita** de tradutor para o código da célula
   (por exemplo, `Nivel_0..5` em 2017, "6.9 - Material de tratamento" em 2008). **Não é decisivo**: vizinhança de código
   num cadastro plano, sem coluna de grupo (1987 e 1995); o nome do item; o sinal G ou L do `hp_ibge.py auditar`
   sozinho; uma divergência que seja convenção da harmonização (ver ADR 0007, viagens em 38006).
2. **Precedência.** Quando o oficial é decisivo para a célula, ele prevalece sobre a maioria das edições e sobre o
   critério "série antes do IBGE" da ADR 0007. Fica inalterado o restante da ADR 0007 (quadro antes de descrição,
   revisão humana antes da IA, R2 antes de unir, R8 nos empates).
3. **R1 continua restrição.** O oficial decisivo escolhe o grupo **dentro do que a R1 permite**. Uma junção feita
   pelo IBGE numa célula não pode ser desfeita por causa de um tradutor. A cadeia da R1 é calculada com
   `hp_particao.py`, como antes.
4. **Despesa e renda são documentos separados.** Ao registrar "sem cobertura oficial" para uma folha, a evidência cita
   o documento de despesa **e** o de renda (2008: `Despesa total 2008-2009.doc` e `Renda 2008 - 2009.doc`; 2017:
   `Tradutor_Despesa_Geral.xls` e `Tradutor_Rendimento.xls`, mais `Variação Patrimonial.doc`).
5. **Registro (R7).** Decisão que contraria a série porque o oficial é decisivo traz no campo `evidencia` o
   arquivo, a linha ou a faixa do documento oficial e o ano, e usa `conflito` e `revoga` se contradizer decisão ou regra
   anterior. Não é silencioso.
6. **Sem oficial decisivo.** Para a escolha entre grupos que a R1 e o oficial não resolvem, o código bruto da célula
   (posição no cadastro daquela edição, códigos vizinhos e nome literal do item) pesa mais do que a maioria das
   edições. A maioria sozinha deixa de bastar para um MOVER; a R8 (conservadorismo) continua valendo nos empates.

Fica **fora desta ADR** a ampliação do `hp_ibge.py` para ler os cadastros de 1987, 1995 e 2002 e os documentos de
renda. Enquanto isso, a onda cita o arquivo oficial consultado no campo `evidencia`.

## Motivos (IA)

R6: decidir olhando a família inteira inclui a fonte oficial quando ela é inequívoca. O caso da vela de aniversário
mostra que a hierarquia atual propaga um erro herdado em vez de corrigi-lo. A restrição a "decisivo" evita o risco da
opção 2, e a manutenção da R1 evita separar o que o IBGE juntou.

## Motivos (humanos)

Decisões tomadas com base na "maioria" das edições podem propagar erros do mapeamento inicial do projeto. Exemplo: um item está na categoria X em 1987, 1995, 2002 e 2008, e na categoria Y em 2017. Pela maioria, o item de 2017 iria para X. Mas a presença do item em X nesses quatro anos pode ter sido um erro de mapeamento, e a documentação oficial do IBGE mostrar que o correto é Y. Nesse caso, todas as edições devem seguir o que o oficial indica, mesmo sendo a minoria.

Nas revisões de folha já feitas, usar o cadastro do IBGE como referência de maior prioridade tornou a harmonização muito mais assertiva. Por isso o oficial decisivo passa a ter prioridade na metodologia de revisão.

## Consequências

- Ondas já fechadas não são refeitas. Uma decisão da v3 ou da v4 que contrarie um oficial decisivo pode ser revogada
  numa onda nova, com `revoga`.
- A auditoria por oficial passa a ser uma checagem explícita no diagnóstico da onda (`SKILL.md`, passo 2).
- Ações de auditoria de folha que seguem esse critério podem ser aplicadas pelo fluxo de ondas sem entrar em
  conflito com a ADR 0007 nos pontos cobertos por esta ADR.
- O item 6 é separável: se for revogado, as demais decisões continuam valendo.
