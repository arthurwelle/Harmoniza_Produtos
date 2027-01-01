"""Acrescenta ao de-para os códigos de dedução de 2002, 2017 e 2024 (ADR 0024).

Desde 1995 a dedução da renda (IR retido, contribuição para a previdência pública, outras deduções) é uma linha do
arquivo de despesas com Tipo Deducao_*. Até a ADR 0024 essa linha levava o código da renda descontada e caía num grupo
de renda. Agora ela recebe um código próprio, gerado pelos scripts 3_POF_<ano>_DespesasRendas.Rmd:

  1995 (códigos do cadastro do IBGE):   IR +300, previdência +400, outras +500   (5301 -> 5601, 5701, 5801)
  2008 (códigos do cadastro do IBGE):   previdência +500, IR +600, outras +700   (53001 -> 53501, 53601, 53701);
                                        deduções de outros rendimentos +500       (54001 -> 54501, 55001 -> 55501)
  2002, 2017, 2024 (sem códigos de dedução no cadastro): a mesma regra de 2008.

Os códigos de 1995 e 2008 já estão no de-para. Este script acrescenta os de 2002, 2017 e 2024, um por combinação
(renda descontada x tipo de dedução) observada nos microdados, com Cod_harmo vazio: o grupo é atribuído pela onda
(tipo ATRIBUIR). Descri_Item = descrição da renda descontada + o tipo de dedução, no padrão do cadastro de 2008.

Entrada: combinacoes_<ano>.csv (Codigo = renda descontada, Tipo, n linhas, v valor mensal sem peso, novo = código
da dedução), extraídas de POF<ano>/GZ/Despesas_POF_<ano>.parquet antes da recodificação. O script confere que nenhum código
novo existe no de-para. Recusa rodar se algum já existir.

Rodar da raiz do repositório:  python harmonizacao/fonte/deducoes/entrada_deducoes.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / ".claude/skills/harmoniza-pof/scripts"))
from hp_comum import COLS_DEPARA, carrega_estado, dir_estado, grava_csv, ordena_depara  # noqa: E402

FONTE = Path(__file__).resolve().parent
ANOS_NOVOS = ["2002", "2017", "2024"]


def rotulo(tipo: str) -> str:
    if "OutrosRendimentos" in tipo:
        return "(DEDUCAO)"
    if "Previdencia" in tipo:
        return "(PREVIDENCIA PUBLICA)"
    if tipo.endswith("_IR"):
        return "(IMPOSTO DE RENDA)"
    if tipo.endswith("_Outras"):
        return "(OUTRAS DEDUCOES)"
    raise ValueError(tipo)


def main() -> None:
    est = carrega_estado()
    dep = est["depara"]
    novas = []
    for ano in ANOS_NOVOS:
        c = pd.read_csv(FONTE / f"combinacoes_{ano}.csv", dtype={"Codigo": str, "novo": str})
        d = dep[dep["Ano"] == ano]
        existentes = set(d["Codigo"])
        ja = sorted(set(c["novo"]) & existentes)
        if ja:
            sys.exit(f"ERRO: {ano}: códigos de dedução já no de-para: {ja[:10]}")
        if c["novo"].duplicated().any():
            sys.exit(f"ERRO: {ano}: código de dedução repetido")
        desc = d.drop_duplicates("Codigo").set_index("Codigo")["Descri_Item"]
        faltam = sorted(set(c["Codigo"]) - set(desc.index))
        if faltam:
            sys.exit(f"ERRO: {ano}: renda descontada fora do de-para: {faltam}")
        nq = 3 if ano == "2024" else 2
        for r in c.itertuples():
            novas.append({"Ano": ano, "Quadro_H": r.novo[:nq], "Codigo": r.novo,
                          "Descri_Item": f"{desc[r.Codigo]} {rotulo(r.Tipo)}", "Cod_harmo": ""})
    novas = pd.DataFrame(novas, columns=COLS_DEPARA)
    grava_csv(ordena_depara(pd.concat([dep, novas], ignore_index=True)), dir_estado() / "depara.csv", COLS_DEPARA)
    print(f"acrescentadas {len(novas)} linhas:", novas.groupby("Ano").size().to_dict())


if __name__ == "__main__":
    main()
