# Cores por nó × edição (ADR 0017)

Cortes: azul E < 1.0%, amarelo até 5.0%, vermelho acima. Valor: despesa monetária, regiões metropolitanas. `rot` = % das linhas do nó com conceito rotulado.

## Nível n1

| nó | 1987 | 1995 | 2002 | 2008 | 2017 | 2024 | rot |
|---|---|---|---|---|---|---|---|
| 37. Educacao | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | 100 |
| 38. Recreacao_e_cultura | az 0/0/1 | az 0/0/0 | az 0/0/0 | az 0/1/0 | az 0/0/0 | az 0/0/0 | 100 |

## Nível n2

| nó | 1987 | 1995 | 2002 | 2008 | 2017 | 2024 | rot |
|---|---|---|---|---|---|---|---|
| Educacao | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | 100 |
| Recreacao_e_cultura | az 0/0/1 | az 0/0/0 | az 0/0/0 | az 0/1/0 | az 0/0/0 | az 0/0/0 | 100 |

## Nível g

| nó | 1987 | 1995 | 2002 | 2008 | 2017 | 2024 | rot |
|---|---|---|---|---|---|---|---|
| 37001 Cursos regulares | ve 96/3/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | 100 |
| 37002 Curso superior | ve 0/99/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | 100 |
| 37003 Outros cursos | ve 89/0/0 | az 0/0/0 | az 0/0/2 | az 0/0/0 | az 0/0/12 | az 0/0/4 | 100 |
| 37004 Livros e revistas tecnicas | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | 100 |
| 37005 Artigos escolares | az 0/0/2 | az 0/0/1 | az 0/0/1 | az 0/0/1 | az 0/0/0 | az 0/0/7 | 100 |
| 37006 Outras educacao | az 0/0/1 | az 0/0/1 | az 0/0/8 | az 0/0/1 | az 0/0/19 | az 0/0/13 | 100 |
| 38001 Brinquedos e jogos | am 5/0/2 | az 0/0/0 | ve 6/1/0 | az 0/0/0 | ve 11/0/10 | az 0/0/6 | 100 |
| 38002 Celular e acessorios | — 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | 100 |
| 38003 Periodicos livros e revistas | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/2 | az 0/0/0 | az 0/0/0 | 100 |
| 38004 Diversoes e esportes | am 0/1/23 | az 0/0/7 | ve 3/18/14 | az 0/0/17 | ve 0/6/56 | az 0/0/24 | 100 |
| 38005 Outras recreacao etc | az 0/0/66 | az 0/0/88 | ve 69/0/33 | ve 0/10/63 | am 2/2/83 | az 0/0/79 | 100 |
| 38006 Gastos com viagens | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | az 0/0/0 | 100 |
| 38007 Instrumentos musicais | az 0/0/43 | az 0/0/66 | az 0/0/22 | az 0/0/0 | az 0/0/0 | az 0/0/0 | 100 |

Célula: cor (az, am, ve, — cinza) E/F/(M+F_aloc) em %.

## Células mistas ou mal alocadas (nível grupo)

