# 0025 — Renda não monetária no arquivo de rendas

Onda: `2027-01-01_arthurwelle_renda-nao-monetaria` · Status: aceita por Arthur (2027-01-01); aprovação de outro membro
dispensada pelo dono em 2026-12-31

## Contexto

- O arquivo de rendas (`Rendas_POF_<ano>.gz`) só tinha as rendas coletadas nos questionários de rendimento: renda
  monetária e, junto, variação patrimonial (venda de imóveis, saques e depósitos de aplicações). O rendimento não
  monetário do IBGE estava só no `RENDA_TOTAL` do arquivo de moradores.
- O IBGE não coleta o rendimento não monetário: ele o calcula a partir da despesa. A regra, nas memórias de cálculo de
  2017 e 2024, tem duas partes, por UC:
  1. soma das aquisições não monetárias (forma de aquisição 7 em diante em 2017 e 2024), fora o aluguel estimado;
  2. aluguel estimado líquido: aluguel estimado menos os gastos monetários com pequenos reparos, IPTU, taxas e seguros
     do imóvel, quando a diferença é positiva.
- As formas não monetárias são 5 a 9 em 2002, 7 a 11 em 2008 e 2017 e 7 a 12 em 2024. Em 1987 e 1995 não há aquisição
  não monetária nos microdados.
- O que o `RENDA_TOTAL` do IBGE soma muda entre edições: em 2008 é renda monetária + não monetária; em 2002, 2017 e
  2024 soma também a variação patrimonial. Em 2008 a renda monetária do IBGE inclui a retirada líquida de aplicações
  (quadro 57 menos quadro 56, por pessoa e item, quando positiva); nas outras edições essa retirada é variação
  patrimonial, fora do rendimento.
