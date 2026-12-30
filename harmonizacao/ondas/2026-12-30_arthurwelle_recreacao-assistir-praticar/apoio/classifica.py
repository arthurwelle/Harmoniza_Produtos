"""Classifica as células de 38004/38005 em A assistir, B praticar, C mídia e jogos, D outras, G academia;
V viagem 2024.

Uso: python classifica.py WEB_DIR SAIDA_DIR
"""
import re
import sys
import unicodedata
from pathlib import Path

import pandas as pd

WEB = Path(sys.argv[1])
OUT = Path(sys.argv[2])
sys.path.insert(0, str(WEB / ".claude/skills/harmoniza-pof/scripts"))
from hp_cores import valor_celulas  # noqa: E402


def norm(t: str) -> str:
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().upper()
    return re.sub(r"\s+", " ", t).strip()


# Ordem importa: a primeira regra que casa decide.
REGRAS = [
    # --- D antes de tudo: itens que não são recreação ou que carregam palavra enganosa
    ("D", r"AGREGADO|^DESPESAS COM (DIVERSOES|INSTRUMENTOS|ARTIGOS)|^DESPESA COM"),
    # academia: grupo próprio (quebra de coleta em 2017 e 2024)
    ("G", r"ACADEMIA|TREINO FUNCIONAL"),
    ("D", r"MOTEL|HOTEL|PROSTITUTA|RETIRO|TITULO DE TURISMO"),
    ("D", r"IMPRESSORA|TONNER|TONER|DISQUETE|PAPELARIA|PASTA |FICHARIO"),
    ("D", r"FOTOGRAF|REVELACAO|FILME DE MAQUINA|FLASH|FOTOMETRO|CARTAO DE MEMORIA|ADAPTADOR DE CARTAO"),
    ("D", r"ALUGU?EL DE BRINQUEDO|EVA \(ESPUMA"),
    ("C", r"VIDEO ?CLUBE"),
    ("D", r"ESTUDIO PARA ENSAIO|GRAVACAO DE MUSICAS|GRAVACAO EM MIDIAS|COPIA DE FILME"),
    # armas que não são de caça
    ("D", r"NAO PARA CACA|EXCETO (DE )?CACA|^(PISTOLA|REVOLVER|RIFLE|MAUSA|ARMAS? DE FOGO)\b(?!.*CACA)"),
    # --- A assistir: espetáculo, evento, visita
    ("A", r"EVENTOS? DE JOGOS ELETRONICOS"),
    ("A", r"CINEMA|TEATRO|\bSHOW\b|CONCERTO|OPERA|\bBALE\b|DANCA CLASSICA|CIRCO|MUSEU|EXPOSICAO|"
          r"\bFEIRA\b|RODEIO|VAQUEJADA|\bRINHA\b|SERESTA|FORRO|BAILE|FESTA|DESFILE|ESCOLA DE SAMBA|"
          r"BOITE|BOATE|DANCETERIA|DISCOTECA|CASA NOTURNA|COUVERT|KARAOKE|VIDEOKE|"
          r"ZOOLOG|PARQUE DE DIVERS|PLANETARIO|PONTOS? TURISTICO|HIDRELETRICA|BALNEARIO|GRUTA|"
          r"BRINQUEDO \(INGRESSO\)|PESCARIA \(PARQUE|OUTRO EVENTO|OUTRA ATIVIDADE CULTURAL|"
          r"ATIVIDADES? CULTURA|SOCIO TORCEDOR|ALUGUEL DE CLUBE, TEATRO"),
    # eventos esportivos com ingresso: assistir (esporte de equipe, motor, luta, atletismo, tênis de quadra)
    ("A", r"^(FUTEBOL|VOLEI|BASQUE|HANDEBOL|AUTOMOBIL|MOTOCICL|CORRIDA AUTOMOB|LUTA\b|ATLETISMO|"
          r"TENIS \(INGRESSO|TENIS$)|EVENTOS? ESPORTIVOS? \(INGRESSO|CARNAVAL \(INGRESSO|INGRESSO.*CARNAVAL"),
    ("A", r"^SHOW$|PASSEIO \(INGRESSO\)"),
    # --- C mídia e jogos: conteúdo gravado, streaming, jogos eletrônicos, mídia virgem
    ("C", r"STREAMING|SOB[ -]DEMANDA|ON-LINE|ONLINE|NETFLIX|SPOTIFY|DEEZER|TIDAL|APPLE MUSIC|AMAZON|"
          r"GLOBO PLAY|LOOKE|STEAM|XBOX|PLAYSTATION|NINTENDO|GAMEFLY|LEAGUE PASS|TENNIS TV|"
          r"REDES SOCIAIS|NUVEM|DOWNLOAD|IN-GAME|ARQUIVOS DE MUSICA"),
    ("C", r"VIDEO ?GAME|JOGOS? ELETRONICO|FLIPERAMA|CARTUCHO DE JOGOS|CD DE JOGOS|DVD DE JOGOS|"
          r"\bGAMES?\b|CD ROO?M"),
    ("C", r"\bCD\b|DVD|BLU-RAY|VINIL|DISCO LASER|COMPACT DISC|FITA CASSETE|FITA DE VIDEO|"
          r"VIDEOCASSETE|FILMADORA|PEN[ -]DRIVE|HD EXTERNO|MUSICAS? OU FILMES|\bDISCO\b"),
    # --- B praticar: esporte, clube, academia, lazer ativo, caça, pesca, camping
    ("B", r"CLUBE|ASSOCIACAO RECREATIVA|ACADEMIA|GINASTICA|MUSCULA|PERSONAL|TREINO|"
          r"INSCRICAO PARA EVENTOS ESPORTIVOS|OUTRA ATIVIDADE ESPORTIVA|ESPORT"),
    ("B", r"NATACAO|BOCHA|BOLICHE|PATINA|KART|PAINTBALL|RAPEL|SURF|SKATE|PRAIA|TENIS|"
          r"PARA-?QUEDISMO|PARQUEDISMO|TAXA DE SALTO|SINUCA|TOTO|PEBOLIM|BILHAR|GOLFE|"
          r"PISCINA|QUADRA|CAMPO|BOLA|CHUTEIRA|REDE DE|RAQUETE|PRANCHA|PATINETE|HOVERBOARD|"
          r"BICICLETA|PEDALINHO|\bBOTE\b|BARCO|CAVALO|CHARRETE|BUGUE|PIC-?NIC|PIQUENIQUE|"
          r"ESTEIRA|ABDOMINAL|HALTER|PESO|CANELEIRA|TORNOZELEIRA|LUVA DE COURO|OCULOS DE NATACAO|"
          r"BOIA|PE-DE-PATO|SNORKEL|MASCARA DE MERGULHO|"
          r"PESCA|PESQUE|CACA|ISCA|ANZOL|CANICO|MOLINETE|CARRETILHA|LINHA DE PESCA|TARRAFA|ARRASTAO|"
          r"SAMBURA|PUCA|STRAP|ARPAO|CARABINA|ESPINGARDA|CHUMBINHO|MUNICAO|CARTUCHO PARA ESPINGARDA|"
          r"ACAMPAMENTO|CAMPING|BARRACA|LONA|SACO DE DORMIR|COLCHAO (DE AR|INFLAVEL)|CANTIL|LANTERNA|"
          r"FOGAO PARA ACAMPAMENTO|VOLEIBOL|FUTEBOL|BASQUETEBOL"),
]


