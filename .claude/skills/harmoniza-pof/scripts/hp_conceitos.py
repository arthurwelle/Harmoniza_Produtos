"""Aplica o dicionário global de conceitos (ADR 0017) ao de-para.

Uso:
  python hp_conceitos.py aplicar            # grava estado/conceitos.csv e conceitos/_relatorio.md
  python hp_conceitos.py linhas --familia 37 [--sem-conceito]   # lista descrições para escrever regras

Dicionário: `harmonizacao/conceitos/<NN>_<slug>.csv`, colunas `padrao,conceito,escopo,classe,nota`.
- `padrao`: regex sobre o texto normalizado (minúsculo, sem acento, pontuação vira espaço).
- `escopo`: opcional, `ANO:QUADRO;...` sobre Quadro_H; `*:QUADRO` vale em todas as edições.
- Toda regra vale para toda linha do de-para, qualquer que seja o grupo atual.
- `classe`: vazio (regra normal) ou `resto` (regra residual, para o que sobrou num quadro; aplicada por último).
- Precedência: vence a primeira regra normal que casa (e cujo escopo, se houver, inclui a linha), na ordem dos
  arquivos (nome) e das linhas; se nenhuma casa, a primeira regra `resto`. O escopo só restringe onde a regra vale.
- Conflito: linha decidida por uma regra normal e casada também por regra normal de outro arquivo com outro
  conceito. Listado no relatório, não resolvido: o autor decide a ordem ou estreita o padrão.
- Conceito `-`: a regra decide a linha mas não a rotula (termo genérico entre famílias, como conserto); a linha
  fica como sem conceito.
- Linha sem regra fica com conceito vazio e recebe `conceito_auto`: `~chave`, onde a chave é a descrição
  normalizada, sem palavras vazias, no singular aproximado e com as palavras em ordem alfabética. Descrição genérica
  (outros, diversos, não especificado, código truncado) fica sem chave. A chave não leva a família do quadro: essa
  família sai da classificação atual e, quando o quadro muda de família entre edições, partiria o conceito e
  esconderia o erro de alocação. Leva só a classe do quadro, quando o quadro é de alimentação fora do domicílio
  (`~fora:`) ou de inventário de bens (`~inv:`): ali o mesmo texto é outra despesa, não outro grupo. Se a chave
  aparece na mesma edição em quadros diferentes e em grupos diferentes, o quadro dá o sentido e o conceito passa a
  levar o grupo dominante do quadro (`~GGGGG:chave`). `hp_cores.py` usa o
  conceito do dicionário, senão o automático, senão trata a linha como conceito próprio do seu grupo atual.
"""
from __future__ import annotations

import argparse
import re
from collections import Counter, defaultdict
from pathlib import Path

import pandas as pd

from hp_comum import carrega_estado, dir_estado, dir_h, grava_csv, grava_texto, le_csv, norm_texto

COLS_DIC = ["padrao", "conceito", "escopo", "classe", "nota"]
COLS_SAIDA = ["Ano", "Quadro_H", "Codigo", "Descri_Item", "Cod_harmo", "familia_grupo", "conceito",
              "arquivo_regra", "conflito", "conceito_auto"]

VAZIAS = set("de da do das dos para com e em a o as os ou por tipo etc no na nos nas ao sem "
             "domicilio principal kg litro kwh".split())
GENERICAS = set("outro outra diverso diversa especificado especificada nao codigo truncado item produto "
                "indeterminado indeterminada geral qualquer artigo servico demais".split())


def singular(w: str) -> str:
    if len(w) <= 3:
        return w
    for a, b in (("oes", "ao"), ("aes", "ao"), ("ais", "al"), ("eis", "el"), ("ns", "m"), ("res", "r"),
                 ("zes", "z")):
        if w.endswith(a):
            return w[: -len(a)] + b
    return w[:-1] if w.endswith("s") else w


def chave(t: str) -> str:
    """Chave automática de uma descrição já normalizada; vazia se a descrição for genérica."""
    ws = sorted({singular(w) for w in t.split() if w not in VAZIAS and not w.isdigit()})
    return "" if not ws or set(ws) <= GENERICAS else " ".join(ws)


def dir_conceitos() -> Path:
    return dir_h() / "conceitos"


def familia_de(nivel1: str) -> str:
    m = re.match(r"\s*(\d+)", str(nivel1))
    return m.group(1).zfill(2) if m else "00"


