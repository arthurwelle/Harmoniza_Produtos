"""Gera propostas.json da onda recreacao-assistir-praticar a partir de out/celulas.csv.

Uso: python propostas.py CELULAS_CSV ONDA_DIR
"""
import json
import sys
from pathlib import Path

import pandas as pd

c = pd.read_csv(sys.argv[1], dtype=str)
od = Path(sys.argv[2])
onda = od.name
N1, N2 = "38. Recreacao_e_cultura", "Recreacao_e_cultura"

# conflito com decisão aplicada pelo Form: 1987:3218 (exposição, quadro 32 de diversões) estava em 38006
extra_A = ["1987:3218"]

def cels(k):
    x = sorted(c.loc[c.classe == k, "cel"])
    return x + (extra_A if k == "A" else [])

FORM = ["form#6a6e9056", "form#521b5353", "form#33386f9b", "form#f8873c92", "form#736c3106",
        "form#e471463c", "form#39f0976a", "form#1c960954", "form#f372bbaa", "form#52bf39b5",
        "form#ef9cc429", "form#18ad37f9", "form#bceaa7ad", "form#08522172"]

EVID = ("Classificação por regras de texto sobre Descri_Item (script da onda, ordem de precedência D > A > C > B > D); "
        "célula indivisível vai pela classe da maioria dos itens. Quadros: 1987 q32/q33, 1995 q28/q33, 2002 q28/q33, "
        "2008 q28/q33, 2017 q28/q43/q49, 2024 q407/q424/q429. Critério decidido pelo dono na conversa de 2026-12-30: "
        "assistir (A) × praticar (B), com mídia e jogos (C) à parte.")

