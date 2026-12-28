"""Pendência 2026-12-08_tales#q1: refeições recebidas sem pagar dentro de 16201 (Alimentação fora do domicílio).

Por edição (2002, 2008, 2017, 2024): valor não monetário de 16201 por tipo de local de aquisição (2002-2017, pelo
Cadastro de Locais de Aquisição da POF 2017) ou por forma (2024: doado pelo governo x por outros), % das famílias e
registros por família que recebe. R$ de janeiro de 2018 (IPCA), média mensal por UC, peso final.

Uso, da raiz do repositório:
    python harmonizacao/fonte/inspecao/nao_monetarios/refeicoes_recebidas.py C:/caminho/POF "C:/caminho/Cadastro de Locais de Aquisição.xls"
O cadastro vem em Documentacao_20230713.zip da POF 2017-2018 (FTP do IBGE).
"""
import sys, glob
from pathlib import Path
import numpy as np, pandas as pd
sys.stdout.reconfigure(encoding="utf-8"); pd.set_option("display.width", 250)
D = Path(sys.argv[1])
EST = Path(__file__).resolve().parents[3] / "estado"
OUTD = Path(__file__).resolve().parent / "saidas"
NM = {"2002": range(5, 10), "2008": range(7, 12), "2017": range(7, 12), "2024": range(7, 13)}
IPCA = {"2002": 2085.68, "2008": 2906.74, "2017": 4930.72, "2024": 7295.46}; REF = 4930.72
cad = pd.read_excel(sys.argv[2], dtype=str); cad.columns = ["c", "d"]
cad["c"] = cad.c.str.strip().astype(int); LOC = cad.set_index("c").d.to_dict()


def cat(code):
    s = LOC.get(int(code), "") if pd.notna(code) else ""
    if any(k in s for k in ("PARTICULAR", "TERCEIRO", "DOMICILIO")): return "casa/pessoa (particular)"
    if any(k in s for k in ("EMPRESA", "REFEITORIO", "LOCAL DE TRABALHO", "FABRICA", "INDUSTRIA")): return "empresa/refeitório"
    if any(k in s for k in ("ESCOLA", "CRECHE", "FACULDADE", "UNIVERSIDADE", "COLEGIO")): return "escola/creche"
    if any(k in s for k in ("RESTAURANTE", "LANCHONETE", "BAR", "PADARIA", "PIZZARIA", "CHURRASCARIA", "FAST", "CAFE", "SORVETERIA")): return "restaurante/bar/lanchonete"
    if s in ("",): return "sem local"
    return "outros (igreja, ONG, órgão público etc.)"


dep = pd.read_csv(EST / "depara.csv", dtype=str, keep_default_na=False); dep["c"] = dep.Codigo.str.lstrip("0")
L, R = [], []
for a in ["2002", "2008", "2017", "2024"]:
    fd = D / (f"POF{a}__GZ__Despesas_POF_{a}.gz" if a != "2024" else "POF2024_2025_IBGE/harmonizado/Despesas_POF_2024.gz")
    fm = D / (f"POF{a}__RDS__MORADORES_H.RDS" if a != "2024" else "POF2024_2025_IBGE/harmonizado/MORADORES_H_2024.csv.gz")
    mo = pd.read_csv(fm, usecols=lambda c: c in ("id_uc", "PESO_FINAL"), low_memory=False).drop_duplicates("id_uc").set_index("id_uc").PESO_FINAL
    d = pd.read_csv(fd, usecols=lambda c: c in ("Codigo", "id_uc", "id_pes", "LocalCompra", "FormaAquis", "Valor_Mensal"), dtype={"Codigo": str}, low_memory=False)
    d["c"] = d.Codigo.str.lstrip("0"); mp = dep[dep.Ano == a].drop_duplicates("c").set_index("c")
    d = d[d.c.map(mp.Cod_harmo) == "16201"].copy()
    d["v"] = d.Valor_Mensal * d.id_uc.map(mo).values / mo.sum() * REF / IPCA[a]
    d["nm"] = d.FormaAquis.isin(list(NM[a]))
    tot = d.v.sum(); n = d[d.nm].copy()
    if a == "2024":
        n["local"] = np.where(n.FormaAquis == 7, "doado pelo governo", np.where(n.FormaAquis == 8, "doado por outros", "outras formas não monetárias"))
    else:
        n["local"] = n.LocalCompra.map(cat)
    g = n.groupby("local").agg(v=("v", "sum"), reg=("v", "size"), ucs=("id_uc", "nunique"))
    for loc, r in g.iterrows():
        ucs = n[n.local == loc].id_uc.unique()
        L.append(dict(ano=a, local=loc, R_mes_UC_2018=r.v, pct_do_16201=100 * r.v / tot, pct_familias=100 * mo.reindex(ucs).sum() / mo.sum(),
                      registros_por_UC=r.reg / r.ucs))
    R.append(dict(ano=a, total_16201=tot, monetaria=d[~d.nm].v.sum(), nao_monetaria=n.v.sum(), pct_nm=100 * n.v.sum() / tot))
T = pd.DataFrame(L).round(2); S = pd.DataFrame(R).round(2)
print(T.to_string(index=False)); print(S.to_string(index=False))
T.to_csv(OUTD / "refeicoes_recebidas_por_local.csv", index=False, encoding="utf-8", lineterminator="\n")
S.to_csv(OUTD / "alimentacao_fora_resumo.csv", index=False, encoding="utf-8", lineterminator="\n")
