"""Gera data/valores/valores.json, lido pela aba Valores (valores/index.html).

Para cada grupo de consumo da harmonização do repositório (harmonizacao/estado/) e para cada nó
agregado da hierarquia de apresentação (valores/hierarquia.py, a mesma da aba Composição do gasto),
em cada edição da POF e recorte, calcula:
  - prevalência: % das unidades de consumo (UCs) com gasto no grupo (no nó: em algum grupo dele);
  - % do nível acima: participação no gasto do nó pai da hierarquia;
  - % do consumo e % do consumo sem aluguel (31001);
  - gasto médio mensal por UC (inclui quem não comprou), em R$ de janeiro de 2018 (IPCA).
Recortes: Brasil (2002 em diante) e regiões metropolitanas (RGMT preenchido; as seis edições).
Despesa: monetária (padrão do site; única comparável nas seis edições, porque 1987 e 1995 não
registram aquisição não monetária) e total (monetária e não monetária, como o IBGE).

Entrada: os bancos de despesa harmonizados (GZ) e de moradores (MORADORES_H.RDS, que é CSV) de cada
edição, gerados pelos Rmd 1-3 de cada ano. Uso, da raiz do repositório:

    python valores/gerar_valores.py C:/Users/arthur/Desktop/POF

Sem intervalos de confiança (o desenho amostral fica para depois).
"""
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hierarquia import grava as grava_hierarquia  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
POF = Path(sys.argv[1] if len(sys.argv) > 1 else "C:/Users/arthur/Desktop/POF")
ANOS = ["1987", "1995", "2002", "2008", "2017", "2024"]
EDICAO = {"1987": "1987-1988", "1995": "1995-1996", "2002": "2002-2003", "2008": "2008-2009", "2017": "2017-2018", "2024": "2024-2025"}
DESPESAS = {a: POF / f"POF{a}" / "GZ" / f"Despesas_POF_{a}.parquet" for a in ANOS}
# IPCA (número-índice, dez/1993 = 100) do mês de referência de cada edição; fonte: IBGE, série 433
# (mesmos meses de referência que pofanalise::pof_deflacionar). 1987 está em cruzados: sem deflator.
# 2024-2025: referência maio de 2025 (mês em que o DEFLATOR dos microdados vale 1; IPCA mai/2025, SIDRA t.1737).
IPCA = {"1995": 1348.48, "2002": 2085.68, "2008": 2906.74, "2017": 4930.72, "2024": 7295.46}
IPCA_REF = 4930.72
ALUGUEL = "31001"
# formas de aquisição não monetárias (V9002) por edição. 1987 não tem a variável e 1995 não
# registra aquisição não monetária. 2002 e 2008 deduzidos dos itens de cada código (o layout do
# IBGE não os lista): 2002 5 doação, 6 retirada do negócio, 7 troca, 8 produção própria, 9 outra;
# 2008 e 2017 7 doação, 8 retirada, 9 troca, 10 produção própria, 11 outra; 2024 7 doado pelo
# governo, 8 doado por outros, 9 retirada, 10 troca, 11 produção própria, 12 outra. Código 0
# (contas de luz, água e telefone em 2002 e 2008) e vazio são monetários.
NAO_MON = {"2002": range(5, 10), "2008": range(7, 12), "2017": range(7, 12), "2024": range(7, 13)}
# aluguel estimado (não monetário) por edição; 1995 não tem o item
ALUG_EST = {"1987": "998", "2002": "10090", "2008": "10090", "2017": "1", "2024": "102001"}
MODOS = ["mon", "tot"]


