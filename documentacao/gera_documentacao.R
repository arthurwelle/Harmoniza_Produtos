# Gera a documentação grupo a grupo da harmonização de produtos (PDF).
#
# Uso, da raiz do repositório (pasta web/):
#   Rscript documentacao/gera_documentacao.R
#
# Lê só arquivos do repositório:
#   harmonizacao/estado/{grupos,pendencias,regras,quadros}.csv
#   harmonizacao/decisoes_todas.csv, harmonizacao/adr/*.md
#   data/estado/{produtos,folhas}.csv, data/estado/meta.json
#   data/valores/valores.csv
#   documentacao/textos/introducao.tex, documentacao/notas_grupos.csv
# Escreve documentacao/build/*.tex e documentacao/Documentacao_Grupos_Harmonizados.pdf.
# Precisa de xelatex (TinyTeX ou MiKTeX) e pandoc (vem com o RStudio/rmarkdown).

suppressPackageStartupMessages(library(data.table))

RAIZ  <- normalizePath(".", winslash = "/")
DOC   <- file.path(RAIZ, "documentacao")
BUILD <- file.path(DOC, "build")
dir.create(BUILD, showWarnings = FALSE)
ANOS  <- c("1987", "1995", "2002", "2008", "2017", "2024")
LAB   <- setNames(c("1987-88", "1995-96", "2002-03", "2008-09", "2017-18", "2024-25"), ANOS)
le    <- function(f, ...) fread(file.path(RAIZ, f), encoding = "UTF-8", colClasses = "character", ...)

# ---------------------------------------------------------------- texto ----
esc <- function(s) {
  s <- ifelse(is.na(s), "", s)
  s <- gsub("**", "", s, fixed = TRUE)
  s <- gsub("`", "", s, fixed = TRUE)
  s <- gsub("\\", "\001", s, fixed = TRUE)
  s <- gsub("([&%$#_{}])", "\\\\\\1", s)
  s <- gsub("~", "\\textasciitilde{}", s, fixed = TRUE)
  s <- gsub("^", "\\textasciicircum{}", s, fixed = TRUE)
  s <- gsub("\001", "\\textbackslash{}", s, fixed = TRUE)
  sim <- c("⇒" = "$\\Rightarrow$", "→" = "$\\to$", "←" = "$\\leftarrow$", "↔" = "$\\leftrightarrow$",
           "≥" = "$\\geq$", "≤" = "$\\leq$", "≠" = "$\\neq$", "≈" = "$\\approx$", "×" = "$\\times$",
           "✓" = "$\\checkmark$", "…" = "...", "−" = "-", "\u00a0" = " ", "�" = "?", "·" = "\\textperiodcentered{}",
           "›" = "\\guilsinglright{}", "∪" = "$\\cup$", "∩" = "$\\cap$", "∈" = "$\\in$", "⊂" = "$\\subset$",
           "≡" = "$\\equiv$", "±" = "$\\pm$", "★" = "*", "⚑" = "", "✗" = "x", "⟶" = "$\\to$", "⟹" = "$\\Rightarrow$")
  for (k in names(sim)) s <- gsub(k, sim[[k]], s, fixed = TRUE)
  s
}
# texto todo em maiúsculas vira caixa baixa com inicial maiúscula
caixa <- function(s) {
  s <- trimws(gsub("\\s+", " ", s))
  up <- !grepl("[[:lower:]]", s) & grepl("[[:upper:]]", s)
  l <- tolower(s[up])
  s[up] <- paste0(toupper(substr(l, 1, 1)), substring(l, 2))
  s
}
# pontos de quebra em ids e listas sem espaço
brk <- function(s) gsub("(\\\\_|/|;|#|:)", "\\1\\\\allowbreak{}", s)
br <- function(x, d = 1) formatC(x, format = "f", digits = d, big.mark = ".", decimal.mark = ",")
mil <- function(x) formatC(x, format = "d", big.mark = ".", decimal.mark = ",")
ACENTO <- c(Servicos = "Serviços", servicos = "serviços", Habitacao = "Habitação", Vestuario = "Vestuário",
  Assistencia = "Assistência", saude = "saúde", Educacao = "Educação", educacao = "educação",
  Recreacao = "Recreação", recreacao = "recreação", Diminuicao = "Diminuição", Transferencia = "Transferências",
  Remedios = "Remédios", Manutencao = "Manutenção", Mobiliarios = "Mobiliários", Eletrodomesticos = "Eletrodomésticos",
  Calcados = "Calçados", Joias = "Joias", crianca = "criança", Alcool = "Álcool", veiculo = "veículo",
  veiculos = "veículos", Aquisicao = "Aquisição", aquisicao = "aquisição", Oleo = "Óleo", Pedagio = "Pedágio",
  Consulta = "Consulta", dentario = "dentário", medica = "médica", Hospitalizacao = "Hospitalização",
  cirurgia = "cirurgia", Periodicos = "Periódicos", Diversoes = "Diversões", Cerimonias = "Cerimônias",
  Imoveis = "Imóveis", imoveis = "imóveis", Imovel = "Imóvel", imovel = "imóvel", Contribuicoes = "Contribuições",
  Previdencia = "Previdência", Pensoes = "Pensões", Emprestimo = "Empréstimo", Emprestimos = "Empréstimos",
  carne = "carnê", Prestacao = "Prestação", Nao = "Não", nao = "não", publica = "pública", Pensao = "Pensão",
  aliment = "alimentícia", doacao = "doação", doacoes = "doações", Transferencias = "Transferências",
  transitorias = "transitórias", Aplicacoes = "Aplicações", Comunicacao = "Comunicação", tecnicas = "técnicas",
  Gas = "Gás", domestico = "doméstico", eletrica = "elétrica", Agua = "Água", Telefonia = "Telefonia",
  acessorios = "acessórios", Periodicos = "Periódicos", Cabeleireiro = "Cabeleireiro", Manicuro = "Manicuro",
  Proprio = "Próprio", proprio = "próprio", Inventario = "Inventário", Gastos = "Gastos", Servico = "Serviço",
  Bicicleta = "Bicicleta", Outros = "Outros", Outras = "Outras", Bolsa = "Bolsa", Urbano = "Urbano",
  bancarios = "bancários", Jazigo = "Jazigo", Valor = "Valor", Fumo = "Fumo", Empregado = "Empregado")
