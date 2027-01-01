"""Inspeção das aquisições não monetárias por grupo harmonizado, POF 2002-2003 a 2024-2025.

Pedido do Arthur (07/12/2026). Usa as mesmas regras de valores/gerar_valores.py:
  - formas de aquisição não monetárias: 2002 = 5-9; 2008 e 2017 = 7-11; 2024 = 7-12 (vazio e 0 são monetários);
  - aluguel estimado separado (2002/2008: 10090; 2017: 1; 2024: 102001);
  - INSS de doméstico e deduções fora; só grupos de consumo (níveis 1-16 e 31-40);
  - média mensal por UC (inclui quem não comprou), peso final, R$ de janeiro de 2018 (IPCA, como no site).
1987 e 1995 não registram aquisição não monetária e ficam de fora.

Uso, da raiz do repositório (a pasta dos microdados aceita os dois arranjos de nomes usados no grupo):
    python harmonizacao/fonte/inspecao/nao_monetarios/inspecao_nao_monetarios.py C:/caminho/POF

Saídas em harmonizacao/fonte/inspecao/nao_monetarios/saidas/:
  forma_por_edicao.csv       % do consumo por forma de aquisição, por edição
  grupo_por_edicao.csv       por grupo e edição: total, monetário, não monetário por forma
  nao_monetarios_2024_top.csv  códigos de 2024 com mais valor não monetário e o mesmo grupo em 2017
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd

RAIZ = Path(__file__).resolve().parents[4]
EST = RAIZ / "harmonizacao" / "estado"
OUT = Path(__file__).resolve().parent / "saidas"
POF = Path(sys.argv[1] if len(sys.argv) > 1 else "C:/Users/arthur/Desktop/POF")
ANOS = ["2002", "2008", "2017", "2024"]
IPCA = {"2002": 2085.68, "2008": 2906.74, "2017": 4930.72, "2024": 7295.46}; REF = 4930.72
ALUG = {"2002": "10090", "2008": "10090", "2017": "1", "2024": "102001"}
FORMA = {"2002": {5: "doação", 6: "retirada do negócio", 7: "troca", 8: "produção própria", 9: "outra"},
         "2008": {7: "doação", 8: "retirada do negócio", 9: "troca", 10: "produção própria", 11: "outra"},
         "2017": {7: "doação", 8: "retirada do negócio", 9: "troca", 10: "produção própria", 11: "outra"},
         "2024": {7: "doação do governo", 8: "doação de outros", 9: "retirada do negócio", 10: "troca", 11: "produção própria", 12: "outra"}}


def achar(ano, tipo):
    """Arranjo do site (POF{ano}/GZ/Despesas_POF_{ano}.parquet ou .gz) ou o de arquivos soltos (POF{ano}__GZ__Despesas_POF_{ano}.gz)."""
    cands = {"desp": [POF / f"POF{ano}" / "GZ" / f"Despesas_POF_{ano}.parquet", POF / f"POF{ano}" / "GZ" / f"Despesas_POF_{ano}.gz", POF / f"POF{ano}__GZ__Despesas_POF_{ano}.gz",
                      POF / "POF2024_2025_IBGE" / "harmonizado" / "Despesas_POF_2024.gz"],
             "mor": [POF / f"POF{ano}" / "RDS" / "MORADORES_H.RDS", POF / f"POF{ano}__RDS__MORADORES_H.RDS",
                     POF / "POF2024_2025_IBGE" / "harmonizado" / "MORADORES_H_2024.csv.gz"]}[tipo]
    for c in cands:
        if c.exists() and (ano == "2024" or "2024" not in c.name):
            return c
    raise FileNotFoundError(f"{tipo} {ano}: {cands}")


dep = pd.read_csv(EST / "depara.csv", dtype=str, keep_default_na=False); dep["c"] = dep.Codigo.str.lstrip("0")
grp = pd.read_csv(EST / "grupos.csv", dtype=str).fillna("")
grp = grp[grp.status == "ativo"].drop_duplicates("Cod_harmo"); grp["n1n"] = grp.nivel1.str.extract(r"^(\d+)")[0].astype(float)
CONS = grp[grp.n1n.between(1, 16) | grp.n1n.between(31, 40)].set_index("Cod_harmo")
NOME = CONS.nome.to_dict(); N1 = CONS.nivel1.to_dict()
L1, L2, L3 = [], [], {}
for a in ANOS:
    mo = pd.read_csv(achar(a, "mor"), usecols=lambda c: c in ("id_uc", "PESO_FINAL"), low_memory=False).drop_duplicates("id_uc").set_index("id_uc").PESO_FINAL
    fd, cd = achar(a, "desp"), ["Codigo", "id_uc", "Tipo", "FormaAquis", "Valor_Mensal"]
    d = pd.read_parquet(fd, columns=cd).astype({"Codigo": str}) if fd.suffix == ".parquet" else pd.read_csv(fd, usecols=cd, dtype={"Codigo": str})
    d = d[~(d.Tipo.eq("INSS") | d.Tipo.fillna("").str.startswith("Deduc"))]
    d["c"] = d.Codigo.str.lstrip("0"); mp = dep[dep.Ano == a].drop_duplicates("c").set_index("c")
    d["g"] = d.c.map(mp.Cod_harmo); d["desc"] = d.c.map(mp.Descri_Item)
    d = d[d.g.isin(NOME)]
    d["v"] = d.Valor_Mensal * d.id_uc.map(mo).values / mo.sum() * REF / IPCA[a]
    d["forma"] = d.FormaAquis.map(FORMA[a]).fillna("monetária")
    d.loc[d.c == ALUG[a], "forma"] = "aluguel estimado"
    tot = d.v.sum()
    for fo, v in d.groupby("forma").v.sum().items():
        L1.append(dict(ano=a, forma=fo, R_mes_por_UC_2018=round(v, 4), pct_consumo_total=round(100 * v / tot, 4)))
    t = d.pivot_table(index="g", columns="forma", values="v", aggfunc="sum", fill_value=0)
    for g, r in t.iterrows():
        tg = r.sum(); mon = r.get("monetária", 0)
        L2.append(dict(ano=a, Cod_harmo=g, nome=NOME[g], nivel1=N1[g], total=tg, monetaria=mon, nao_monetaria=tg - mon,
                       pct_nao_monetaria=100 * (tg - mon) / tg if tg else np.nan, aluguel_estimado=r.get("aluguel estimado", 0),
                       **{f"nm_{k}": r.get(k, 0) for k in FORMA[a].values()}))
    L3[a] = d[d.forma != "monetária"].groupby(["g", "c", "desc", "forma"]).v.sum().reset_index()
    print(a, "ok; consumo total R$", round(tot, 2), "por UC (jan/2018)")
OUT.mkdir(exist_ok=True)
pd.DataFrame(L1).to_csv(OUT / "forma_por_edicao.csv", index=False, encoding="utf-8", lineterminator="\n")
T2 = pd.DataFrame(L2).round(4); T2.to_csv(OUT / "grupo_por_edicao.csv", index=False, encoding="utf-8", lineterminator="\n")
g17 = T2[T2.ano == "2017"].set_index("Cod_harmo")
c24 = L3["2024"].sort_values("v", ascending=False).head(60).copy()
c24["grupo"] = c24.g.map(NOME); c24["pct_nm_grupo_2017"] = c24.g.map(g17.pct_nao_monetaria)
c24.rename(columns={"g": "Cod_harmo", "c": "Codigo", "v": "R_mes_por_UC_2018"}).round(4).to_csv(OUT / "nao_monetarios_2024_top.csv", index=False,
                                                                                                encoding="utf-8", lineterminator="\n")
print(pd.DataFrame(L1).pivot_table(index="forma", columns="ano", values="pct_consumo_total").round(2).to_string())