- **E** 1987:4301 [37001] outros=37002 val=1.491 · pre_escola;ensino_fundamental;ensino_medio;superior_graduacao · CURSO PRE-ESCOLAR / CURSO REGULAR DE 1º GRAU / CURSO REGULAR DE 2º GRAU / CURSO REGULAR DE 3º GRAU
- **E** 1987:4302 [37003] outros=37001 val=0.473 · autoescola;aula_esporte;curso_informatica;curso_artes;supletivo · AUTO-ESCOLA / CURSO DE BALE / CURSO DE DATILOGRAFIA / CURSO DE DIREÇÃO DE VEICULOS / CURSO DE GINASTICA / CURSO DE IOGA / CURSO DE MOTORISTA / CURSO DE MUSICA /
- **E** 2002:28020 [38005] outros=38004 val=0.325 · show_musica;danceteria;festa_baile · BAR (COUVERT ARTISTICO) / BOITE, DANCETERIA, DISCOTECA / BOITE,DANCETERIA E DISCOTECA / CLUBE (BAILE E FESTA) / DANCETERIA / DISCOTECA / FORRO (INGRESSO) / INGR
- **E** 2008:17024 [32003] outros=38005 val=0.106 · ?32003;camping_artigo · COLCHAO (QUARTO ADULTO) / COLCHAO DE ADULTO / COLCHAO INFLAVEL
- **E** 2002:33002 [38004] outros=38001 val=0.043 · brinquedo;equip_esportivo · BALDINHO DE PRAIA / BOIA DE BRACO / BOLA (EXCETO DE CRIANCA) / BOLA DE PINGUE-PONGUE / BOLA DE SINUCA / BOLA DE TENIS / CANELEIRA / CHUTEIRA / EQUIPAMENTOS DE E
- **E** 1987:3305 [38001] outros=38004 val=0.042 · equip_esportivo;patins_skate · BODY BOARDING (PRANCHA DE SURF) / MOREY BOGGIES (PRANCHA DE SURF) / PATINS, SKATES, VELOCIPEDES, ETC. / PRANCHA DE SURF / SKATE / VELOCIPEDE
- **E** 2017:17042 [32003] outros=38005 val=0.042 · ?32003;camping_artigo · COLCHAO / COLCHAO INFLAVEL / COLCHONETE
- **E** 2017:43006 [38001] outros=38004;38005 val=0.035 · patins_skate;equip_esportivo;equitacao;mesa_jogo · ACESSORIOS PARA SKATE / BOIA DE BRACO / BOLA DE BASQUETEBOL / BOLA DE FUTEBOL / BOLA DE PINGUE-PONGUE / BOLA DE SINUCA / BOLA DE TENIS / BOLA DE VOLEIBOL / CANE
- **E** 2002:33005 [38001] outros=38004 val=0.020 · patins_skate;equip_esportivo · ACESSORIOS PARA SKATE / BODY BOARDING (PRANCHA DE SURFE) / MOREY BOGGIES (PRANCHA DE SURFE) / PATINETE / PATINS, SKATES, VELOCIPEDES / PATINS,SKATES,VELOCIPEDES
- **E** 2017:28026 [38005] outros=38004 val=0.014 · midia_gravada;compra_digital · AQUISICAO DE BLU-RAY DE MUSICAS OU FILMES / AQUISICAO DE CD DE MUSICAS OU FILMES / AQUISICAO DE DVD DE MUSICAS OU FILMES / AQUISICAO DE MUSICAS OU FILMES (CD, D
- **E** 2008:38030 [33004] outros=38004 val=0.011 · ?33004;equip_esportivo · SAPATILHA / SAPATILHA DE BALE / SAPATILHA DE GINASTICA
- **E** 2002:38030 [33004] outros=38004 val=0.008 · ?33004;equip_esportivo · SAPATILHA / SAPATILHA DE BALE / SAPATILHA DE GINASTICA
- **E** 2008:49091 [37002] outros=37003 val=0.005 · extensao;curso_profissional · OUTROS CURSOS DE ATUALIZACAO, APERFEICOAMENTO OU EXTENSAO / OUTROS CURSOS DE CAPACITACAO PROFISSIONAL
- **E** 1987:4812 [43001] outros=37006 val=0.000 · financiamento_educacao;?43001 · CREDITO EDUCATIVO (PAGAMENTO) / EMPRESTIMO (PAGAMENTO) / PAGAMENTO DE CREDITO EDUCATIVO / PAGAMENTO DE EMPRESTIMO
- **E** 2002:48012 [43001] outros=37006 val=0.000 · financiamento_educacao;?43001 · CREDITO EDUCATIVO (PAGAMENTO) / EMPRESTIMO (PAGAMENTO) / PAGAMENTO DE CREDITO EDUCATIVO / PAGAMENTO DE EMPRESTIMO
- **E** 2002:48013 [37006] outros=40006 val=0.000 · mudanca;financiamento_educacao · MUDANCA / SEGURO-EDUCACAO
- **E** 2008:17012 [32003] outros=38003 val=0.000 · ?32003;leitura · PORTA-JORNAL / PORTA-JORNAL E REVISTA / PORTA-REVISTA
- **M** 1987:3208 [38004] outros=38005 val=0.282 · foto_servico · COPIA DE FILME / REVELAÇÃO E COPIA
- **M** 2017:28001 [38005] outros=38004 val=0.244 · cinema · CINEMA (INGRESSO)
- **M** 2017:28007 [38005] outros=38004 val=0.181 · show_musica · BAR (COUVERT ARTISTICO) / FORRO (INGRESSO) / SERESTA (INGRESSO) / SHOW (INGRESSO)
- **M** 2002:28008 [38004] outros=38005 val=0.172 · foto_servico · COPIA DE FILME / REVELACAO E COPIA
- **M** 2024:407014 [38005] outros=38004 val=0.170 · show_musica · SHOW (INGRESSO)
- **M** 2008:28026 [38005] outros=38004 val=0.107 · aluguel_midia · ALUGUEL DE DVD (DISCO)
- **M** 1995:2808 [38004] outros=38005 val=0.100 · foto_servico · REVELAÇÃO E CÓPIA
- **M** 2024:407008 [38005] outros=38004 val=0.078 · cinema · CINEMA (INGRESSO)
- **M** 1987:3224 [38004] outros=38005 val=0.071 · festa_baile · CLUBE (INGRESSO PARA BAILE, FESTA, ETC.)
- **M** 2017:28009 [38005] outros=38004 val=0.058 · danceteria · BOATE (INGRESSO) / CASA NOTURNA (INGRESSO) / DANCETERIA (INGRESSO) / DANCETERIA, BOATE OU CASA NOTURNA (INGRESSO) / DISCOTECA (INGRESSO)
- **M** 1987:1611 [32004] outros=38005 val=0.044 · foto_equip · MAQUINA FOTOGRAFICA
- **M** 1987:3302 [33004] outros=38004 val=0.039 · equip_esportivo · BOLA DE PING-PONG / BOLA DE SINUCA / BOLA DE TENIS / BOLA,RAQUETE E OUTROS EQUIPAMENTOS PARA ESPORTE / CANELEIRA (FUTEBOL) / CHUTEIRA / EQUIPAMENTO PARA ESPORTE
- **M** 2017:49013 [37006] outros=37003 val=0.038 · curso_preparatorio · CURSO PREPARATORIO PARA CONCURSO
- **M** 2017:28002 [38005] outros=38004 val=0.037 · teatro_danca · TEATRO (INGRESSO)
- **M** 2008:28057 [38005] outros=38004 val=0.037 · midia_gravada · DVD (DISCO)
- **M** 2017:28022 [38005] outros=38004 val=0.036 · midia_informatica · CARTUCHO OU FITA PARA IMPRESSORA / TONNER PARA IMPRESSORA
- **M** 2024:407009 [38005] outros=38004 val=0.034 · teatro_danca · TEATRO (INGRESSO)
- **M** 2017:28006 [38005] outros=38004 val=0.033 · parque_diversao · PARQUE DE DIVERSAO (INGRESSO) / PESCARIA (PARQUE DE DIVERSAO)
- **M** 2017:49014 [37006] outros=37003 val=0.031 · curso_informatica · CURSO DE INFORMATICA
- **M** 2017:28010 [38005] outros=38004 val=0.031 · evento_esportivo · FUTEBOL DE CAMPO (INGRESSO)
- **M** 1995:1643 [38005] outros=38007 val=0.030 · instrumento_musical · ORGÃO E TECLADO
- **M** 1995:2842 [38004] outros=38005 val=0.029 · aluguel_jogo · ALUGUEL DE FITA DE VIDEO GAME
- **M** 2024:407017 [38005] outros=38004 val=0.025 · evento_esportivo · FUTEBOL DE CAMPO (INGRESSO)
- **M** 1995:1611 [32004] outros=38005 val=0.024 · foto_equip · MÁQUINA FOTOGRAFICA
- **M** 2008:28056 [38004] outros=38005 val=0.024 · festa_baile · BAILE E FESTA EM CLUBE (INGRESSO)
- **M** 1987:1643 [38005] outros=38007 val=0.024 · instrumento_musical · ORGÃO
- **M** 2024:407013 [38005] outros=38004 val=0.023 · parque_diversao · PARQUE DE DIVERSAO (INGRESSO)
- **M** 2002:49003 [37006] outros=37003 val=0.021 · aula_particular · AULA PARTICULAR
- **M** 2017:49016 [37006] outros=37003 val=0.019 · curso_artes · AULA DE MUSICA / CURSO DE MUSICA
- **M** 2017:43012 [38001] outros=38004 val=0.017 · caca_pesca · ANZOL / ARMA DE FOGO DE CACA / CHUMBO DE PESCA / CORDA DE REDE DE PESCA / ESPINGARDA DE CACA / ISCA ARTIFICIAL DE PESCA / LINHA DE PESCA / MATERIAL DE CACA OU P
- **M** 2002:16043 [38005] outros=38007 val=0.017 · instrumento_musical · ORGAO E TECLADO / TECLADO
- **M** 2002:28012 [40003] outros=38004;38005 val=0.016 · festa_baile;parque_diversao · FESTA JUNINA (INGRESSO) / INGRESSO EM FESTA JUNINA / INGRESSO EM QUERMESSE / PARQUE DE DIVERSOES / PESCARIA (EM PARQUE DE DIVERSOES) / QUERMESSE (INGRESSO)
- **M** 2024:430015 [37006] outros=37003 val=0.016 · curso_preparatorio · CURSO PREPARATORIO PARA CONCURSO
- **M** 2017:28004 [38005] outros=38004 val=0.014 · museu_exposicao · FEIRA DE INFORMATICA (INGRESSO) / FEIRA OU EXPOSICAO (INGRESSO)
- **M** 2024:407016 [38005] outros=38004 val=0.014 · danceteria · DANCETERIA, BOATE OU CASA NOTURNA (INGRESSO)
- **M** 2017:28005 [38005] outros=38004 val=0.012 · circo · CIRCO (INGRESSO)
- **M** 2024:407011 [38005] outros=38004 val=0.011 · museu_exposicao · FEIRA OU EXPOSICAO (INGRESSO)
- **M** 2002:28042 [38004] outros=38005 val=0.011 · aluguel_jogo · ALUGUEL DE FITA DE VIDEOGAME / ALUGUEL FITA VIDEOGAME
- **M** 2024:424014 [38001] outros=38004 val=0.011 · caca_pesca · MATERIAL DE CACA OU PESCA (ESPINGARDA, ANZOL, ETC.)
- **M** 2017:43004 [38001] outros=38005 val=0.011 · foto_equip · CAMERA FOTOGRAFICA / EQUIPAMENTO FOTOGRAFICO / MAQUINA FOTOGRAFICA
- **M** 2024:430016 [37006] outros=37003 val=0.010 · curso_informatica · CURSO DE INFORMATICA
- **M** 1987:3221 [38001] outros=38004 val=0.010 · jogo_ficha · SINUCA, TOTO, ,BOLICHE (FICHAS)
- **M** 2024:430018 [37006] outros=37003 val=0.008 · curso_artes · AULA DE MUSICA
- **M** 2024:407012 [38005] outros=38004 val=0.008 · circo · CIRCO (INGRESSO)
- **M** 2024:407010 [38005] outros=38004 val=0.007 · museu_exposicao · MUSEU (INGRESSO)
- **M** 2017:28003 [38005] outros=38004 val=0.007 · museu_exposicao · MUSEU (INGRESSO)
- **M** 2008:28052 [38005] outros=38004 val=0.007 · midia_informatica · ACESSORIOS DE IMPRESSORA / CARTUCHO DE IMPRESSORA DE COMPUTADOR / RECARGA DE CARTUCHO PARA IMPRESSORA
- **M** 2024:407086 [38005] outros=38004 val=0.006 · pratica_esportiva_servico · INSCRICAO PARA EVENTOS ESPORTIVOS
- **M** 2024:421104 [38005] outros=38006 val=0.006 · viagem_lazer · PONTO TURISTICO (INGRESSO)
- **M** 2008:28041 [38005] outros=38004 val=0.006 · jogo_midia · FITA DE VIDEOGAME
- **M** 2024:412027 [39005] outros=37005 val=0.006 · digitacao_impressao · IMPRESSAO
- **M** 1987:3215 [38001] outros=38004 val=0.005 · jogo_ficha · FLIPERAMA (FICHAS) / JOGOS ELETRONICOS (FICHAS)
- **M** 2008:33004 [38005] outros=38004 val=0.005 · arma_fogo · ARMAS DE FOGO (EXCETO DE CACA) / CARABINA (EXCETO DE CACA) / ESPINGARDA (EXCETO DE CACA) / MAUSA (EXCETO DE CACA) / MUNICAO DE ARMA DE FOGO (EXCETO DE CACA) / P
- **M** 2024:407005 [38005] outros=38004 val=0.005 · aluguel_digital · ALUGUEL DE GAMES (SOB DEMANDA OU ON-LINE)
- **M** 2008:28018 [38005] outros=38004 val=0.004 · museu_exposicao · EXPOSICAO OU FEIRA (INGRESSO) / FEIRA DE INFORMATICA (INGRESSO)
- **M** 2002:28057 [38004] outros=38005 val=0.004 · festa_baile · FESTA COMUNITARIA
- **M** 2024:412022 [38005] outros=38004 val=0.004 · midia_informatica · CARTUCHO OU FITA PARA IMPRESSORA
- **M** 2008:28050 [38005] outros=38004 val=0.004 · hotel_local · HOTEL
- **M** 2017:43011 [38001] outros=38004 val=0.004 · arma_fogo · ARMAS DE FOGO (EXCETO DE CACA) / ESPINGARDA (EXCETO DE CACA) / MUNICAO DE ARMA DE FOGO (EXCETO DE CACA) / PISTOLA (EXCETO DE CACA) / REVOLVER (EXCETO DE CACA)
- **M** 2008:27019 [38003] outros=38005 val=0.004 · passatempo_revista · CRUZADINHA / PALAVRA CRUZADA
- **M** 2017:28025 [38005] outros=38004 val=0.003 · midia_informatica · BLU-RAY VIRGEM / CD VIRGEM / CD, DVD OU BLU-RAY VIRGEM / DVD VIRGEM
- **M** 1987:3218 [38006] outros=38004 val=0.003 · museu_exposicao · EXPOSIÇÃO (INGRESSO)
- **M** 2008:27016 [38003] outros=38005 val=0.003 · revista_tematica_38005 · REVISTA DE SAUDE
- **M** 2002:28059 [38004] outros=38005 val=0.003 · festa_baile · CARNAVAL (INGRESSO)
- **M** 2008:49085 [37006] outros=37005 val=0.003 · material_escolar · KIT ESCOLAR (AGREGADO) / MATERIAL ESCOLAR (AGREGADO)
- **M** 1987:2807 [38004] outros=37005 val=0.002 · album_foto · ALBUM DE FOTOGRAFIAS
- **M** 2024:424005 [38001] outros=38005 val=0.002 · foto_equip · MAQUINA FOTOGRAFICA
- **M** 1987:4320 [37006] outros=37005 val=0.002 · material_escolar · LANCHEIRA ESCOLAR / MERENDEIRA ESCOLAR
- **M** 2017:28068 [38005] outros=38004 val=0.002 · pratica_esportiva_servico · INSCRICAO PARA EVENTOS ESPORTIVOS
- **M** 2017:28069 [38005] outros=38004 val=0.002 · midia_informatica · HD EXTERNO
- **M** 2017:28074 [38005] outros=38004 val=0.002 · pratica_esportiva_servico · PASSEIO DE BUGUE (INGRESSO)
- **M** 2024:424013 [38001] outros=38004 val=0.002 · arma_fogo · ARMAS DE FOGO (EXCETO DE CACA)
- **M** 1995:4917 [37005] outros=37006 val=0.002 · congresso_seminario · TAXA DE CONGRESSO, SEMINARIO, ETC. (EDUCAÇÃO)
- **M** 2024:421023 [38005] outros=38006 val=0.002 · viagem_lazer · CINEMA (INGRESSO)
- **M** 2024:421027 [38005] outros=38006 val=0.002 · viagem_lazer · FUTEBOL DE CAMPO (INGRESSO)
- **M** 2024:421050 [38005] outros=38006 val=0.002 · viagem_lazer · MUSEU (INGRESSO)
- **M** 2024:421053 [38005] outros=38006 val=0.002 · viagem_lazer · BAILE OU FESTA (INGRESSO)
- **M** 2002:28058 [38004] outros=38005 val=0.001 · lazer_natureza · PASSEIO (INGRESSO)
- **M** 2002:33017 [38004] outros=37005 val=0.001 · carnaval_artigo · KIT CARNAVALESCO
- **M** 2002:33020 [38001] outros=38004 val=0.001 · jogo_midia · SOFT DE JOGO / SOFTWARE DE JOGO
- **M** 2024:407094 [38005] outros=38004 val=0.001 · streaming · ASSINATURA/DESPESAS ADICIONAIS COM REDES SOCIAIS OU CANAIS DE INTERNET.
- **M** 2024:421024 [38005] outros=38006 val=0.001 · viagem_lazer · TEATRO (INGRESSO)
- **M** 1987:4313 [37005] outros=37006 val=0.001 · taxa_escolar · CADERNETA ESCOLAR / CARTEIRA DE ESTUDANTE / CERTIFICADO DE CONCLUSÃO ESCOLAR / DECLARAÇÃO ESCOLAR / DIPLOMA / DOCUMENTAÇÃO ESCOLAR (EMOLUMENTO) / EMOLUMENTO (DE
- **M** 1995:4916 [37005] outros=37006 val=0.001 · atividade_escolar · EXCRUSÃO ESCOLAR
- **M** 2017:28048 [38005] outros=38004 val=0.001 · museu_exposicao · PONTO TURISTICO (INGRESSO)
- **M** 2017:28052 [38005] outros=38004 val=0.001 · jogo_ficha · BOLICHE (INGRESSO)
- **M** 2017:28065 [38005] outros=38004 val=0.001 · aluguel_lazer · ALUGUEL DE PRANCHAS DE STAND UP
- **M** 2017:28072 [38005] outros=38004 val=0.001 · evento_esportivo · LUTA (INGRESSO)
- **M** 2024:424008 [38001] outros=38004 val=0.001 · fogos · FOGOS DE ARTIFICIO
- **M** 2008:33016 [38001] outros=38004 val=0.001 · jogo_midia · SOFT DE JOGO / SOFTWARE DE JOGO
- **M** 2008:28029 [38005] outros=38004 val=0.001 · servico_sexual · PROSTITUTA
- **M** 2002:49058 [37006] outros=37003 val=0.001 · aula_esporte · CAPOEIRA
- **M** 2024:407067 [38005] outros=38004 val=0.001 · evento_esportivo · MOTOCICLISMO (INGRESSO)
- **M** 2024:407071 [38005] outros=38004 val=0.001 · rodeio · VAQUEJADA (INGRESSO)
- **M** 2024:407101 [38005] outros=38004 val=0.001 · evento_esportivo · OUTRA ATIVIDADE ESPORTIVA
- **M** 2024:421111 [38005] outros=38006 val=0.001 · viagem_lazer · OUTRA ATIVIDADE CULTURAL
- **M** 2024:421115 [38005] outros=38006 val=0.001 · viagem_lazer · OUTRA ATIVIDADE RECREATIVA
- **M** 2008:27014 [38003] outros=38005 val=0.001 · revista_tematica_38005 · REVISTA DE ANIMAIS
- **M** 2008:27020 [38003] outros=38005 val=0.001 · revista_tematica_38005 · REVISTA DE ARTESANATO
- **M** 2024:412051 [40006] outros=37005 val=0.000 · papelaria · TELA PARA PINTURA
- **M** 2024:412026 [39005] outros=37005 val=0.000 · digitacao_impressao · DIGITACAO
- **M** 2002:31039 [39005] outros=37005 val=0.000 · copia_encadernacao · ENCADERNACAO
- **M** 2008:15200 [38005] outros=38004 val=0.000 · midia_informatica · PEN DRIVE
- **M** 2017:32051 [40006] outros=37005 val=0.000 · papelaria · TELA PARA PINTURA
- **M** 2024:412074 [40006] outros=37005 val=0.000 · papelaria · TECIDO TNT
- **M** 1987:1610 [32004] outros=38005 val=0.000 · foto_equip · FLASH ELETRONICO
- **M** 1987:1651 [32003] outros=38005 val=0.000 · optica · LUNETA / TELESCOPIO
- **M** 1987:1669 [38005] outros=38007 val=0.000 · instrumento_musical · CONTRA-BAIXO
- **M** 1987:1672 [38005] outros=38007 val=0.000 · instrumento_musical · CITARA
- **M** 1987:2808 [38004] outros=37005 val=0.000 · papelaria · PASTA DE PLASTICO (NÃO ESCOLAR)
- **M** 1987:2810 [38004] outros=37005 val=0.000 · papelaria · FICHARIO PARA CARTAS
- **M** 1987:2811 [38004] outros=37005 val=0.000 · papelaria · PASTA SUSPENSA
- **M** 1987:3230 [38004] outros=38005 val=0.000 · lazer_natureza · PIC-NIC (TAXA) / TAXA DE PIC-NIC
- **M** 1987:4025 [40006] outros=38001 val=0.000 · colecionismo · ALBUM DE SELOS / SELOS (HOBBY)
- **M** 1987:4033 [33004] outros=38004 val=0.000 · equip_esportivo · TRAVA PARA CHUTEIRA
- **M** 1987:4038 [38001] outros=38005 val=0.000 · optica · MONOCULO
- **M** 1987:4312 [34004] outros=37006 val=0.000 · moradia_estudantil · LOCAÇÃO DE ALOJAMENTO ESTUDANTIL / LOCAÇÃO DE QUARTO / LOCAÇÃO DE VAGA (MORADIA)
- **M** 1995:1610 [32004] outros=38005 val=0.000 · foto_equip · FLASH ELETRÔNICO
- **M** 1995:1684 [32003] outros=38005 val=0.000 · foto_servico · MATERIAL OU INSTRUMENTO PARA REVELAÇÃO FOTOGRAFICA (HOBBY)
- **M** 1995:3317 [38004] outros=37005 val=0.000 · carnaval_artigo · KIT CARNAVALESCO
- **M** 1995:3320 [38001] outros=38004 val=0.000 · jogo_midia · SOFTWARE DE JOGO
- **M** 1995:4025 [40006] outros=38001 val=0.000 · colecionismo · SELO (HOBBY)
- **M** 1995:4038 [38001] outros=38005 val=0.000 · optica · MONÓCULO
- **M** 1995:4912 [37005] outros=37006 val=0.000 · moradia_estudantil · LOCAÇÃO DE ALOJAMENTO ESTUDANTIL
- **M** 2002:15081 [32004] outros=38004 val=0.000 · midia_informatica · ACESSORIOS DE IMPRESSORA
- **M** 2002:16099 [38005] outros=38007 val=0.000 · instrumento_acessorio · CORDA PARA INSTRUMENTOS MUSICAIS
- **M** 2002:27006 [38003] outros=38005 val=0.000 · passatempo_revista · CRUZADINHA (PALAVRA CRUZADA)
- **M** 2002:40022 [40006] outros=37005 val=0.000 · papelaria · ADESIVO PLASTICO OU PANFLETO / PANFLETO OU ADESIVO PLASTICO
- **M** 2002:40025 [40006] outros=38001 val=0.000 · colecionismo · ALBUM DE CARTOES / ALBUM DE SELOS / SELO (HOBBY)
- **M** 2002:40038 [38001] outros=38005 val=0.000 · optica · MONOCULO
- **M** 2002:49004 [37006] outros=37003 val=0.000 · curso_midia · CURSO EM DISCO / CURSO EM DISCO OU FITA (LINGUAFONE) / CURSO EM FITA CASSETE
- **M** 2008:15123 [32004] outros=38001 val=0.000 · videogame_equip · ACESSORIOS DE VIDEO GAME
- **M** 2008:28047 [32004] outros=38004 val=0.000 · midia_informatica · FITA DE FILMADORA