acentua <- function(s) {
  s <- gsub("_", " ", s)
  for (k in names(ACENTO)) s <- gsub(paste0("\\b", k, "\\b"), ACENTO[[k]], s, perl = TRUE)
  s
}
n1_limpo <- function(s) sub("^[0-9]+\\.\\s*", "", acentua(s))
caminho <- function(n1, n2) {
  x <- esc(n1_limpo(n1))
  if (!is.na(n2) && grepl("^[0-9]+\\.[0-9]+", n2))
    x <- paste0(x, " \\guilsinglright{} ", esc(sub("^[0-9.]+\\s*", "", n2)))
  x
}

# --------------------------------------------------------------- dados -----
grp <- le("harmonizacao/estado/grupos.csv")
fol <- le("data/estado/folhas.csv")
prd <- le("data/estado/produtos.csv")
dec <- le("harmonizacao/decisoes_todas.csv")
pen <- le("harmonizacao/estado/pendencias.csv")
reg <- le("harmonizacao/estado/regras.csv")
qua <- le("harmonizacao/estado/quadros.csv")
val <- le("data/valores/valores.csv", sep = ";")
meta <- jsonlite::fromJSON(file.path(RAIZ, "data/estado/meta.json"))
notas <- if (file.exists(file.path(DOC, "notas_grupos.csv")))
  fread(file.path(DOC, "notas_grupos.csv"), encoding = "UTF-8", colClasses = "character", sep = "|", quote = "") else
  data.table(cod = character(), tipo = character(), texto = character())

commit <- tryCatch(system("git log -1 --format=%h·%cs", intern = TRUE), error = function(e) meta$commit)
commit <- if (length(commit)) commit else meta$commit

# células
prd[, desc := caixa(descri_item)]
cel <- prd[, .(quadro = quadro[1], descs = list(unique(desc[!duplicated(tolower(desc))])),
               decisao = decisao[1], tipo = tipo[1], grupo_de = grupo_de[1],
               agreg = any(grepl("AGREGADO", descri_item, ignore.case = TRUE)), n_it = .N),
           by = .(ano, codigo, cod_final)]
