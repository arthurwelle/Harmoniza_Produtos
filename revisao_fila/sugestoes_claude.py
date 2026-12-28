# Sugestões do Claude para a fila (só onde a confiança é alta). Gera sugestoes.json, chave = id do item.
# Índices referem-se à fila gerada em 2026-12-27 (itens.json); o script confere a célula antes de gravar.
import json
D = json.load(open('itens.json', encoding='utf-8'))['itens']
S = {}
def cel(it):
    c = it['celulas']; c = c if isinstance(c, list) else [c]
    return [x['k'] for x in c]
def put(n, acao, texto, para=None, cels=None, k=None):
    it = D[n]
    if k: assert k in cel(it), (n, k, cel(it))
    s = {'acao': acao, 'texto': texto}
    if para: s['para'] = para
    if cels: s['cels'] = cels
    S[it['id']] = s

# --- REVISAR, adiadas
M = 'As células já estão nos grupos que a evidência indica; o problema foi corrigido por onda posterior. Nada a mudar.'
for n, t in [(0, 'As 8 células de 2017 do quadro 42 já estão no grupo das edições anteriores (dentista 36003, psicólogo e hemodiálise 36005, cirurgia 36006, óculos e lente 36009, ambulância 36010).'),
             (1, 'Os casos evidentes já foram corrigidos (1995:901/902 em 32005, máquina de costura em 32004); o restante segue o grupo das edições seguintes.'),
             (3, 'Ferramentas já estão em 32003. "Metro" de 2017:23007 e 41009 é metrô (transporte), e "Lima" de 68019 é a fruta: estão certos onde estão.'),
             (4, 'Skate, patinete e porta-patins de 2008 já estão em 38001. O baldinho de praia de 2002 está numa célula de artigos esportivos e não se separa (R1).'),
             (6, 'Condomínio de jazigo já está em 40003 nas cinco edições, como recomendado.'),
             (7, 'Valor do imóvel adquirido já está em 89001 (não somar) e o consórcio em 42001, conforme a ADR 0009.'),
             (8, 'Cartão de celular em 31003 é coerente com a regra de serviço de celular em Telefonia (item 14 desta fila).'),
             (9, 'Linha telefônica é ativo (42003), como o IBGE e a ADR 0007; 1987, 1995 e 2017 entram pela proposta p13 do PR #2.'),
             (10, 'Três edições e o IBGE em 41006. Rejeitar a sugestão do formulário.'),
             (11, 'A ADR 0010 juntou reparos e reforma do quadro misto em 32001; 1995 já está coerente.'),
             (13, 'O grupo 12205 Pamonha já existe e tem células nas cinco edições. Nada a criar.'),
             (14, 'Serviço de celular já está em 31003 em todas as edições e aparelhos em 38002, como recomendado.'),
             (15, 'Seguro obrigatório já está em 34007 nas cinco edições.')]:
    put(n, 'manter', t)
put(2, 'mover', 'O INCRA de outros imóveis é imposto: vai para 41001, como IPTU e ITR de outros imóveis (o tradutor do IBGE 2017 põe os três em Impostos). Aluguel e garagem já estão em 40005; o título e a joia de clube ficam para decisão humana.', para='41001', cels=['2017:47026'], k='2017:47026')
put(5, 'mover', 'Binóculo, luneta e telescópio estão em 38005 em 1987 e 2002; só 2017 os põe em Brinquedos. As demais células já estão certas.', para='38005', cels=['2017:43044'], k='2017:43044')
put(16, 'aceitar', 'As células já estão em 12202 na main (aplicado por onda posterior). Aceitar só registra o fechamento.')
put(17, 'aceitar', 'As células já estão em 12204 na main (aplicado por onda posterior). Aceitar só registra o fechamento.')

# --- pendências
put(21, 'resposta', 'Resolver no pipeline, não no de-para: a coluna Tipo já marca Previdência, IR, Outras deduções e INSS do empregado doméstico em todas as edições, inclusive 1987 (5401-5406 e 5601-5602); o relatório usa isso na seção 5.6.')
put(25, 'mover', 'Violino e sanfona são instrumentos musicais, como violão e contrabaixo em 38005. O pandeiro pode ser brinquedo e fica para decisão humana. As células de 2024 equivalentes devem seguir.', para='38005', cels=['2017:43025', '2017:43037'], k='2017:43025')
put(46, 'resposta', 'Pôr aviso na aba Valores e na documentação dos grupos afetados: a versão total de 2024 inclui serviços fornecidos pelo governo, sem equivalente nas outras edições. Não mexer no de-para.')