- Em 2017 os serviços recebidos sem pagamento (escola pública, SUS, doações; registros `SERVICO_NAO_MONETARIO_POF2` e
  `POF4`) ficam fora da despesa e do rendimento publicados. Em 2024 o IBGE os coleta nas despesas (forma 7, "doado ou
  fornecido pelo governo", e 8 em diante) e os soma aos dois. O governo não tem regra própria em 2024: entra pela
  forma 7, na parte 1 da regra. A diferença entre as edições está no que foi coletado, não na conta.

## Decisão

- Os scripts `3_POF_<ano>_DespesasRendas.Rmd` de 2002, 2008, 2017 e 2024 acrescentam ao arquivo de rendas, depois das
  linhas existentes, as linhas de renda não monetária, calculadas do arquivo de despesas pela regra acima:
  - `Tipo` `Renda_Nao_Monetaria_Aquisicao` (parte 1): uma linha por UC, pessoa e produto; `Codigo` 59001 (2024:
    590001); `Codigo_origem` = código do produto; `id_pes` da pessoa nas despesas individuais, vazio nas coletivas.
  - `Tipo` `Renda_Nao_Monetaria_Aluguel` (parte 2): uma linha por UC; `Codigo` 59002 (2024: 590002); `Codigo_origem`
    = código do aluguel estimado.
  - `Tipo` `Renda_Nao_Monetaria_Servico` (só 2017): os serviços dos registros `SERVICO_NAO_MONETARIO`, uma linha por
    UC, pessoa e produto; `Codigo` 59003; `in_total_IBGE = FALSE`.
- As linhas existentes ganham `Tipo`: `Renda_Monetaria` (rendimento monetário do IBGE) ou `Fora_Rendimento` (variação
  patrimonial e outros recebimentos que o IBGE não conta como rendimento). A regra de cada ano:
  - 2002: quadros 53 e 54 monetários, 55 fora;
  - 2008: quadros 53 a 55 monetários, 56 e 57 (depósitos e retiradas de aplicações) fora; a retirada líquida entra
    como linha própria, `Tipo` `Variacao_Patrimonial_Liquida`, código 59004, grupo 47003, `in_total_IBGE = TRUE`
    (onda `2027-01-01_arthurwelle_retirada-liquida-2008`);
  - 2017: códigos dos níveis 11 a 14 do tradutor de rendimento do IBGE monetários, os demais fora;
  - 2024: `in_renda_monetaria_IBGE` do próprio script.
- Colunas novas no arquivo de rendas dos quatro anos: `Tipo`, `id_uc`, `Codigo_origem`, `in_total_IBGE` (`TRUE` em
  `Renda_Monetaria` e na renda não monetária, exceto os serviços de 2017). A soma de `Valor_Mensal` com
  `in_total_IBGE == TRUE` é o rendimento total do IBGE (monetário + não monetário, sem variação patrimonial).
- Listas de gastos subtraídos do aluguel estimado: 2017 e 2024 das memórias de cálculo; 2002 e 2008 inferidas dos
  microdados, com os mesmos tipos de item (pequenos reparos, IPTU e adicionais, seguros e taxas do imóvel).
- Grupos novos, nível `49. Rendimento_nao_monetario`: 49001 aquisições (inclui 2017:59003) e 49002 aluguel estimado
  líquido.
- Os scripts que leem o arquivo de rendas mantêm o resultado anterior por padrão: ficam só com as linhas antigas,
  `Tipo %in% c("Renda_Monetaria", "Fora_Rendimento")`.

## Validação

Diferença menor que R$ 0,05 por UC entre a regra e o IBGE:

| Edição | Referência do IBGE | UCs que batem |
|---|---|---|
| 2002 | `RENDA_TOTAL` − quadros 53 e 54, UCs sem quadro 55 | 99,995% |
| 2008 | `RENDA_NAO_MONETARIA` (UCs com aluguel estimado) | 99,9% |
| 2017 | `RENDA_TOTAL` − monetária (tradutor) − variação patrimonial (memória de cálculo) | 99,9% |
| 2024 | `RENDA_TOTAL` − monetária, UCs sem variação patrimonial | 100% |

Nas UCs com variação patrimonial de 2002 e 2024 a diferença é a própria variação patrimonial, que o IBGE calcula em
termos líquidos (retiradas menos depósitos, por pessoa). Em 2008 a renda monetária (quadros 53 a 55 + retirada líquida)
bate com `RENDA_MONETARIA` em 100% das UCs.

Rendimento total médio por UC (linhas com `in_total_IBGE`): 2002 R$ 1.789,20; 2008 R$ 2.766,14 (IBGE 2.763,53; a
diferença vem da lista inferida do aluguel líquido); 2017 R$ 5.088,70 (igual ao IBGE); 2024 R$ 8.699,46 (`RENDA_TOTAL`
menos variação patrimonial). Renda não monetária: 2002 R$ 260,96; 2008 R$ 355,46; 2017 R$ 786,90 (mais R$ 353,90 dos
serviços fora do total); 2024 R$ 1.663,38.

## Motivos (IA)

Com as linhas no arquivo de rendas, a renda da UC é uma soma do arquivo, com o mesmo conceito do IBGE, e pode ser aberta
por tipo e por produto. Código e grupo próprios impedem que a renda não monetária caia em grupos de consumo (o código do
produto fica em `Codigo_origem`), como a ADR 0024 fez com as deduções na despesa. O valor aparece duas vezes, na despesa
e na renda, como no IBGE.

## Motivos (humanos)

Arthur (2027-01-01): "Pode fazer a versão completa nos quatro anos"; sobre a regra do governo em 2024: "Essa sua frase
me alerta que é preciso descrever isso no relatório".

## Consequências

- O relatório de harmonização descreve a regra, o que cada edição coleta e a validação.
- `RENDA_SERVICOS_NM` em `MORADORES_H` de 2017 (ADR 0024) é igual à soma das linhas `Renda_Nao_Monetaria_Servico`.
- A variação patrimonial segue como está no arquivo (valores brutos de depósitos e retiradas); o IBGE a calcula líquida.
  Fica marcada como `Fora_Rendimento`.
