# Explorador da Harmonização de produtos POF 1987–2017

Site estático para explorar e criticar a harmonização dos produtos das POF
(1987, 1995, 2002, 2008, 2017). No ar em <https://arthurwelle.github.io/Harmoniza_Produtos/>.

## Duas listas, um botão

O botão no topo troca a classificação do site inteiro (árvore, colunas dos anos, busca, vizinhos):

| Lista | De onde vem | Para que serve |
|---|---|---|
| **Repositório** | `data/estado/`, gerado de `harmonizacao/estado/` pela skill `harmoniza-pof` | a harmonização revisada em ondas, com o motivo de cada decisão no próprio item |
| **Google Drive** | planilha master, lida ao vivo (abas FINAL e TodosJuntos) | o que está na planilha neste momento |

Ao abrir uma folha, a faixa **"Na lista X, estes códigos estão em:"** mostra onde os mesmos códigos caem na
outra lista, e o link leva direto até lá. É assim que se compara uma com a outra.

Link direto para uma folha: `index.html?folha=36006&lista=repo`.

## Painéis
- **Árvore** (esquerda): navega N1 › N2 › folha, com busca. O selo *só aqui* marca folha que não existe na outra
  lista (aparece depois que a outra lista foi carregada uma vez).
- **5 anos** (centro): produtos da folha em cinco colunas. Borda verde e nota curta = célula movida por uma
  decisão registrada (onda, id e motivo; o texto completo fica no tooltip). Borda vermelha = o mesmo
  código original aparece em mais de uma folha, o que é erro.
- **Contexto** (direita): *Vizinhos* mostra as outras folhas do mesmo N2; *Busca global* varre os 48 mil produtos.
- **⚑ Apontar problema**: manda para a planilha de sugestões (Google Forms). A skill importa esses apontamentos
  como pendências com `hp_form.py`.

## Aba Valores ao longo do tempo

`valores/index.html` mostra, para cada grupo de consumo da lista do Repositório, a prevalência (% das famílias com
gasto), o % do gasto da categoria, o % do consumo (com e sem aluguel) e o gasto médio mensal em R$ de jan/2018, nas
seis edições, para o Brasil (2002 em diante) e as regiões metropolitanas. Despesa monetária (padrão, comparável
nas seis edições: 1987 e 1995 não registram aquisição não monetária) ou total (com a não monetária e o aluguel
estimado, como o IBGE; em 2024 inclui o que é fornecido pelo governo, como escola pública e SUS).
Inspirada na ferramenta [Produtos da POF](https://talesalonso1996-ops.github.io/pof-produtos/), de Tales Alonso.

Os números vêm de `data/valores/valores.json` (e `valores.csv`), gerados a partir dos microdados harmonizados locais:

```bash
python valores/gerar_valores.py C:/Users/arthur/Desktop/POF   # pasta com POF<ano>/GZ e POF<ano>/RDS
```

Rodar de novo depois de cada onda que mude o de-para (depois do `hp_site.py`).

A tabela é uma árvore colapsável: grupos de consumo reunidos pela hierarquia de `valores/hierarquia.py`
(grupos da POF 2017 do IBGE; na Alimentação, no domicílio por grupo e subgrupo de alimentos, e fora do domicílio).
O mesmo script grava `data/valores/hierarquia.csv`, que a aba Composição do gasto também usa.

## Aba Composição do gasto

`composicao/index.html` mostra a despesa média mensal por UC como mapa de áreas (treemap) aninhado, de 1987 a 2024,
para todas as UCs e para os 10% mais pobres e mais ricos, com o gráfico de evolução de cada caixa entre as edições.
O arquivo é gerado fora do repositório, pela pasta `Treemap` ao lado do clone (`R/01_prepara_dados.R` e
`R/02_monta_html.R`), a partir dos microdados harmonizados e de `data/valores/hierarquia.csv`.

## Regenerar os dados da lista do repositório

```bash
python .claude/skills/harmoniza-pof/scripts/hp_site.py     # escreve data/estado/{folhas,produtos,meta}
```

Rodar ao fim de cada onda, antes do commit (está no passo 5 da SKILL.md). Servir localmente com
`python -m http.server` na raiz do repositório; abrir por `file://` não funciona.

## Histórico
- `inicial/` é a página do fluxo antigo (Google Form + `aplicar_sugestoes.Rmd`), mantida para consulta.
- `data/folhas.csv` e `data/produtos.csv` na raiz de `data/` são da tentativa de junho de 2026 e não são mais
  usados pelo site.
