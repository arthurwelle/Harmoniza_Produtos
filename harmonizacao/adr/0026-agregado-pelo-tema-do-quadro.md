# 0026 — AGREGADO pelo tema do quadro, com a linha oficial primeiro

Onda: `2027-01-01_arthurwelle_agregado-por-quadro` · Decisões: `#p01` a `#p11` · Status: aceita por Arthur
(2027-01-01); aprovação de outro membro dispensada pelo dono em 2026-12-31

## Contexto

- Cada quadro dos questionários tem uma célula AGREGADO (1987 e 1995: código `xx98` ou vizinho; 2002: `xx098`;
  2008 e 2017: `xx999`; 2024: `xxx999`), para o gasto que a família não discriminou dentro do quadro. São 280 células
  nos seis anos, em 46 grupos.
- A convenção `2026-12-28_arthurwelle_fila-revisao#r2` mandava essas células para o residual "Outros ..." do próprio
  quadro, para não forçá-las num produto (pedido da Cynthia, folhas 37 e 40006).
- Aplicada ao pé da letra, a r2 erra. Em muitos quadros o único residual é de outro nível 1, porque algum item avulso
  do quadro foi para outro tema (ex.: o quadro 15 de 2002, eletrodomésticos, só tem 38005 Outras recreações). E em
  2008 e 2017 o tradutor do IBGE (`fonte/ibge/tradutor_ibge.csv`) nomeia a linha do AGREGADO de vários quadros, que
  nem sempre é o residual: o AGREGADO de transportes é Urbano, o de manutenção de veículos é Manutenção e acessórios,
  o de farmacêuticos é Remédios.
- O problema encontrado foi de coerência: o AGREGADO do mesmo quadro estava em grupos diferentes conforme a edição.

## Opções consideradas

1. Aplicar a r2 como estava: residual do quadro, de qualquer tema.
2. Criar um grupo "não discriminado" por nível 1.
3. Seguir o tema do quadro, com a linha oficial primeiro, e igualar o destino entre edições.

## Decisão

Opção 3. Nova convenção, que revoga a r2. Células AGREGADO e códigos-cabeçalho vão, nesta ordem:

1. para o grupo da linha oficial do IBGE, quando o tradutor a nomeia;
2. para o grupo do tema do quadro, quando o quadro é de um tema só;
3. para o residual "Outros ..." do mesmo nível 1, quando o quadro mistura temas.

O mesmo quadro leva o AGREGADO ao mesmo grupo em todas as edições. Nunca para residual de outro nível 1.

Aplicação nesta onda (17 células):

| Quadro | Células | Para |
|---|---|---|
| Transportes (23; 2024: 401) | 2008:23999, 2017:23999, 2024:401999 | 34001 Urbano |
| Acessórios e manutenção de veículos (43) | 1995:4398, 2002:43098 | 34004 Manutenção de veículo |
| Documentação e seguro de veículos (50) | 1987:5098, 1995:5098 | 34007 Outros transporte |
| Produtos farmacêuticos (29) | 1987:2998, 1995:2998 | 36001 Remédios |
| Brinquedos, instrumentos, esporte e caça (43; 2024: 424) | 2017:43999, 2024:424999 | 38005 Outras recreações |
| Serviços bancários e profissionais (44) | 2008:44999 | 40006 Outras despesas diversas |
| Leitura (27; 2024: 406) | 2008:27999, 2017:27999, 2024:406999 | 38005 Outras recreações |
| AGREGADO de energia elétrica e água | 2017:6018, 2024:201009 | 31007 Outros serviços |

A onda registra também a ausência estrutural do aluguel estimado em 1995-1996 (`#p10`).

## Motivos (IA)

- O residual de outro tema tira o gasto do seu grupo de despesa e o põe num grupo sem relação (R6).
- A linha oficial do IBGE, onde existe, decide entre edições (ADR 0013); as edições sem tradutor seguem o destino das
  que têm, para que o mesmo quadro fique no mesmo grupo.
- 233 das 280 células já estavam no grupo do tema do quadro; mudá-las não aumenta a comparabilidade (R8).

## Motivos (humanos)

- Arthur (2027-01-01): aceitou todas as propostas; na leitura, "tudo em Outras recreações" (o IBGE diverge entre 2008,
  "Outras", e 2017, "Periódicos"); no AGREGADO de energia e água, "Outros serviços", que não força a célula num dos
  dois serviços.

## Consequências

- 17 células mudam de grupo; nenhum grupo fica vazio. O valor movido é pequeno: o maior é 1987:2998 e 2002-2017
  quadro 29 já estava em Remédios.
- A leitura não segue o tradutor de 2017 (Periódicos): escolha do dono para manter a série igual nas seis edições.
- Células com "AGREGADO" no nome que são itens nomeados (2002:44061 tarifas bancárias, 2008:49085 kit escolar) não
  seguem esta convenção.
- Quadros novos de edições futuras: aplicar os três passos ao entrar (ondas de entrada).
