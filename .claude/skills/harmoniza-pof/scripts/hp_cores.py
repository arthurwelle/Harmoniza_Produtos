"""Mistura estrutural (E), erro de alocação (M) e cor por nó da árvore × edição (ADR 0017).

Uso:
  python hp_cores.py [--valores data/valores] [--familias 37,38]

Lê estado/depara.csv, grupos.csv e regras.csv, o dicionário de conceitos (via hp_conceitos) e o valor das células
(data/valores/coleta_celulas.csv × valores.csv, despesa monetária, regiões metropolitanas). Grava:
  estado/cores.csv        no, nivel, nome, ano, valor, E, M, E_itens, M_itens, rotulado, cor
  estado/componentes.csv  conceito, grupo_nativo, componente, familias_do_componente
  conceitos/_cores.md     resumo
  conceitos/_celulas.csv  células com mistura (E) ou erro de alocação (M), nível grupo

Linha sem conceito vira o conceito próprio `?<grupo atual>`, cujo nativo é o grupo atual: família não rotulada
sai limpa por construção, e a coluna `rotulado` diz quanto do nó tem conceito de verdade.
Grupo nativo do conceito: o que o recebe em mais edições (desempate: valor, depois nº de linhas).
Para cada célula do nó n: N = nós nativos (no nível de n) dos seus conceitos, sem `agregado`.
  N == {n} limpa · n ∈ N e |N| > 1 mistura estrutural (E) · n ∉ N erro de alocação (M).
Parte que falta: F = valor dos conceitos nativos de n que está em células mistas de outros nós, sobre o valor de
n mais essa parte; F_aloc = o mesmo para células de outros nós inteiras de conceitos de n (erro de alocação).
Cor = max(E, F). Cinza só quando o nó não tem item nem parte em outro nó.
Exceções R1 não tiram a célula de E (a exceção permite a divisão; E mostra o custo); só cortam componentes.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from pathlib import Path

import pandas as pd

from hp_comum import ANOS, carrega_estado, dir_estado, grava_csv, grava_texto, raiz_repo, separa
from hp_conceitos import aplica, carrega_dicionario, dir_conceitos, familia_de
from hp_particao import UniaoBusca, parse_excecoes

CORTES = (1.0, 5.0)
NIVEIS = ["n1", "n2", "g"]


def cor_de(e: float, tem: bool) -> str:
    if not tem:
        return "cinza"
    return "azul" if e < CORTES[0] else ("amarelo" if e <= CORTES[1] else "vermelho")


def valor_celulas(dv: Path) -> dict[str, float]:
    v = pd.read_csv(dv / "valores.csv", sep=";", encoding="utf-8-sig", dtype={"cod": str, "ano": str})
    v = v[(v.recorte == "Regiões metropolitanas") & (v.modo == "mon") & v.cod.notna()]
    vt = v.set_index(["cod", "ano"]).tot.to_dict()
    cc = pd.read_csv(dv / "coleta_celulas.csv", dtype=str)
    pct = pd.to_numeric(cc.pct_grupo, errors="coerce").fillna(0)
    return {f"{a}:{c}": p / 100 * vt.get((h, a), 0.0) for a, c, h, p in zip(cc.ano, cc.codigo, cc.cod_harmo, pct)}


def calcula(est: dict, tab: pd.DataFrame, vcel: dict[str, float]):
    g = est["grupos"]
    g = g[g.status == "ativo"].set_index("Cod_harmo")
    caminho = {h: (f"n1:{r.nivel1}", f"n2:{r.nivel1}|{r.nivel2}", f"g:{h}") for h, r in g.iterrows()}
    nome = {}
    for h, r in g.iterrows():
        nome[f"n1:{r.nivel1}"] = r.nivel1
        nome[f"n2:{r.nivel1}|{r.nivel2}"] = r.nivel2 or r.nivel1
        nome[f"g:{h}"] = f"{h} {r.nome}"
    t = tab[tab.Cod_harmo.isin(caminho)].copy()
    t["cel"] = t.Ano + ":" + t.Codigo
    t["k"] = t.conceito.where(t.conceito != "", t.conceito_auto.where(t.conceito_auto != "", "?" + t.Cod_harmo))
    t["real"] = t.conceito != ""
    grupo_cel = t.groupby("cel").Cod_harmo.agg(lambda s: s.mode().iloc[0])
    t = t[t.k != "agregado"]

    # valor de cada conceito: valor da célula dividido pelo nº de linhas de cada conceito
    nlin = t.groupby("cel").size()
    t["v"] = [vcel.get(c, 0.0) / nlin[c] for c in t.cel]
    # nativo: grupo com o conceito em mais edições; desempate pelo valor somado e depois pelo nº de linhas
    ne = t.groupby(["k", "Cod_harmo"]).Ano.nunique()
    va = t.groupby(["k", "Cod_harmo"]).v.sum()
    ni = t.groupby(["k", "Cod_harmo"]).size()
    sc = pd.DataFrame({"ne": ne, "va": va, "ni": ni}).reset_index().sort_values(
        ["k", "ne", "va", "ni"], ascending=[True, False, False, False])
    nativo = dict(sc.drop_duplicates("k")[["k", "Cod_harmo"]].itertuples(index=False))

    cels = t.groupby("cel")
    acc = defaultdict(lambda: [0.0, 0.0, 0.0, 0, 0, 0, 0])  # v, vE, vM, n, nE, nM, nreal
    fora = defaultdict(lambda: [0.0, 0.0, 0, 0])  # parte do nó em células de outros: vF, vFa, nF, nFa
    detalhe = []
    for c, s in cels:
        h = grupo_cel[c]
        ano = c.split(":")[0]
        ks = list(dict.fromkeys(s.k))
        v = vcel.get(c, 0.0)
        nreal = int(s.real.sum())
        for L in range(3):
            n = caminho[h][L]
            N = {caminho[nativo[k]][L] for k in ks if nativo[k] in caminho}
            tipo = "limpa" if N == {n} else ("E" if n in N else "M")
            a = acc[(n, ano)]
            a[0] += v
            a[3] += len(s)
            a[6] += nreal
            if tipo == "E":
                a[1] += v
                a[4] += len(s)
            elif tipo == "M":
                a[2] += v
                a[5] += len(s)
            if tipo != "limpa":
                for k, sk in s.groupby("k"):
                    if nativo[k] not in caminho:
                        continue
                    m = caminho[nativo[k]][L]
                    if m == n:
                        continue
                    f = fora[(m, ano)]
                    j = 0 if tipo == "E" else 1
                    f[j] += sk.v.sum()
                    f[2 + j] += len(sk)
            if L == 2 and tipo != "limpa":
                outros = sorted({nativo[k] for k in ks} - {h})
                detalhe.append({"cel": c, "grupo": h, "tipo": tipo, "valor": v, "outros": ";".join(outros),
                                "conceitos": ";".join(ks), "itens": " / ".join(dict.fromkeys(s.Descri_Item))[:160]})
    rows = []
    nos = sorted({x for p in caminho.values() for x in p})
    for n in nos:
        for ano in ANOS:
            v, vE, vM, k, kE, kM, kr = acc.get((n, ano), [0.0, 0.0, 0.0, 0, 0, 0, 0])
            E = 100 * vE / v if v > 0 else (100 * kE / k if k else 0.0)
            M = 100 * vM / v if v > 0 else (100 * kM / k if k else 0.0)
            vF, vFa, kF, kFa = fora.get((n, ano), [0.0, 0.0, 0, 0])
            # nó sem valor próprio (rendas, ativo/passivo, sem valor no recorte): F por itens, não por valor
            F = 100 * vF / (v + vF) if v > 0 else (100 * kF / (k + kF) if k + kF else 0.0)
            Fa = 100 * vFa / (v + vFa) if v > 0 else (100 * kFa / (k + kFa) if k + kFa else 0.0)
            rows.append({"no": n, "nivel": n.split(":")[0], "nome": nome.get(n, n), "ano": ano,
                         "valor": round(v, 4), "E": round(E, 2), "F": round(F, 2), "M": round(M, 2),
                         "F_aloc": round(Fa, 2),
                         "E_itens": round(100 * kE / k, 2) if k else 0.0,
                         "M_itens": round(100 * kM / k, 2) if k else 0.0,
                         "rotulado": round(100 * kr / k, 1) if k else 0.0,
                         "sem_valor": int(k > 0 and v == 0), "cor": cor_de(max(E, F), k + kF > 0)})
    return pd.DataFrame(rows), pd.DataFrame(detalhe), t, nativo, caminho


def componentes(est: dict, t: pd.DataFrame, nativo: dict, caminho: dict) -> pd.DataFrame:
    reg = est["regras"]
    exc_cel, exc_item = parse_excecoes(list(reg[(reg.tipo == "excecao_r1") & (reg.status == "ativa")].celulas))
    uf = UniaoBusca()
    for c, s in t.groupby("cel"):
        ks = [k for k in dict.fromkeys(s.k) if (c, k) not in exc_item]
        for k in s.k:
            uf.raiz(k)
        if c in exc_cel:
            continue
        for k in ks[1:]:
            uf.une(ks[0], k)
    comp = {k: uf.raiz(k) for k in nativo}
    fam = defaultdict(set)
    for k, r in comp.items():
        fam[r].add(caminho[nativo[k]][0][3:] if nativo[k] in caminho else "?")
    ordem = {r: f"K{i + 1:04d}" for i, r in enumerate(sorted(set(comp.values()), key=lambda r: -sum(
        1 for x in comp.values() if x == r)))}
    return pd.DataFrame([{"conceito": k, "grupo_nativo": nativo[k], "componente": ordem[comp[k]],
                          "familias_do_componente": " | ".join(sorted(fam[comp[k]]))} for k in sorted(comp)])


def resumo(cores: pd.DataFrame, det: pd.DataFrame, fams: list[str]) -> str:
    out = ["# Cores por nó × edição (ADR 0017)", "",
           f"Cortes: azul E < {CORTES[0]}%, amarelo até {CORTES[1]}%, vermelho acima. "
           "Valor: despesa monetária, regiões metropolitanas. `rot` = % das linhas do nó com conceito rotulado.", ""]
    for nivel in NIVEIS:
        c = cores[(cores.nivel == nivel)]
        if fams:
            c = c[c.no.map(lambda n: familia_de(n.split(":", 1)[1]) in fams if nivel != "g" else True)]
        out += [f"## Nível {nivel}", "", "| nó | " + " | ".join(ANOS) + " | rot |", "|---|" + "---|" * 7]
        for n, s in c.groupby("no", sort=False):
            s = s.set_index("ano")
            if fams and nivel == "g" and not any(s.nome.iloc[0].startswith(f) for f in fams):
                continue
            cel = [f"{'—' if s.at[a, 'cor'] == 'cinza' else s.at[a, 'cor'][:2]} {s.at[a, 'E']:.0f}/{s.at[a, 'F']:.0f}/{s.at[a, 'M'] + s.at[a, 'F_aloc']:.0f}"
                   for a in ANOS]
            out.append(f"| {s.nome.iloc[0][:45]} | " + " | ".join(cel) + f" | {s.rotulado.max():.0f} |")
        out.append("")
    out += ["Célula: cor (az, am, ve, — cinza) E/F/(M+F_aloc) em %.", "", "## Células mistas ou mal alocadas (nível grupo)", ""]
    if len(det):
        d = det.copy()
        if fams:
            d = d[d.grupo.str[:2].isin(fams) | d.outros.str.contains("|".join(f"(?:^|;){f}" for f in fams))]
        for x in d.sort_values(["tipo", "valor"], ascending=[True, False]).head(150).itertuples():
            out.append(f"- **{x.tipo}** {x.cel} [{x.grupo}] outros={x.outros} val={x.valor:.3f} · {x.conceitos} · {x.itens}")
    return "\n".join(out) + "\n"


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--valores", default="data/valores")
    p.add_argument("--familias", default="", help="restringe o resumo (ex. 37,38)")
    a = p.parse_args()
    est = carrega_estado()
    tab = aplica(est, carrega_dicionario())
    vcel = valor_celulas(raiz_repo() / a.valores)
    cores, det, t, nativo, caminho = calcula(est, tab, vcel)
    comp = componentes(est, t, nativo, caminho)
    grava_csv(cores, dir_estado() / "cores.csv")
    grava_csv(comp, dir_estado() / "componentes.csv")
    grava_csv(det, dir_conceitos() / "_celulas.csv")
    fams = [f.strip().zfill(2) for f in a.familias.split(",") if f.strip()]
    grava_texto(resumo(cores, det, fams), dir_conceitos() / "_cores.md")
    g = cores[cores.nivel == "g"]
    print(f"OK {g.no.nunique()} grupos · cores (grupo×ano com item): "
          f"{dict(Counter(g.cor[g.cor != 'cinza']))} → estado/cores.csv, estado/componentes.csv, conceitos/_cores.md")


if __name__ == "__main__":
    main()
