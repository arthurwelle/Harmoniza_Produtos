"""Acrescenta ao de-para os códigos da renda não monetária (2002, 2008, 2017, 2024).

O IBGE calcula o rendimento não monetário da UC a partir da despesa: soma das aquisições não monetárias (forma de
aquisição 5-9 em 2002, 7-11 em 2008 e 2017, 7-12 em 2024), fora o aluguel estimado, mais o aluguel estimado líquido
(aluguel estimado menos gastos monetários com pequenos reparos, IPTU, taxas e seguros do imóvel, quando positivo).
Os scripts 3_POF_<ano>_DespesasRendas.Rmd passam a gravar essas linhas no arquivo de rendas, com código próprio e a
origem em Codigo_origem (código do produto; o do aluguel estimado na linha do aluguel líquido):
  59001 / 590001 (2024)  RENDIMENTO NAO MONETARIO: AQUISICOES
  59002 / 590002 (2024)  RENDIMENTO NAO MONETARIO: ALUGUEL ESTIMADO LIQUIDO
  59003 (só 2017)        RENDIMENTO NAO MONETARIO: SERVICOS (REGISTROS SERVICO_NAO_MONETARIO, FORA DO TOTAL DO IBGE)
  59004 (só 2008)        RETIRADA LIQUIDA DE APLICACOES (QUADRO 57 MENOS 56): em 2008 o IBGE a conta na renda monetária
Este script acrescenta as células que faltam, com Cod_harmo vazio; o grupo é dado pelas ondas renda-nao-monetaria
(59001-59003) e retirada-liquida-2008 (59004). Códigos já presentes são mantidos.
Rodar da raiz do repositório:  python harmonizacao/fonte/renda_nao_monetaria/entrada_renda_nao_monetaria.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / ".claude/skills/harmoniza-pof/scripts"))
from hp_comum import COLS_DEPARA, carrega_estado, dir_estado, grava_csv, ordena_depara  # noqa: E402

AQ, AL, SV = ("RENDIMENTO NAO MONETARIO: AQUISICOES", "RENDIMENTO NAO MONETARIO: ALUGUEL ESTIMADO LIQUIDO",
              "RENDIMENTO NAO MONETARIO: SERVICOS (REGISTROS SERVICO_NAO_MONETARIO, FORA DO TOTAL DO IBGE)")
NOVAS = [("2002", "59", "59001", AQ), ("2002", "59", "59002", AL),
         ("2008", "59", "59001", AQ), ("2008", "59", "59002", AL),
         ("2017", "59", "59001", AQ), ("2017", "59", "59002", AL), ("2017", "59", "59003", SV),
         ("2024", "590", "590001", AQ), ("2024", "590", "590002", AL),
         ("2008", "59", "59004", "RETIRADA LIQUIDA DE APLICACOES (QUADRO 57 MENOS 56)")]


def main() -> None:
    dep = carrega_estado()["depara"]
    falta = [x for x in NOVAS if not ((dep["Ano"] == x[0]) & (dep["Codigo"] == x[2])).any()]
    if not falta:
        sys.exit("nada a acrescentar")
    novas = pd.DataFrame([{"Ano": a, "Quadro_H": q, "Codigo": c, "Descri_Item": d, "Cod_harmo": ""}
                          for a, q, c, d in falta], columns=COLS_DEPARA)
    grava_csv(ordena_depara(pd.concat([dep, novas], ignore_index=True)), dir_estado() / "depara.csv", COLS_DEPARA)
    print(f"acrescentadas {len(novas)} linhas:", novas.groupby("Ano").size().to_dict())


if __name__ == "__main__":
    main()