cel[, chave := paste0(ano, ":", codigo)]
conf_dec <- dec[, .(decisao = id, conf_ult = confianca)]
cel <- merge(cel, conf_dec, by = "decisao", all.x = TRUE)
cel[, cod_num := suppressWarnings(as.numeric(codigo))]
setorder(cel, cod_final, ano, quadro, cod_num)
mapa_cel <- setNames(cel$cod_final, cel$chave)

# quadros
qua[, Desc := sub("^\\s*(QUADRO|Quadro)\\s*[0-9]+\\s*[-–]\\s*", "", Desc_Quadro)]
qua[, Desc := sub("\\s*;\\s*$", "", sub("\\.\\s*Ex\\.:.*$", "", Desc))]
qua[, Desc := caixa(Desc)]
desc_quadro <- setNames(qua$Desc, paste0(qua$Ano, ":", qua$Quadro_H))

# grupos: ordem, partes
fol <- merge(fol, grp[, .(cod_final = Cod_harmo, nivel1, nivel2)], by = "cod_final", all.x = TRUE)
fol[, n1num := suppressWarnings(as.integer(sub("\\..*$", "", n1)))]
fol[is.na(n1num), n1num := as.integer(substr(cod_final, 1, 2))]
fol[, parte := fcase(n1num <= 16, 1L, n1num %in% c(31:40, 48), 2L, n1num == 41, 3L,
                     n1num %in% c(42, 43, 89), 4L, n1num %in% 44:47, 5L, default = 6L)]
fol[cod_final == "89001", parte := 4L]
PARTES <- data.table(parte = 1:6,
  nome = c("Alimentação", "Despesas de consumo não alimentares", "Outras despesas correntes",
           "Aumento do ativo e diminuição do passivo", "Rendimentos", "Inventário"),
  curto = c("Alimentação", "Consumo não alimentar", "Outras despesas", "Ativo e passivo", "Rendimentos", "Inventário"),
  cor = c("dalim", "dcons", "doutr", "dativ", "drend", "dinv"))
ativos <- fol[status == "ativo"]
setorder(ativos, parte, n1num, cod_final)
ativos[n1 == "(sem nível 1)" | n1 == "", n1 := paste0(n1num, ". ", acentua(nivel2))]

# decisões ligadas a cada grupo
parse_cel <- function(s) unlist(regmatches(s, gregexpr("[0-9]{4}:[0-9]+", s)))
dec[, celv := lapply(celulas, parse_cel)]
dec[, grupos := mapply(function(de, para, cv, mov) {
  g <- c(strsplit(de, ";")[[1]], strsplit(para, ";")[[1]], unname(mapa_cel[cv]),
         regmatches(mov, gregexpr("(?<=>)[0-9]{5}", mov, perl = TRUE))[[1]])
  unique(trimws(g[!is.na(g) & nchar(g) == 5]))
}, de, para, celv, movimentos, SIMPLIFY = FALSE)]
revogadas <- unique(unlist(strsplit(dec$revoga[dec$revoga != ""], ";")))
dec_lista <- dec[!(tipo == "ATRIBUIR" & confianca == "ALTA")]
dec_long <- dec_lista[, .(cod = unlist(grupos)), by = id]

# pendências e regras por grupo
grupos_de <- function(gs, cs) {
  g <- c(strsplit(gs, ";")[[1]], unname(mapa_cel[parse_cel(cs)]))
  unique(trimws(g[!is.na(g) & nzchar(g)]))
}
pen[, gl := mapply(grupos_de, grupos, celulas, SIMPLIFY = FALSE)]
reg[, gl := mapply(grupos_de, grupos, celulas, SIMPLIFY = FALSE)]
pen_long <- pen[, .(cod = unlist(gl)), by = id]
reg_long <- reg[, .(cod = unlist(gl)), by = id]

# ADRs que citam o grupo (código de 5 dígitos solto, não precedido de "ano:")
adr_arq <- sort(list.files(file.path(RAIZ, "harmonizacao/adr"), "\\.md$", full.names = TRUE))
adr <- rbindlist(lapply(adr_arq, function(f) {
  tx <- readLines(f, encoding = "UTF-8", warn = FALSE)
  num <- sub("^([0-9]{4}).*", "\\1", basename(f))
  tit <- sub("^#\\s*(ADR\\s*)?[0-9]{4}\\s*[—-]\\s*", "", tx[1])
  m <- unique(unlist(regmatches(tx, gregexpr("(?<![0-9:])[0-9]{5}(?![0-9])", tx, perl = TRUE))))
  data.table(num = num, titulo = tit, arq = f, cods = list(intersect(m, grp$Cod_harmo)))
}))
adr_long <- adr[, .(cod = unlist(cods)), by = .(num, titulo)]

