# 0016 — Aulas de esporte e atividade física em grupo próprio, com exceção R1 em 1987 e 2002

Onda: 2026-12-29_arthurwelle_cursos-e-esporte · Decisões: #p02, #p03, #p04 (e #p01, não estrutural) · Status: aceita

## Contexto

O grupo 37003 Outros cursos reunia cursos livres (idiomas, informática, auto-escola, técnicos, artes) e aulas de esporte (natação, ginástica, futebol, lutas, ioga, pilates, dança, balé). As aulas de esporte pesam 11% do valor de 37003 em 1995, 17% em 2002, 20% em 2008 e 2017 e 35% em 2024 (despesa monetária, regiões metropolitanas).

Em 2024 a POF passou a perguntar as aulas de esporte no quadro 29, junto com academia e personal trainer. Os cursos ficaram no quadro 30. As aulas de esporte passaram de R$ 3,27 para R$ 7,07 por mês por unidade de consumo entre 2017 e 2024 (R$ de janeiro de 2018). Parte do salto pode vir da nova forma de perguntar. Dentro de 37003, essa quebra se misturava à série de cursos.

O IBGE juntou curso e esporte num mesmo código em duas edições:

- 1987:4302 "Outros cursos (supletivo, ginástica, datilografia etc.)". Ginástica, balé e ioga aparecem ao lado de auto-escola, música, datilografia e supletivo. A célula é 89% de 37003 em 1987. Não há outro código de aula de esporte em 1987.
- 2002:49040 junta cursos livres, técnicos e profissionalizantes com escolinhas de futebol, vôlei, basquete, handebol, tênis e lutas, e com curso de dança. A célula é 20% de 37003 em 2002. Em 2008 o IBGE separou as escolinhas em códigos próprios.

Pela R1 estrita, essas duas células impedem separar esporte de curso em qualquer edição.

## Opções consideradas

1. Manter tudo em 37003 e só documentar a quebra de 2024.
2. Grupo próprio para as aulas de esporte, com exceção R1 nas duas células genéricas.
3. Dividir também 37003 em idiomas, técnicos, auto-escola e artes. Descartada: amostra pequena por subgrupo.

## Decisão

Opção 2.

- Grupo 37007 Aulas de esporte e atividade física, no nível 37. Educação, com 72 células: 1995 4, 2002 5, 2008 13, 2017 21, 2024 29.
- A fronteira é a do quadro 29 de 2024, aplicada às edições anteriores pelas descrições: natação, hidroginástica, ginástica, pilates, ioga, dança, balé, esportes com bola, lutas, capoeira, canoagem, xadrez e outras atividades esportivas. Pela R1, a dança leva junto o balé (2008:49036) e o curso de dança (2017:49017).
- Regras `excecao_r1` para 1987:4302 e 2002:49040. As duas ficam em 37003 pelo conceito dominante (curso) e não propagam a R1 entre curso e esporte.
- Academia (38004) e personal trainer (39005) ficam onde estão. Curso técnico em teoria esportiva (2024:430052) é curso e fica em 37003.

## Motivos (IA)

- A distinção entre aula de esporte e curso é observável com código próprio de 1995 a 2024 (R2).
- O grupo próprio isola a mudança de quadro de 2024 num grupo identificável. Sem ele, a série de cursos fica contaminada.
- Com o grupo, as aulas podem ser somadas à academia e ao personal trainer numa leitura de atividade física.
- As exceções não são junções absurdas no sentido da ADR 0003. São códigos-resto que juntam conceitos vizinhos. O caso segue o padrão da ADR 0012: conceito dominante claro, e uma única célula por edição que impediria o desdobramento em todas as outras.
- `hp_particao.py` com as duas exceções separa o esporte num componente próprio (`ondas/2026-12-29_arthurwelle_cursos-e-esporte/particao_r1.md`).

## Motivos (humanos)

Arthur, dono do projeto, pediu a separação na conversa de 2026-12-29. Escolheu as exceções R1, a fronteira do quadro 29 e o nível Educação depois de ver o custo para 1987 e 2002.

## Consequências

- 37007 não tem dado em 1987: as aulas estão dentro de 1987:4302. O alerta A01 desse vazio fica aberto de propósito. Não é ausência estrutural.
- Em 2002, 37007 fica subestimado e 37003 continua com as escolinhas e a dança de 2002:49040. A série de 37007 é comparável de 1995 em diante, exceto 2002.
- 37003 de 1987 e 2002 ainda contém aulas de esporte. Comparações de 37003 com essas edições devem somar 37003 e 37007.
- Na mesma onda (#p01, não estrutural), dez células de curso livre que estavam em 37006 voltaram para 37003.
- Decisão estrutural: entra na main com a aprovação de outro membro ou com a dispensa expressa do dono do projeto.
