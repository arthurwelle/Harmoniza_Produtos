# Plano — 2026-12-06_arthurwelle_auditoria-2024

Tipo: `global` · grupos: 38001, 38005, 37006, 37003, 36010, 33004 · células extras: 2024:424017, 2024:430046, 2024:430047, 2024:424003, 2024:424002, 2024:423999
· pendências: — · total de células no escopo: 1300

## Por que esta onda agora (IA)

O de-para de 2024 (ADR 0011) foi feito por casamento de texto com 2017 e ainda não tinha passado por uma auditoria
independente do método que o gerou. Três testes, sobre a despesa de 2024 (média por UC, ponderada):

1. **Classificação do IBGE como juiz externo.** Os tradutores de 2017 e 2024 usam os mesmos códigos de nível
   (ex.: 1102031 Energia elétrica). Para cada categoria do IBGE, comparamos a divisão do valor entre os `Cod_harmo`
   em 2017 e 2024. Só 0,27% do valor de 2024 (59 células) está num `Cod_harmo` que aquela categoria do IBGE
   nunca teve em 2017. Quase tudo são aulas de esporte do quadro 429, que o IBGE passou de Educação (110703) para
   Recreação (110804) em 2024.
2. **Descrição igual após normalização** (sem acento, espaço e pontuação). 4.891 células de 2024 têm a mesma
   descrição de algum item de 2017. Só 2 estão em grupo diferente do de 2017: `2024:424017 CONTRA-BAIXO` (erro de
   grafia: 2017 escreve "CONTRABAIXO") e um AGREGADO (esperado).
3. **Descrição diferente.** 21,2% da despesa de 2024 entrou por texto aproximado ou pelo passo 4 da entrada.
   Conferidas à mão as 45 maiores células (91% desse valor): todas seguem a célula análoga de 2017.

Sobre os códigos: nenhum código de item de 2024 coincide com os de 2017 (0 de 4.858 pares 1:1 com descrição
idêntica). O IBGE renumerou os quadros (72→372, 74→374, 39→419, 24→402) e manteve os 3 últimos dígitos do item em
74% desses pares (54% do valor). A ponte entre os anos é o `Cod_harmo`, não o código.

Alternativa considerada: ampliar para a família de recreação inteira (instrumentos musicais divididos entre 38001 e
38005 desde 2017). Fica como pendência: é questão da base, não da entrada de 2024.

## Por que esta onda agora (humano)

Arthur (2026-12-06), ao ver que itens iguais de 2017 e 2024 têm códigos diferentes: "isso me parece que a
harmonização de 2024 não foi feita com tanto cuidado assim [...] isso mudaria todos os resultados que usem 2024 em
qualquer análise". Pediu a avaliação e, depois dela, esta onda com as descobertas.

## Hipóteses iniciais

- Os erros de 2024 são raros e pequenos; concentram-se onde o texto mudou (grafia, desdobramento de itens) e não
  onde a descrição é idêntica.
- Onde o IBGE reclassificou um item entre 2017 e 2024, a harmonização deve manter o grupo de 2017 (R8).