# coleta: questionário, período de referência e registro de cada célula, com o peso no grupo
# (data/valores/coleta_celulas.csv, gerado a partir dos fatores de anualização dos microdados)
col <- if (file.exists(file.path(RAIZ, "data/valores/coleta_celulas.csv")))
  le("data/valores/coleta_celulas.csv") else data.table(ano = character(), codigo = character(), cod_harmo = character())
if (nrow(col)) {
  col[, pct_grupo := as.numeric(pct_grupo)]
  col[, rot := paste0(periodo, fifelse(registro == "mensal", ", mensal", ""))]
  col[, combo := paste(questionario, periodo, registro, sep = " · ")]
}
rot_cel <- setNames(col$rot, paste0(col$ano, ":", col$codigo))
# mudanças entre edições consecutivas (data/valores/coleta_mudancas.csv): coleta nova = parte do
# valor do grupo numa combinação que ele não tinha antes; quadro de outro conteúdo = parte do valor
# num quadro cujo conteúdo não corresponde ao de nenhum quadro em que o grupo estava antes
cmu <- if (file.exists(file.path(RAIZ, "data/valores/coleta_mudancas.csv")))
  le("data/valores/coleta_mudancas.csv") else data.table(cod_harmo = character(), para = character())
for (k in intersect(c("pct_coleta", "pct_quadro"), names(cmu))) set(cmu, j = k, value = as.numeric(cmu[[k]]))

# valores (regiões metropolitanas)
val <- val[cod != "" & recorte == "Regiões metropolitanas"]
for (k in c("prev", "tot", "gasto")) set(val, j = k, value = suppressWarnings(as.numeric(val[[k]])))

# --------------------------------------------------------- tabelas fixas ---
w <- function(x, f) { con <- file(file.path(BUILD, f), "w", encoding = "UTF-8"); writeLines(x, con); close(con) }

te <- cel[, .(celulas = .N, itens = sum(n_it), grupos = uniqueN(cod_final),
              agreg = sum(agreg)), by = ano][order(ano)]
dg <- dec[, .N, by = tipo]
w(c("\\begin{center}\\small", "\\begin{tabular}{lrrrr}", "\\toprule",
    "Edição & Células & Itens & Grupos com célula & Células AGREGADO \\\\", "\\midrule",
    te[, sprintf("\\ano{%s} & %s & %s & %s & %s \\\\", ano, mil(celulas), mil(itens), grupos, agreg)],
    "\\bottomrule", "\\end{tabular}\\par\\vspace{2pt}",
    sprintf("{\\footnotesize Itens = códigos completos (com sinônimos). %s grupos ativos; %s decisões registradas, das quais %s atribuições de células de 2024-25.}",
            nrow(ativos), mil(nrow(dec)), mil(dg[tipo == "ATRIBUIR", N])),
    "\\end{center}"), "tab_edicoes.tex")

tipo_reg <- c(excecao_r1 = "Exceção à R1", ausencia_estrutural = "Ausência estrutural", convencao = "Convenção")
link_g <- function(g) paste(vapply(g, function(x) sprintf("\\hyperlink{g%s}{%s}", x, x), ""), collapse = ", ")
linhas_reg <- reg[, sprintf("\\regitem{%s}{%s}{%s}{%s}{%s}", esc(tipo_reg[tipo]), esc(id),
  vapply(gl, function(g) link_g(intersect(g, ativos$cod_final)), ""),
  esc(fifelse(anos == "", "todas", gsub(";", ", ", anos))),
  paste0(esc(enunciado), if (TRUE) "" else "",
         fifelse(status != "" & status != "ativa", paste0(" \\textit{(", esc(status), fifelse(revogada_por != "", paste0(", revogada por ", esc(revogada_por)), ""), ")}"), "")))]
w(linhas_reg, "tab_regras.tex")