def parse_escopo(s: str) -> set[tuple[str, str]]:
    out = set()
    for e in re.split(r"[;,\s]+", s or ""):
        if ":" in e:
            a, q = e.split(":", 1)
            out.add((a.strip(), q.strip().lstrip("0")))
    return out


def carrega_dicionario() -> list[dict]:
    regras = []
    for f in sorted(dir_conceitos().glob("[0-9]*.csv")):
        df = le_csv(f, COLS_DIC)
        for i, r in enumerate(df.itertuples(), start=2):
            if not r.padrao.strip():
                continue
            try:
                rx = re.compile(r.padrao)
            except re.error as e:
                raise SystemExit(f"ERRO regex {f.name}:{i}: {e}")
            regras.append({"rx": rx, "conceito": r.conceito.strip(), "escopo": parse_escopo(r.escopo),
                           "arquivo": f.stem, "linha": i, "familia": f.stem[:2],
                           "resto": r.classe.strip() == "resto"})
    return regras


def casa_escopo(esc: set, ano: str, quadro: str) -> bool:
    return (ano, quadro) in esc or ("*", quadro) in esc


def aplica(est: dict, regras: list[dict]) -> pd.DataFrame:
    dep = est["depara"].copy()
    g = est["grupos"].set_index("Cod_harmo")
    dep["familia_grupo"] = dep["Cod_harmo"].map(lambda c: familia_de(g["nivel1"].get(c, "")))
    normais = [r for r in regras if not r["resto"]]
    resto = [r for r in regras if r["resto"]]
    cache: dict[tuple, tuple] = {}
    conc, arq, conf = [], [], []
    for ano, q, desc in zip(dep["Ano"], dep["Quadro_H"].str.lstrip("0"), dep["Descri_Item"]):
        t = norm_texto(desc)
        k = (ano, q, t)
        if k not in cache:
            ok = [r for r in normais if (not r["escopo"] or casa_escopo(r["escopo"], ano, q)) and r["rx"].search(t)]
            dec = ok[0] if ok else next((r for r in resto if (not r["escopo"] or casa_escopo(r["escopo"], ano, q))
                                         and r["rx"].search(t)), None)
            outros = sorted({f"{r['arquivo']}:{r['linha']}={r['conceito']}" for r in ok[1:]
                             if r["arquivo"] != dec["arquivo"] and r["conceito"] != dec["conceito"]}) \
                if ok and dec["conceito"] not in ("agregado", "-") else []
            cache[k] = (dec["conceito"] if dec else "", f"{dec['arquivo']}:{dec['linha']}" if dec else "",
                        ";".join(outros))
        c, a, o = cache[k]
        conc.append(c)
        arq.append(a)
        conf.append(o)
    dep["conceito"], dep["arquivo_regra"], dep["conflito"] = conc, arq, conf
    decidida_traco = dep["conceito"] == "-"
    dep.loc[decidida_traco, "conceito"] = ""
    # conceito automático: chave da descrição, sem contexto de família (ver docstring)
    q = dep["Ano"] + ":" + dep["Quadro_H"].str.lstrip("0")
    ch = dep["Descri_Item"].map(lambda d: chave(norm_texto(d)))
    sem = (dep["conceito"] == "") & ~decidida_traco & (ch != "")
    # chave que aparece na mesma edição em quadros diferentes e em grupos diferentes: o quadro dá o sentido
    # (conserto de, transporte por, fora do domicílio); o conceito passa a levar o grupo dominante do quadro
    grp_q = dep.groupby(q)["Cod_harmo"].agg(lambda x: x.mode().iloc[0])
    # classe do quadro: alimentação fora do domicílio ou inventário de bens (o texto muda de sentido)
    n2 = g["nivel2"].astype(str)
    cls_g = {c: ("fora:" if n2.get(c, "").startswith("16.2") else "inv:" if c == "88888" else "") for c in grp_q.unique()}
    cls = q.map(grp_q).map(cls_g).fillna("")
    ch = cls.where(ch == "", cls + ch)
    b = pd.DataFrame({"k": ch, "ano": dep["Ano"], "q": q, "g": dep["Cod_harmo"]})[sem]
    por_ano = b.groupby(["k", "ano"]).agg(nq=("q", "nunique"), ng=("g", "nunique"))
    dup = set(por_ano[(por_ano.nq > 1) & (por_ano.ng > 1)].index.get_level_values(0))
    ch = ch.where(~ch.isin(dup), q.map(grp_q) + ":" + ch.str.replace(r"^(fora|inv):", "", regex=True))
    dep["conceito_auto"] = ""
    dep.loc[sem, "conceito_auto"] = "~" + ch[sem]
    return dep[COLS_SAIDA]