# --- PR #2
for n in range(31, 43):
    put(n, 'aceitar', 'A série das outras edições e a célula equivalente (orgânica, light ou digital) concordam com a proposta; a mudança corrige um desvio de uma ou duas edições.')

# --- atribuições 2024
mv = {
 91:('01199','Outro cereal'),92:('01299','Outra leguminosa'),93:('04104','Outra oleaginosa'),94:('01101','Outro arroz'),
 95:('01208','Outro feijão'),96:('05105','Outra farinha ou fécula'),97:('05303','Outra massa'),98:('02309','Outro tubérculo'),
 99:('02309','Outra raiz'),100:('12103','Outro açúcar'),101:('02212','Outro legume'),102:('02107','Outra verdura'),
 103:('03118','Outra fruta'),105:('08104','Outra víscera'),106:('09109','Outro pescado'),107:('09109','Outro peixe'),
 108:('10202','Outro ovo'),109:('11106','Outro leite'),110:('11304','Outro derivado de leite'),112:('06104','Outro pão'),
 113:('06303','Outro biscoito'),114:('14104','Outro óleo'),115:('15303','Outro café'),117:('15206','Outro refrigerante'),
 119:('16103','Outro enlatado'),120:('16103','Outra conserva'),121:('13103','Outro sal'),122:('13210','Outro condimento'),
 123:('13210','Outro tempero'),124:('13210','Outra especiaria')}
for n, (g, nome) in mv.items():
    put(n, 'mover', f'O quadro 389 é a caderneta coletiva (comida comprada para casa), não alimentação fora do domicílio. "{nome}" vai para o grupo residual do seu produto, como "Outra ave" (389018) já foi para 10107.', para=g)
put(447, 'mover', 'Bebida não alcoólica foi para 15104 (Outras alcoólicas); o grupo certo é 15209 (Outras não alcoólicas). Está trocado com 389031.', para='15209')
put(448, 'mover', 'Bebida alcoólica foi para 15209 (Outras não alcoólicas); o grupo certo é 15104 (Outras alcoólicas). Está trocado com 389030.', para='15104')
for n in (129, 130):
    put(n, 'mover', 'Helicóptero e jato não são óleo diesel; vão para 34007 Outros transporte, com os demais transportes sem grupo próprio.', para='34007')
put(168, 'mover', 'O quadro 408 é o de remédios (o frete do quadro foi para 36001); "outros produtos farmacêuticos" fica em 36001.', para='36001')
for n, t in [(232, 'Contrabaixo é instrumento musical: em 2017 (43026) está em 38005, não em Brinquedos.'),
             (598, 'Instrumentos musicais estão em 38005 em 2017 (violão, contrabaixo, teclado...).'),
             (233, 'Medalha segue troféu e escudo de time, que estão em 38005 em 2017.')]:
    put(n, 'mover', t, para='38005')
put(243, 'mover', 'Todas as outras aulas esportivas do quadro 429 estão em 37003; canoagem ou remo não tem razão para ir a 37006.', para='37003')
for n in (340, 348, 407, 417, 424):
    put(n, 'mover', 'O quadro 385 é comida para viagem/delivery; os itens equivalentes de 2017 (quadro 85) estão em 16104 Refeição pronta.', para='16104')
for n in (460, 465, 467):
    put(n, 'mover', 'O quadro 402 é alimentação fora do domicílio: os outros refrigerantes zero e diet do mesmo quadro estão em 16201. A descrição igual a 2017 veio de outro quadro.', para='16201')
put(586, 'mover', 'Consultas não médicas (psicólogo, nutricionista, fonoaudiólogo) estão em 36005, não em consulta médica.', para='36005')
put(588, 'mover', '"Outros serviços de saúde" é residual: vai para 36010 Outras assistência à saúde, não consulta médica.', para='36010')
put(612, 'mover', 'INCRA de outros imóveis é imposto (41001), como IPTU e ITR de outros imóveis.', para='41001')
put(613, 'mover', '"Outros impostos de outros imóveis" é imposto corrente (41001), não aquisição de imóvel.', para='41001')

pular = {104,111,116,118,126,127,150,151,170,234,242,253,256,257,271,273,279,294,329,330,331,332,379,482,594,595,639,668,670,675}
pular |= set(range(152,167)) | set(range(206,220)) | set(range(260,266)) | set(range(496,505)) | set(range(554,561)) | {567,568} | set(range(570,578))
for n, it in enumerate(D):
    if it['tipo'].startswith('atrib') and it['id'] not in S and n not in pular:
        put(n, 'confirmar', 'O grupo atribuído é o das células equivalentes de 2017 ou o dominante do quadro, e o conceito confere.')
json.dump(S, open('sugestoes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
from collections import Counter
print(len(S), Counter(v['acao'] for v in S.values()))