pa <- pen[status == "aberta"]
w(if (nrow(pa)) pa[, sprintf("\\penditem{%s}{%s}{%s}{%s}", esc(id), esc(data),
  vapply(gl, function(g) link_g(intersect(g, ativos$cod_final)), ""), esc(descricao))] else
  "Nenhuma pendência aberta.", "tab_pendencias.tex")

# ------------------------------------------------------------ ficha -------
cor_tipo <- c(MOVER = "tmover", ATRIBUIR = "tatrib", CRIAR = "testr", UNIR = "testr", DIVIDIR = "testr",
              REGRA = "testr", RENOMEAR = "testr", MANTER = "tmanter", REVISAR = "trevisar")
curta <- function(id) sub("^([0-9-]{10})_", "\\1 ", id)

ficha <- function(g) {
  G <- ativos[cod_final == g]
  P <- PARTES[parte == G$parte]
  cg <- cel[cod_final == g]
  out <- character()
  add <- function(...) out <<- c(out, ...)

  # cabeçalho
  regua <- vapply(ANOS, function(a) {
    x <- cg[ano == a]
    if (!nrow(x)) sprintf("\\anovazio{%s}", a) else
      sprintf("\\anocheio{%s}{%s}{%s}", a, nrow(x), sum(x$n_it))
  }, "")
  add(sprintf("\\grupo{%s}{%s}{%s}{%s}{%s}", g, esc(acentua(G$nome)), P$cor,
              caminho(G$n1, G$n2),
              paste(regua, collapse = "")))

  # valores
  v <- val[cod == g]
  if (nrow(v) && any(v$status == "ok")) {
    linha <- function(rot, m, campo, d) {
      x <- vapply(ANOS, function(a) { y <- v[ano == a & modo == m]; if (nrow(y) && y$status[1] == "ok") y[[campo]][1] else NA_real_ }, 0)
      mx <- max(x, na.rm = TRUE)
      cels <- vapply(x, function(z) if (is.na(z)) "--" else
        sprintf("\\cellcolor{%s!%d}%s", P$cor, as.integer(round(4 + 36 * z / mx)), br(z, d)), "")
      paste0(rot, " & ", paste(cels, collapse = " & "), " \\\\")
    }
    d1 <- if (max(v$tot, na.rm = TRUE) < 0.1) 3 else 2
    add("\\valores{",
        linha("\\% da despesa de consumo, monetária", "mon", "tot", d1),
        linha("\\% da despesa de consumo, total", "tot", "tot", d1),
        linha("Famílias com gasto (\\%)", "mon", "prev", 1),
        if (any(!is.na(v$gasto))) linha("Gasto médio mensal (R\\$ jan/2018)", "mon", "gasto", 2),
        "}")
  }

  # coleta por edição: composição do valor do grupo e parte que mudou desde a edição anterior
  cc <- col[cod_harmo == g, .(pct = sum(pct_grupo)), by = .(ano, combo)]
  if (nrow(cc)) {
    ant <- NULL
    lin <- character()
    for (a in ANOS) {
      x <- cc[ano == a][order(-pct)]
      if (!nrow(x)) { ant <- NULL; next }
      comp <- paste(sprintf("%s (%s\\%%)", esc(x$combo), round(x$pct)), collapse = "; ")
      mud <- ""
      mm <- cmu[cod_harmo == g & para == a]
      if (!is.null(ant) && nrow(mm)) {
        f <- function(v, rot) if (v >= 95) sprintf("\\textcolor{clacuna}{%s: todo o grupo}", rot) else
          if (v >= 1) sprintf("\\textcolor{cregra}{%s: %d\\%%}", rot, as.integer(round(v))) else NULL
        mud <- paste(c(f(mm$pct_coleta, "coleta nova"), f(mm$pct_quadro, "quadro de outro conteúdo")), collapse = "; ")
      }
      lin <- c(lin, sprintf("\\ano{%s} & %s & %s \\\\", a, comp, mud))
      ant <- x
    }
    add(sprintf("\\caixa{cnota}{Coleta}{{\\scriptsize Questionário · período de referência · registro (parcela do valor do grupo na edição). Período: o do fator de anualização dos microdados. Registro mensal: último valor mensal e número de meses. À direita, a parte do grupo que mudou em relação à edição anterior.}\\par{\\scriptsize\\setlength{\\tabcolsep}{3pt}\\begin{tabularx}{\\linewidth}{@{}l>{\\raggedright\\arraybackslash}X>{\\raggedright\\arraybackslash}p{2.6cm}@{}}%s\\end{tabularx}}}",
                paste(lin, collapse = "")))
  }

  # notas manuais
  for (i in seq_len(nrow(notas[cod == g]))) {
    n <- notas[cod == g][i]
    add(sprintf("\\caixa{%s}{%s}{%s}", if (n$tipo == "limite") "clacuna" else "cnota",
                if (n$tipo == "limite") "Limite" else "Nota", esc(n$texto)))
  }
  # regras
  rg <- reg[id %in% reg_long[cod == g, id]]
  for (i in seq_len(nrow(rg)))
    add(sprintf("\\caixa{cregra}{Regra · %s}{%s {\\scriptsize\\textcolor{chist}{(%s%s)}}}", esc(tipo_reg[rg$tipo[i]]),
                esc(rg$enunciado[i]), esc(rg$id[i]),
                if (rg$status[i] != "" && rg$status[i] != "ativa") paste0(", ", esc(rg$status[i])) else ""))
  # lacunas
  aus <- setdiff(ANOS, cg$ano)
  if (length(aus)) {
    expl <- reg[tipo == "ausencia_estrutural" & id %in% reg_long[cod == g, id], unlist(strsplit(anos, ";"))]
    sem <- setdiff(aus, expl)
    if (length(sem))
      add(sprintf("\\caixa{clacuna}{Lacuna}{Sem célula em %s, sem regra de ausência estrutural registrada. Os valores do grupo nessas edições são zero por construção, não por ausência de gasto.}",
                  paste(LAB[sem], collapse = ", ")))
  }
  # pendências
  pg <- pen[id %in% pen_long[cod == g, id]]
  for (i in which(pg$status == "aberta"))
    add(sprintf("\\caixa{cpend}{Pendência aberta}{%s {\\scriptsize\\textcolor{chist}{(%s, %s)}}}",
                esc(pg$descricao[i]), esc(pg$id[i]), esc(pg$data[i])))
  rs <- pg[status != "aberta"]
  if (nrow(rs))
    add(sprintf("\\caixa{chist}{Questões já tratadas}{\\begin{itemize}\\itemsep0pt\\scriptsize %s\\end{itemize}}",
                paste(sprintf("\\item %s \\textcolor{chist}{(%s; resolvida em %s)}", esc(rs$descricao), esc(rs$id),
                              esc(curta(rs$resolvida_em))), collapse = " ")))
  # ADRs
  ag <- adr_long[cod == g]
  if (nrow(ag))
    add(sprintf("\\caixa{cnota}{Citado em}{%s}",
                paste(sprintf("\\hyperlink{adr%s}{ADR %s} (%s)", ag$num, ag$num, esc(ag$titulo)), collapse = "; ")))

  # decisões
  dg <- dec_lista[id %in% dec_long[cod == g, id]]
  setorder(dg, data, id)
  if (nrow(dg)) {
    it <- vapply(seq_len(nrow(dg)), function(i) {
      d <- dg[i]
      cv <- d$celv[[1]]
      ctxt <- if (length(cv) > 14) paste0(paste(cv[1:14], collapse = "; "), sprintf("; e mais %d", length(cv) - 14)) else paste(cv, collapse = "; ")
      dp <- if (nzchar(d$de) || nzchar(d$para))
        sprintf(" \\quad %s $\\to$ %s", link_g(strsplit(d$de, ";")[[1]][nzchar(strsplit(d$de, ";")[[1]])]),
                link_g(strsplit(d$para, ";")[[1]][nzchar(strsplit(d$para, ";")[[1]])])) else ""
      mot <- esc(d$motivo_ia)
      if (nzchar(d$motivo_humano) && d$tipo != "ATRIBUIR")
        mot <- paste0(mot, " \\textit{Revisão humana: ", esc(d$motivo_humano), "}")
      de_v <- strsplit(d$de, ";")[[1]]; pa_v <- strsplit(d$para, ";")[[1]]
      sent <- if (d$tipo %in% c("MOVER", "ATRIBUIR", "CRIAR", "UNIR", "DIVIDIR") && g %in% pa_v && !(g %in% de_v)) "\\sentido{tmover}{entra no grupo}" else
              if (d$tipo %in% c("MOVER", "UNIR", "DIVIDIR") && g %in% de_v && !(g %in% pa_v)) "\\sentido{trevisar}{sai do grupo}" else ""
      st <- c(sent, if (d$veredito != "aceita") sprintf("\\textcolor{trevisar}{[%s]}", esc(d$veredito)),
              if (d$id %in% revogadas) "\\textcolor{trevisar}{[revogada depois]}",
              if (nzchar(d$revoga)) sprintf("{\\scriptsize revoga %s}", brk(esc(gsub(";", "; ", d$revoga)))))
      sprintf("\\decitem{%s}{%s}{%s}{%s}{%s%s}{%s}", d$tipo, d$confianca, brk(esc(curta(d$id))),
              paste(st, collapse = " "), esc(ctxt), dp, mot)
    }, "")
    n_at <- dec[tipo == "ATRIBUIR" & confianca == "ALTA" & id %in% dec[, id[vapply(grupos, function(x) g %in% x, TRUE)]], .N]
    add("\\begin{decisoes}", it,
        if (n_at) sprintf("\\item[] {\\scriptsize\\textcolor{chist}{Mais %d atribuições de células de 2024-25 com confiança alta, não listadas.}}", n_at),
        "\\end{decisoes}")
  }

  # conteúdo por edição
  add("\\conteudo{")
  for (a in ANOS) {
    x <- cg[ano == a]
    if (!nrow(x)) { add(sprintf("\\edvazia{%s}", a)); next }
    add(sprintf("\\edicao{%s}{%s}", a, nrow(x)))
    for (q in unique(x$quadro)) {
      dq <- desc_quadro[paste0(a, ":", q)]
      y <- x[quadro == q]
      # período das células: no cabeçalho se é um só; em cada célula se o quadro mistura períodos
      rc <- rot_cel[paste0(a, ":", sub("^0+", "", y$codigo))]
      ru <- unique(rc[!is.na(rc)])
      dq <- paste(c(if (!is.na(dq)) esc(dq), if (length(ru) == 1) esc(ru)), collapse = " · ")
      add(sprintf("\\quadro{%s}{%s}", esc(q), dq))
      tag <- if (length(ru) > 1) ifelse(is.na(rc), "", sprintf(" {\\tiny\\textcolor{cregra}{[%s]}}", esc(rc))) else rep("", nrow(y))
      marc <- ifelse(y$agreg, "celagr",
              ifelse(a == "2024" & y$conf_ult %in% "MEDIA", "celmed",
              ifelse(a == "2024" & y$conf_ult %in% "BAIXA", "celbai",
              ifelse(nzchar(y$decisao) & y$tipo != "ATRIBUIR", "celmov", "celpad"))))
      corm <- ifelse(marc == "celmov", cor_tipo[y$tipo], "")
      corm[is.na(corm)] <- "tmover"
      add(sprintf("\\cel{%s}{%s}{%s}{%s%s}", marc, corm, esc(y$codigo),
                  vapply(y$descs, function(s) gsub(",(?! )", ",\\\\hspace{0pt}", paste(esc(s), collapse = "; "), perl = TRUE), ""),
                  tag))
    }
  }
  add("}")
  out
}