def relatorio(tab: pd.DataFrame, regras: list[dict]) -> str:
    out = ["# Conceitos — aplicação do dicionário (ADR 0017)", ""]
    arqs = sorted({r["arquivo"] for r in regras})
    out.append(f"{len(regras)} regras em {len(arqs)} arquivos · {len(tab)} linhas · "
               f"{(tab.conceito != '').sum()} com conceito · {tab.conceito[tab.conceito != ''].nunique()} conceitos")
    out += ["", "## Cobertura por família (grupo atual da linha)", "",
            "| família | linhas | com conceito | % | conflitos | arquivo |", "|---|---|---|---|---|---|"]
    for f, t in tab.groupby("familia_grupo"):
        n, c = len(t), (t.conceito != "").sum()
        tem = any(a.startswith(f) for a in arqs)
        if c or tem:
            out.append(f"| {f} | {n} | {c} | {100 * c / n:.1f} | {(t.conflito != '').sum()} | {'sim' if tem else '—'} |")
    fora = tab[(tab.conceito != "") & (tab.conceito != "agregado") & (tab.arquivo_regra.str[:2] != tab.familia_grupo)]
    out += ["", f"## Linhas rotuladas por regra de outra família ({len(fora)})",
            "Candidatas a erro de alocação, ou regra larga demais (usar escopo).", ""]
    for (a, f), t in fora.groupby([fora.arquivo_regra, fora.familia_grupo]):
        ex = "; ".join(f"{x.Ano}:{x.Codigo} {x.Descri_Item[:40]} [{x.Cod_harmo}]" for x in t.head(6).itertuples())
        out.append(f"- regra {a} → linhas da família {f}: {len(t)} · {ex}")
    cf = tab[tab.conflito != ""]
    out += ["", f"## Conflitos de precedência ({len(cf)})", ""]
    for x in cf.head(200).itertuples():
        out.append(f"- {x.Ano}:{x.Codigo} `{x.Descri_Item}` → {x.conceito} ({x.arquivo_regra}) × {x.conflito}")
    uso = Counter(tab.arquivo_regra[tab.arquivo_regra != ""])
    mortas = [f"{r['arquivo']}:{r['linha']} `{r['rx'].pattern[:60]}`" for r in regras
              if uso.get(f"{r['arquivo']}:{r['linha']}", 0) == 0]
    out += ["", f"## Regras que não decidem nenhuma linha ({len(mortas)})", ""] + [f"- {m}" for m in mortas]
    return "\n".join(out) + "\n"


def cmd_aplicar(_a) -> None:
    est = carrega_estado()
    regras = carrega_dicionario()
    tab = aplica(est, regras)
    grava_csv(tab, dir_estado() / "conceitos.csv", COLS_SAIDA)
    grava_texto(relatorio(tab, regras), dir_conceitos() / "_relatorio.md")
    print(f"OK {len(regras)} regras · {(tab.conceito != '').sum()}/{len(tab)} linhas com conceito · "
          f"{(tab.conflito != '').sum()} conflitos → estado/conceitos.csv, conceitos/_relatorio.md")


def cmd_linhas(a) -> None:
    est = carrega_estado()
    tab = aplica(est, carrega_dicionario())
    t = tab[tab.familia_grupo == a.familia.zfill(2)]
    if a.sem_conceito:
        t = t[t.conceito == ""]
    t = t.assign(k=t.Descri_Item.map(norm_texto))
    for (g, k), s in t.groupby(["Cod_harmo", "k"]):
        cels = " ".join(sorted(set(s.Ano + ":" + s.Codigo)))
        print(f"{g}\t{s.conceito.iloc[0] or '-'}\t{k}\t{cels}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    sp.add_parser("aplicar").set_defaults(f=cmd_aplicar)
    pl = sp.add_parser("linhas")
    pl.add_argument("--familia", required=True)
    pl.add_argument("--sem-conceito", action="store_true")
    pl.set_defaults(f=cmd_linhas)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
