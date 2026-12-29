"""Hierarquia de apresentação dos grupos harmonizados (fonte única).

Usada pela aba Valores (valores/gerar_valores.py) e pela aba Composição do gasto (treemap, que lê
data/valores/hierarquia.csv). Níveis:
  h0  macrogrupo: Despesas de consumo, Outras despesas correntes, Aumento do ativo, Diminuição do passivo
  h1  grupo como na POF 2017 do IBGE: Serviços e taxas dentro de Habitação, Fumo como grupo próprio,
      Viagens em Transporte; 41-43 não têm h1 (o macrogrupo já é o grupo)
  h2  Alimentação: No domicílio / Fora do domicílio
  h3  Alimentação no domicílio: grupo de alimentos (nível 1 do repositório)
  h4  subgrupo de alimentos (nível 2), só quando o grupo tem mais de um
  h5  produto harmonizado ("<Cod_harmo> <nome>"); em Fora do domicílio: 16201 refeições e 16202 alimentação escolar
Ficam fora: inventário (88888), valor declarado de imóvel (89001) e rendimentos (44-47).

Uso: python valores/hierarquia.py   (grava data/valores/hierarquia.csv)
"""
import re
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
NIVEIS = ["h0", "h1", "h2", "h3", "h4", "h5"]
ACENTO = {"Servicos_e_taxas": "Serviços e taxas", "Habitacao": "Habitação", "Vestuario": "Vestuário",
          "Transporte": "Transporte", "Higiene_e_cuidados_pessoais": "Higiene e cuidados pessoais",
          "Assistencia_a_saude": "Assistência à saúde", "Educacao": "Educação",
          "Recreacao_e_cultura": "Recreação e cultura", "Servicos_pessoais": "Serviços pessoais",
          "Despesas_diversas": "Despesas diversas", "Outras_despesas_correntes": "Outras despesas correntes",
          "Aumento_do_ativo": "Aumento do ativo", "Diminuicao_do_passivo": "Diminuição do passivo"}
FORA = {"88888", "89001"}


def _limpa(s):
    s = re.sub(r"^[0-9]+\. *", "", s)
    return ACENTO.get(s, s.replace("_", " "))


def _n1(s):
    try:
        return int(str(s).split(".")[0])
    except ValueError:
        return -1


def hierarquia(grp=None):
    """DataFrame Cod_harmo, nome, n1, h0..h5 (None onde o nível não existe), só grupos ativos na despesa."""
    if grp is None:
        grp = pd.read_csv(RAIZ / "harmonizacao/estado/grupos.csv", dtype=str, keep_default_na=False)
    g = grp[grp.status == "ativo"].copy()
    g["n1"] = g.nivel1.map(_n1)
    g = g[(g.n1 <= 43) & (g.n1 >= 1) & ~g.Cod_harmo.isin(FORA)].copy()
    g = g[~g.n1.between(17, 30)]   # não há grupos de 17 a 30; por segurança
    macro = {41: "Outras despesas correntes", 42: "Aumento do ativo", 43: "Diminuição do passivo"}
    g["h0"] = g.n1.map(lambda n: "Despesas de consumo" if n <= 40 else macro[n])

    def h1(r):
        if r.n1 <= 16:
            return "Alimentação"
        if r.n1 in (31, 32):
            return "Habitação"
        if r.Cod_harmo == "39001":
            return "Fumo"
        if r.Cod_harmo == "38006":
            return "Transporte"
        return _limpa(r.nivel1) if r.n1 <= 40 else None
    g["h1"] = g.apply(h1, axis=1)
    ali = g.n1 <= 16
    fora = g.nivel2.str.startswith("16.2")
    g["h2"] = None
    g.loc[ali, "h2"] = "No domicílio"
    g.loc[fora, "h2"] = "Fora do domicílio"
    g["h3"] = None
    g.loc[ali & ~fora, "h3"] = g.loc[ali & ~fora, "nivel1"].str.replace(r"^[0-9]+\. *", "", regex=True)
    g["h4"] = None
    g.loc[g.h3.notna(), "h4"] = g.loc[g.h3.notna(), "nivel2"].str.replace(r"^[0-9.]+ *", "", regex=True)
    unico = g[g.h3.notna()].groupby("h3").h4.transform("nunique") == 1
    g.loc[unico[unico].index, "h4"] = None
    # alimentos têm lista de membros no nome; fica o primeiro
    g["nome"] = g.nome.str.split(";").str[0].str.strip()
    g["h5"] = g.Cod_harmo + " " + g.nome
    g = g.sort_values("Cod_harmo")
    return g[["Cod_harmo", "nome", "n1", *NIVEIS]].reset_index(drop=True)


def grava(dest=None):
    h = hierarquia()
    dest = dest or RAIZ / "data" / "valores" / "hierarquia.csv"
    dest.parent.mkdir(parents=True, exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        h.to_csv(f, index=False)
    return h


if __name__ == "__main__":
    h = grava()
    print("OK", len(h), "grupos ->", RAIZ / "data/valores/hierarquia.csv")