def ucs(ano):
    m = pd.read_csv(POF / f"POF{ano}" / "RDS" / "MORADORES_H.RDS", low_memory=False,
                    usecols=lambda c: c in ("id_uc", "RGMT", "PESO_FINAL", "Peso"))
    u = m.drop_duplicates("id_uc").set_index("id_uc")
    if ano == "1995":  # peso só no arquivo de domicílios
        d = pd.read_csv(POF / "POF1995" / "RDS" / "DOMICILIOS.RDS", low_memory=False)
        d["id_dom"] = d.V0030 * 10**6 + d.V0050 * 10**3 + d.V0060 * 100 + d.V0065
        u["w"] = (u.index.to_series() // 100).map(d.groupby("id_dom").V0518.first())
    else:
        u["w"] = u["PESO_FINAL"] if "PESO_FINAL" in u else u["Peso"]
    u["rm"] = u["RGMT"].notna()
    return u[["w", "rm"]]


def arvore_consumo(hier, grp):
    """Nós da aba Valores: raiz (consumo), agregados da hierarquia e produtos (folhas).

    Agregado com um filho só é trocado pelo filho (ex.: Fumo, Fora do domicílio).
    Devolve lista de nós {nome, pai, cod, n1, n2, prods} em ordem de profundidade.
    """
    h = hier[hier.h0 == "Despesas de consumo"]
    info = grp.set_index("Cod_harmo")
    raiz = {"nome": "Despesas de consumo", "filhos": {}, "cod": ""}
    for r in h.itertuples():
        no = raiz
        for nv in (r.h1, r.h2, r.h3, r.h4):
            if isinstance(nv, str) and nv:
                no = no["filhos"].setdefault(("a", nv), {"nome": nv, "filhos": {}, "cod": ""})
        no["filhos"][("p", r.Cod_harmo)] = {"nome": info.at[r.Cod_harmo, "nome"], "filhos": {},
                                            "cod": r.Cod_harmo}

    def colapsa(no):
        fs = [colapsa(f) for f in no["filhos"].values()]
        no["filhos"] = fs
        if not no["cod"] and len(fs) == 1 and no is not raiz:
            return fs[0]
        return no
    colapsa(raiz)
    nos = []

    def percorre(no, pai):
        k = len(nos)
        cod = no["cod"]
        nos.append({"nome": no["nome"], "pai": pai, "cod": cod,
                    "n1": info.at[cod, "nivel1"] if cod else "", "n2": info.at[cod, "nivel2"] if cod else ""})
        prods = [cod] if cod else []
        for f in no["filhos"]:
            prods += percorre(f, k)
        nos[k]["prods"] = prods
        return prods
    percorre(raiz, -1)
    return nos


def main():
    dep = pd.read_csv(RAIZ / "harmonizacao/estado/depara.csv", dtype=str, keep_default_na=False)
    grp = pd.read_csv(RAIZ / "harmonizacao/estado/grupos.csv", dtype=str, keep_default_na=False)
    grp = grp[grp.status == "ativo"].copy()
    hier = grava_hierarquia()   # data/valores/hierarquia.csv, também lido pela aba Composição do gasto
    nos = arvore_consumo(hier, grp)
    cons_set = {n["cod"] for n in nos if n["cod"]}
    cons_lista = sorted(cons_set)
    dep["c"] = dep.Codigo.str.lstrip("0")
    mapa = {a: dep[dep.Ano == a].drop_duplicates("c").set_index("c").Cod_harmo for a in ANOS}
    no_depara = {a: set(dep[dep.Ano == a].Cod_harmo) for a in ANOS}

    linhas, totais, checagem = [], [], {}
    for a in ANOS:
        u = ucs(a)
        cols = ["Codigo", "id_uc", "Valor_Mensal"] + (["Tipo"] if a != "1987" else []) + \
            (["FormaAquis"] if a in NAO_MON else [])
        d = pd.read_parquet(DESPESAS[a], columns=cols)
        d["Codigo"] = d.Codigo.astype(str)
        d["g"] = d.Codigo.str.lstrip("0").map(mapa[a])
        d["mon"] = True
        if a in NAO_MON:
            d.loc[d.FormaAquis.isin(list(NAO_MON[a])), "mon"] = False
        if a in ALUG_EST:
            d.loc[d.Codigo.str.lstrip("0") == ALUG_EST[a], "mon"] = False
        checagem[a] = {"sem_grupo_%valor": round(100 * d.loc[d.g.isna(), "Valor_Mensal"].abs().sum()
                                                  / d.Valor_Mensal.abs().sum(), 4)}
        if "Tipo" in d:  # como pofanalise: INSS de doméstico e deduções não são consumo;
            # serviços não monetários de 2017 ficam fora do total do IBGE
            fora = (d.Tipo == "INSS") | d.Tipo.str.startswith("Deducao") | d.Tipo.str.startswith("Servico_Nao_Monetario")
            d.loc[fora, "g"] = None
        d = d[d.g.isin(cons_set)]
        codigos_micro = set(d.Codigo.str.lstrip("0"))
        tem_registro = {g for g in cons_set
                        if set(mapa[a][mapa[a] == g].index) & codigos_micro}
        fator = IPCA_REF / IPCA[a] if a in IPCA else np.nan
        for modo in MODOS:
            dm = d[d.mon] if modo == "mon" else d
            uc_g = dm.groupby(["id_uc", "g"]).Valor_Mensal.sum().unstack(fill_value=0.0)
            uc_g = uc_g.reindex(index=u.index, columns=cons_lista, fill_value=0.0)
            for rec, dom in (("Brasil", pd.Series(True, index=u.index)), ("Regiões metropolitanas", u.rm)):
                if rec == "Brasil" and a in ("1987", "1995"):
                    continue
                w = u.w[dom]
                sw = w.sum()
                x = uc_g[dom]
                gasto = x.mul(w, axis=0).sum()
                alug = gasto.get(ALUGUEL, 0.0)
                vals = []
                for n in nos:
                    xn = x[n["prods"]].sum(axis=1) if len(n["prods"]) > 1 else x[n["prods"][0]]
                    v = float(gasto[n["prods"]].sum())
                    prev = float((xn > 0).mul(w).sum() / sw * 100)
                    vals.append((v, prev))
                total = vals[0][0]
                total_sa = total - alug
                totais.append({"ano": a, "recorte": rec, "modo": modo, "n_uc": int(dom.sum()),
                               "consumo_medio_2018": None if np.isnan(fator) else round(total / sw * fator, 2)})
                for k, n in enumerate(nos):
                    ps = n["prods"]
                    v, prev = vals[k]
                    if not any(g in no_depara[a] for g in ps):
                        st = "ausente"
                    elif not any(g in tem_registro for g in ps):
                        st = "sem_registro"
                    elif v == 0:
                        st = "sem_compra"
                    else:
                        st = "ok"
                    vp = vals[n["pai"]][0] if n["pai"] >= 0 else None
                    v_sa = v - (alug if ALUGUEL in ps else 0.0)
                    nd = st == "ausente"
                    linhas.append({
                        "ano": a, "recorte": rec, "modo": modo, "no": k, "cod": n["cod"], "status": st,
                        "prev": None if nd else round(prev, 4),
                        "cat": None if nd or not vp else round(100 * v / vp, 4),
                        "tot": None if nd else round(100 * v / total, 5),
                        "tot_sa": None if nd or n["cod"] == ALUGUEL else round(100 * v_sa / total_sa, 5),
                        "gasto": None if nd or np.isnan(fator) else round(v / sw * fator, 4)})
        print(a, "ok", checagem[a])

    regras = pd.read_csv(RAIZ / "harmonizacao/estado/regras.csv", dtype=str, keep_default_na=False)
    aus = {}
    for r in regras[(regras.tipo == "ausencia_estrutural") & (regras.status == "ativa")].itertuples():
        for g in r.grupos.split(";"):
            for an in r.anos.split(";"):
                aus.setdefault(g, {})[an] = r.enunciado
    saida_nos = [{"nome": n["nome"], "pai": n["pai"], "cod": n["cod"], "n1": n["n1"], "n2": n["n2"],
                  "ausencia": aus.get(n["cod"], {}) if n["cod"] else {}} for n in nos]
    ST = {"ok": 0, "ausente": 1, "sem_registro": 3, "sem_compra": 4}
    REC = {"Brasil": 0, "Regiões metropolitanas": 1}
    valores = [[l["no"], ANOS.index(l["ano"]), REC[l["recorte"]], l["prev"], l["cat"], l["tot"],
                l["tot_sa"], l["gasto"], ST[l["status"]], MODOS.index(l["modo"])] for l in linhas]
    try:
        commit = subprocess.run(["git", "log", "-1", "--format=%h %ad %s", "--date=short"], cwd=RAIZ,
                                capture_output=True, text=True, encoding="utf-8").stdout.strip()
    except OSError:
        commit = ""
    out = {"gerado": date.today().isoformat(), "commit": commit, "edicoes": [EDICAO[a] for a in ANOS], "modos": MODOS,
           "nos": saida_nos, "valores": valores, "totais": totais, "checagem": checagem}
    dest = RAIZ / "data" / "valores"
    dest.mkdir(parents=True, exist_ok=True)
    with open(dest / "valores.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    # caminho de cada nó para o CSV
    cam = []
    for n in nos:
        cam.append((cam[n["pai"]] + " > " if n["pai"] >= 0 else "") + n["nome"])
    tab = pd.DataFrame(linhas)
    tab.insert(0, "caminho", tab.no.map(dict(enumerate(cam))))
    tab = tab.drop(columns="no")
    with open(dest / "valores.csv", "w", encoding="utf-8-sig", newline="\n") as f:
        tab.to_csv(f, index=False, sep=";")
    print("OK", len(nos), "nós (", len(cons_set), "grupos),", len(valores), "linhas ->", dest)


if __name__ == "__main__":
    main()
