# Plano — 2026-12-29_arthurwelle_cursos-e-esporte

Tipo: `pendencia` · grupos: 37003, 37006 · células extras: — · pendências: 2026-12-28_arthurwelle_incorpora-pr2-pr3#q2 · total de células no escopo: 355

## Por que esta onda agora (IA)

A pendência q2 (vinda do PR #2) aponta cursos livres espalhados entre 37003 Outros cursos e 37006 Outras educação.
O levantamento das mudanças de coleta e de quadro entre edições (relatório, seção 6.7) mostrou ainda que, em 2024,
35% do valor de 37003 foi coletado no quadro 29 (academia e atividades físicas), junto com a academia (38004), e que
as aulas de esporte passaram de R$ 3,27 para R$ 7,07 por UC entre 2017 e 2024. Dentro de 37003 essa quebra se
mistura à série de cursos.

Alternativas consideradas: (a) só mover as células de curso que estão em 37006; (b) também separar as aulas de
esporte em grupo próprio; (c) dividir 37003 em idiomas, técnicos, auto-escola e artes. A IA recomendou (a) e deixar
(b) para quando a série de atividade física fosse usada; (c) foi descartada por amostra pequena.

## Por que esta onda agora (humano)

Arthur (conversa de 2026-12-29) escolheu (a) e (b) agora, sem (c). Depois de ver que a R1 junta esporte e curso em
1987:4302 e 2002:49040, escolheu a exceção R1 nas duas células, a fronteira de esporte do quadro 29 de 2024 (inclui
dança, balé, ioga, pilates e xadrez) e o grupo novo dentro de Educação (37).

## Hipóteses iniciais

- As células de curso em 37006 são herança da base, sem motivo registrado; nos outros anos o mesmo curso está em 37003.
- As aulas de esporte têm código próprio de 1995 em diante, exceto em 2002, onde as escolinhas estão na célula
  genérica 49040.
- Em 1987 não há código próprio: ginástica, balé e ioga estão em 4302 com supletivo, datilografia e auto-escola.

## Diagnóstico (após `hp_particao.py`, ver `particao_r1.md`)

Sem exceção, esporte e curso formam um único componente (ligações por 1987:4302 e 2002:49040). Com as duas exceções,
o esporte vira componente próprio de 72 células (1987 0, 1995 4, 2002 5, 2008 13, 2017 21, 2024 29). Parcela de 37003
(valor monetário, RM) que sai para o grupo novo: 1995 10,6%; 2002 16,7%; 2008 20,0%; 2017 19,6%; 2024 35,0%.
As células mistas somam 89% de 37003 em 1987 e 20% em 2002.