# ---------------------------------------------------------- documento -----
corpo <- character()
for (pt in unique(ativos$parte)) {
  P <- PARTES[parte == pt]
  corpo <- c(corpo, sprintf("\\parte{%d}{%s}{%s}{%s}", pt, P$cor, esc(P$nome), esc(P$curto)))
  A <- ativos[parte == pt]
  for (n in unique(A$n1)) {
    corpo <- c(corpo, sprintf("\\chapter{%s}", esc(n1_limpo(n))))
    B <- A[n1 == n]
    for (sub2 in unique(B$n2)) {
      if (length(unique(B$n2)) > 1 && nzchar(sub2) && grepl("^[0-9]", sub2))
        corpo <- c(corpo, sprintf("\\subgrupo{%s}{%s}", P$cor, esc(acentua(sub2))))
      for (g in B[n2 == sub2, cod_final]) corpo <- c(corpo, ficha(g))
    }
  }
}

# anexo A: ADRs via pandoc
pandoc <- rmarkdown::pandoc_exec()
adr_tex <- unlist(lapply(seq_len(nrow(adr)), function(i) {
  tmp <- tempfile(fileext = ".md")
  tx <- readLines(adr$arq[i], encoding = "UTF-8", warn = FALSE)
  tx[1] <- sprintf("# ADR %s — %s", adr$num[i], adr$titulo[i])
  con <- file(tmp, "w", encoding = "UTF-8"); writeLines(tx, con); close(con)
  r <- system2(pandoc, c("-f", "markdown-auto_identifiers", "-t", "latex", shQuote(tmp)), stdout = TRUE)
  tt <- gregexpr("\\\\texttt\\{[^}]*\\}", r)
  regmatches(r, tt) <- lapply(regmatches(r, tt), function(m) gsub("(/|\\\\_|#|\\.)", "\\1\\\\allowbreak{}", m))
  r <- gsub("^\\\\section\\{", sprintf("\\\\hypertarget{adr%s}{}\\\\section{", adr$num[i]), r)
  c(r, "")
}))
w(adr_tex, "anexo_adr.tex")