P = []
P.append({
    "id": "p01", "tipo": "CRIAR", "titulo": "Espetáculos e passeios (assistir)",
    "movimentos": [{"celulas": cels("A"), "para": "NOVO:espetaculos"}],
    "novos_grupos": {"espetaculos": {"nome": "Espetáculos, eventos e passeios", "nivel1": N1, "nivel2": N2,
                                     "codigo_sugerido": "38008"}},
    "regra_nova": None, "revoga": [], "confianca": "ALTA", "regras_ref": ["R1", "R3"],
    "evidencia": EVID + " Inclui ingresso de evento esportivo (futebol, vôlei, basquete, automobilismo, luta, "
             "atletismo, tênis), boate e danceteria, couvert artístico, parque, zoológico, ponto turístico. "
             "Até 2008 esses ingressos estavam em 38004; em 2017 e 2024 a maioria estava em 38005.",
    "motivo_ia": "Reúne o que o domicílio paga para assistir ou visitar, hoje espalhado entre 38004 e 38005 sem "
                 "critério estável entre edições (pendência 2026-11-21_arthurwelle#q3).",
    "conflito": {"decisao_anterior": "form#1c960954 (1987:3218 EXPOSIÇÃO (INGRESSO) → 38006)",
                 "nova_evidencia": "1987 q32 é o quadro de diversões e esportes, não de viagem; o item de viagem "
                                   "fica no q46.",
                 "solucao": "1987:3218 vai para o grupo de espetáculos."},
    "pendencias": ["2026-11-21_arthurwelle#q3"],
    "impacto": f"{len(cels('A'))} células; grupo novo com dado nas 6 edições.",
})
P.append({
    "id": "p02", "tipo": "CRIAR", "titulo": "Esporte e lazer ativo (praticar)",
    "movimentos": [{"celulas": cels("B"), "para": "NOVO:esporte"}],
    "novos_grupos": {"esporte": {"nome": "Esporte e lazer ativo", "nivel1": N1, "nivel2": N2,
                                 "codigo_sugerido": "38009"}},
    "regra_nova": None, "revoga": [], "confianca": "ALTA", "regras_ref": ["R1", "R3"],
    "evidencia": EVID + " Clube e associação recreativa, academia (existe só de 2002 em diante; antes está em cursos), "
             "aluguel de quadra, bicicleta e bote, ingresso para praticar (natação, boliche, kart, patinação, "
             "paintball, surfe), artigos esportivos, ginástica em casa, caça e pesca, camping e praia.",
    "motivo_ia": "Separa a prática do espetáculo. A academia de 2024 (quadro 429) pesa 39% de 38004+38005 e "
                 "explica o salto do grupo; a série de academia começa em 2002.",
    "conflito": None, "pendencias": [],
    "impacto": f"{len(cels('B'))} células; grupo novo com dado nas 6 edições.",
})
P.append({
    "id": "p03", "tipo": "CRIAR", "titulo": "Mídia, streaming e jogos eletrônicos",
    "movimentos": [{"celulas": cels("C"), "para": "NOVO:midia"}],
    "novos_grupos": {"midia": {"nome": "Mídia, streaming e jogos eletrônicos", "nivel1": N1, "nivel2": N2,
                               "codigo_sugerido": "38010"}},
    "regra_nova": None, "revoga": [], "confianca": "ALTA", "regras_ref": ["R1", "R3"],
    "evidencia": EVID + " Disco, fita, CD, DVD, blu-ray, aluguel de fita e videoclube, streaming, download, "
             "jogos eletrônicos, mídia virgem e armazenamento (pen drive, HD externo, nuvem).",
    "motivo_ia": "Série de conteúdo gravado, de fita cassete (1987) a streaming (2024). Em 2024 o streaming é 27% "
                 "de 38004+38005; misturado a outros itens a tendência some.",
    "conflito": None, "pendencias": [],
    "impacto": f"{len(cels('C'))} células; 1987 só com 2 células (disco e fita; aluguel de fita de vídeo).",
})
P.append({
    "id": "p04", "tipo": "MOVER", "titulo": "Recreação em viagem de 2024 para Gastos com viagens",
    "movimentos": [{"celulas": cels("V"), "para": "38006"}],
    "novos_grupos": {}, "regra_nova": None, "revoga": [], "confianca": "ALTA", "regras_ref": ["R2", "R6"],
    "evidencia": "2024 q421 é o quadro de despesas de viagem (alimentação, ônibus, ingressos). Nas outras edições "
                 "os ingressos de viagem estão em 38006 (2008: 18 itens, 2017: 17). Em 2024 o mesmo quadro tinha "
                 "SHOW (INGRESSO) em 38006 e CINEMA (INGRESSO) em 38005.",
    "motivo_ia": "Série prevalece; o quadro de viagem 2024 fica inteiro em 38006 (salvo os itens de 34001).",
    "conflito": None, "pendencias": [],
    "impacto": f"{len(cels('V'))} células de 38004/38005 para 38006, só 2024.",
})
P.append({
    "id": "p05", "tipo": "UNIR", "titulo": "Resto de Diversões e esportes vai para Outras recreações",
    "movimentos": [{"celulas": sorted(c.loc[(c.classe == "D") & (c.de == "38004"), "cel"]), "para": "38005"}],
    "extinguir": ["38004"],
    "renomear": {"38005": {"nome": "Outras recreações", "nivel1": N1, "nivel2": N2}},
    "novos_grupos": {}, "regra_nova": None, "revoga": [], "confianca": "MEDIA", "regras_ref": ["R1"],
    "evidencia": "Depois de p01–p04, 38004 só guarda itens sem classe de recreação definida: fotografia, carnaval, "
                 "fogos juninos, motel, agregados do quadro. 38005 fica como resto: fotografia, artesanato, "
                 "passatempos, óptica, artigos eróticos, armas fora de caça, papelaria e impressora.",
    "motivo_ia": "Sem 38004 não sobra grupo de nome enganoso. As pendências do Form sobre 38004/38005 ficam "
                 "superadas: a fronteira entre os dois grupos deixa de existir.",
    "conflito": None, "pendencias": FORM,
    "impacto": "38004 extinto (substituído por 38005); 38005 renomeado.",
})
P.append({
    "id": "p07", "tipo": "CRIAR", "titulo": "Academia em grupo próprio",
    "movimentos": [{"celulas": cels("G"), "para": "NOVO:academia"}],
    "novos_grupos": {"academia": {"nome": "Academia", "nivel1": N1, "nivel2": N2, "codigo_sugerido": "38011"}},
    "regra_nova": None, "revoga": [], "confianca": "ALTA", "regras_ref": ["R2", "R3"],
    "evidencia": "Academia tem código próprio de 2002 em diante: 2002 q28 e q49, 2008 q28 (30 dias), 2017 q49 "
                 "(educação, 12 meses), 2024 q29 (quadro próprio, 12 meses; inclui treino funcional). Registros: "
                 "170 (2002), 468 (2008), 3.996 (2017), 19.265 (2024). Em 1987 e 1995 não há item de academia; "
                 "a ginástica aparece só como curso (37003). Personal trainer fica em 39005, onde está em 2008, "
                 "2017 e 2024.",
    "motivo_ia": "A academia é 0,70 de 0,79 de Esporte e lazer ativo em 2024 e muda de quadro e de período de "
                 "referência duas vezes. Em grupo próprio a quebra de coleta fica num nó só e o resto da prática "
                 "esportiva fica comparável.",
    "conflito": None, "pendencias": [],
    "impacto": f"{len(cels('G'))} células; grupo sem dado em 1987 e 1995 (alerta A01 esperado).",
})
lixo = c[(c.classe == "D") & c.itens.str.contains(
    "MOTEL|HOTEL|PROSTITUTA|IMPRESSORA|TONNER|DISQUETE|PAPELARIA|PASTA |REVOLVER|PISTOLA|RIFLE|MAUSA|ARMA", regex=True)]
P.append({
    "id": "p06", "tipo": "REVISAR", "titulo": "Itens que não são recreação no resto de 38005",
    "movimentos": [], "celulas_analisadas": sorted(lixo.cel),
    "novos_grupos": {}, "regra_nova": None, "revoga": [], "confianca": "MEDIA", "regras_ref": ["R1"],
    "evidencia": "Motel, hotel e prostituta (serviços pessoais ou viagem); papelaria, cartucho e fita de impressora, "
                 "disquete (informática e papelaria); armas fora de caça.",
    "motivo_ia": "Ficam em Outras recreações nesta onda para não abrir outras famílias; corrigir numa onda própria.",
    "conflito": None, "pendencias": [],
    "impacto": f"{len(lixo)} células; nenhuma mudança agora.",
})
out = {"onda": onda, "autor_ia": "claude-opus-5-5",
       "resumo": "Troca 38004 Diversões e esportes / 38005 Outras recreações por quatro grupos: assistir, praticar, "
                 "mídia e jogos, outras. Leva a recreação do quadro de viagem 2024 para 38006.",
       "propostas": P}
(od / "propostas.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print({p["id"]: sum(len(m["celulas"]) for m in p["movimentos"]) for p in P})