def classe(desc: str) -> str:
    t = norm(desc)
    for k, p in REGRAS:
        if re.search(p, t):
            return k
    return "D"


def main() -> None:
    est = WEB / "harmonizacao/estado"
    d = pd.read_csv(est / "depara.csv", dtype=str)
    q = pd.read_csv(est / "quadros.csv", dtype=str)
    s = d[d.Cod_harmo.isin(["38004", "38005"])].copy()
    s["classe"] = s.Descri_Item.map(classe)
    # viagem 2024: quadro 421 é o quadro de viagens; o resto da série põe esses itens em 38006
    s.loc[(s.Ano == "2024") & (s.Quadro_H == "421"), "classe"] = "V"
    s["cel"] = s.Ano + ":" + s.Codigo
    vcel = valor_celulas(WEB / "data/valores")
    c = (s.groupby("cel")
         .agg(Ano=("Ano", "first"), Quadro_H=("Quadro_H", "first"), de=("Cod_harmo", "first"),
              classe=("classe", lambda x: x.mode().iloc[0]), nclasses=("classe", "nunique"),
              itens=("Descri_Item", lambda x: " | ".join(sorted(set(x)))))
         .reset_index())
    c["valor"] = c.cel.map(vcel).fillna(0.0)
    c = c.merge(q, on=["Ano", "Quadro_H"], how="left")
    OUT.mkdir(parents=True, exist_ok=True)
    c.sort_values(["classe", "Ano", "cel"]).to_csv(OUT / "celulas.csv", index=False)
    s[["Ano", "Quadro_H", "Codigo", "Descri_Item", "Cod_harmo", "classe"]].to_csv(OUT / "itens.csv", index=False)

    tot = c.groupby("Ano").valor.sum()
    print("células por classe × ano")
    print(pd.crosstab(c.classe, c.Ano).to_string())
    print("\nvalor (unidade de valores.csv, RM) por classe × ano")
    pv = c.pivot_table(index="classe", columns="Ano", values="valor", aggfunc="sum").fillna(0)
    print(pv.round(0).to_string())
    print("\nparte (%) por classe × ano")
    print((pv / tot * 100).round(1).to_string())
    print("\nde → classe (células)")
    print(pd.crosstab(c.de, c.classe).to_string())
    mx = c[c.nclasses > 1]
    print(f"\ncélulas com itens de classes diferentes: {len(mx)}")
    for r in mx.itertuples():
        sub = s[s.cel == r.cel]
        print(f"  {r.cel} → {r.classe}: " + "; ".join(f"{a} [{k}]" for a, k in zip(sub.Descri_Item, sub.classe)))


if __name__ == "__main__":
    main()