# anexo B: ondas
on <- dec[, .(inicio = min(data), n = .N, aceitas = sum(veredito == "aceita")), by = .(onda)]
on <- merge(on, as.data.table(meta$ondas)[, .(onda, tipo, autor)], by = "onda", all.x = TRUE)
setorder(on, inicio, onda)
w(c("\\begin{footnotesize}\\begin{longtable}{@{}p{0.62\\linewidth}lrr@{}}", "\\toprule",
    "Onda & Tipo & Decisões & Aceitas \\\\", "\\midrule\\endhead",
    on[, sprintf("%s & %s & %s & %s \\\\", esc(onda), esc(fifelse(is.na(tipo), "", tipo)), mil(n), mil(aceitas))],
    "\\bottomrule\\end{longtable}\\end{footnotesize}"), "anexo_ondas.tex")

# anexo C: grupos extintos
ex <- grp[status != "ativo"]
w(if (nrow(ex)) ex[, sprintf("\\item[\\hypertarget{g%s}{%s}] %s. Extinto em %s%s.", Cod_harmo, Cod_harmo, esc(acentua(nome)), esc(curta(extinto_em)),
                              fifelse(substituido_por != "", paste0("; substituído por ", vapply(substituido_por, link_g, "")), ""))]
  else "\\item[] Nenhum.", "anexo_extintos.tex")

capa <- sprintf(c("\\newcommand\\versao{%s}", "\\newcommand\\geradoem{%s}", "\\newcommand\\ngrupos{%s}",
                  "\\newcommand\\ncelulas{%s}", "\\newcommand\\nitens{%s}", "\\newcommand\\ndecisoes{%s}"),
                c(esc(commit), format(Sys.Date(), "%d/%m/%Y"), nrow(ativos), mil(nrow(cel)), mil(nrow(prd)), mil(nrow(dec))))
w(capa, "versao.tex")
w(corpo, "grupos.tex")
file.copy(file.path(DOC, "preambulo.tex"), BUILD, overwrite = TRUE)
file.copy(file.path(DOC, "textos/introducao.tex"), BUILD, overwrite = TRUE)
file.copy(file.path(DOC, "documentacao.tex"), BUILD, overwrite = TRUE)

# --------------------------------------------------------- compila -------
old <- setwd(BUILD)
ok <- tryCatch({ tinytex::xelatex("documentacao.tex", bib_engine = NULL, clean = FALSE); TRUE },
               error = function(e) { message(conditionMessage(e)); FALSE })
setwd(old)
if (!ok) stop("xelatex falhou; ver documentacao/build/documentacao.log")
file.copy(file.path(BUILD, "documentacao.pdf"), file.path(DOC, "Documentacao_Grupos_Harmonizados.pdf"), overwrite = TRUE)
lg <- readLines(file.path(BUILD, "documentacao.log"), warn = FALSE)
falta <- unique(grep("Missing character", lg, value = TRUE))
if (length(falta)) { cat("Caracteres sem glifo:\n"); writeLines(head(falta, 20)) }
cat("OK:", file.path(DOC, "Documentacao_Grupos_Harmonizados.pdf"), "\n")
