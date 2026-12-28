# Monta a fila de revisão (itens.json, grupos.json) para a página de celular.
# Uso, da pasta web/: Rscript revisao_fila/monta_fila.R
suppressPackageStartupMessages({ library(data.table); library(jsonlite) })
le <- function(f, ...) fread(f, encoding = "UTF-8", colClasses = "character", ...)
dec <- le("harmonizacao/decisoes_todas.csv")
prd <- le("data/estado/produtos.csv")
grp <- le("harmonizacao/estado/grupos.csv")[status == "ativo"]
pen <- le("harmonizacao/estado/pendencias.csv")
qua <- le("harmonizacao/estado/quadros.csv")
pc <- function(s) unlist(regmatches(s, gregexpr("[0-9]{4}:[0-9]+", s)))
caixa <- function(s) { up <- !grepl("[[:lower:]]", s); l <- tolower(s[up]); s[up] <- paste0(toupper(substr(l,1,1)), substring(l,2)); s }

prd[, desc := caixa(trimws(descri_item))]
cel <- prd[, .(g = cod_final[1], q = quadro[1], d = list(unique(desc))), by = .(ano, codigo)]
cel[, k := paste0(ano, ":", codigo)]
setkey(cel, k)
qd <- setNames(caixa(sub("\\.\\s*Ex\\.:.*$", "", sub("^\\s*(QUADRO|Quadro)\\s*[0-9]+\\s*[-–]\\s*", "", qua$Desc_Quadro))), paste0(qua$Ano, ":", qua$Quadro_H))
info_cel <- function(ks) lapply(ks[ks %in% cel$k], function(x) { r <- cel[x]; list(k = x, g = r$g, q = r$q, qd = unname(qd[paste0(r$ano, ":", r$q)]), d = r$d[[1]]) })

# REVISAR ainda abertos: alguma célula sem decisão posterior não-REVISAR
dec[, ord := .I]
L <- dec[, .(cel = pc(celulas)), by = .(id, tipo, ord)]
pos <- L[tipo != "REVISAR"]
rv <- L[tipo == "REVISAR"]
rv[, resolvida := mapply(function(c, o) any(pos$cel == c & pos$ord > o), cel, ord)]
abertos <- rv[, .(aberta = !all(resolvida)), by = id][aberta == TRUE, id]
itens <- list()
mk <- function(tipo, d) list(
  id = d$id, tipo = tipo, data = d$data, conf = d$confianca, onda = d$onda,
  celulas = info_cel(pc(d$celulas)), de = strsplit(d$de, ";")[[1]], para = strsplit(d$para, ";")[[1]],
  motivo = d$motivo_ia, humano = d$motivo_humano, evidencia = d$evidencia, regras = d$regras_ref)
for (i in which(dec$id %in% abertos & dec$tipo == "REVISAR" & !duplicated(dec$id))) itens[[length(itens)+1]] <- mk("revisar", dec[i])
for (i in which(dec$veredito == "adiada")) itens[[length(itens)+1]] <- mk("adiada", dec[i])
# nomes curtos dos grupos de alimentos (substitui a pendência base#q3)
ns <- fread("revisao_fila/nomes_sugeridos.csv", encoding = "UTF-8", colClasses = "character", sep = "|")
for (i in seq_len(nrow(ns))) {
  g <- grp[Cod_harmo == ns$cod[i]]
  if (!nrow(g)) next
  itens[[length(itens)+1]] <- list(id = paste0("nome#", g$Cod_harmo), tipo = "nome", grupo = g$Cod_harmo,
    atual = g$nome, n2 = g$nivel2, motivo = "Nome curto para o grupo", origem = "pendência base#q3",
    sug = list(acao = "renomear", nome = ns$nome[i], texto = "Rótulo curto que nomeia o conteúdo do grupo; nos residuais, o nível de cima entra no nome para o rótulo ficar legível sozinho."))
}
for (i in which(pen$status == "aberta" & pen$id != "base#q3")) {
  p <- pen[i]
  itens[[length(itens)+1]] <- list(id = p$id, tipo = "pendencia", data = p$data, motivo = p$descricao,
    celulas = info_cel(pc(p$celulas)), grupos = strsplit(p$grupos, ";")[[1]], origem = p$origem)
}
# PRs abertos não mergeados (fork do Tales): decisões e pendências que não estão na main
system("git fetch -q origin +pull/2/head:pr2 +pull/3/head:pr3")
gshow <- function(ref, path) { x <- system(sprintf("git show %s:%s", ref, path), intern = TRUE); fread(text = paste(x, collapse = "\n"), encoding = "UTF-8", colClasses = "character") }
PR <- list(list(n = 2, ref = "pr2", onda = "harmonizacao/ondas/2026-11-22_tales-claude_inspecao-geral/decisoes.csv"),
           list(n = 3, ref = "pr3", onda = NA))
for (pr in PR) {
  pp <- gshow(pr$ref, "harmonizacao/estado/pendencias.csv")[!id %in% pen$id & status == "aberta"]
  for (i in seq_len(nrow(pp))) {
    p <- pp[i]
    itens[[length(itens)+1]] <- list(id = p$id, tipo = "pendencia", data = p$data, motivo = sub("\\s*\\[humano: \\]\\s*$", "", p$descricao),
      celulas = info_cel(pc(p$celulas)), grupos = strsplit(p$grupos, ";")[[1]], origem = sprintf("PR #%d (não mergeado)", pr$n))
  }
  if (is.na(pr$onda)) next
  dd <- gshow(pr$ref, pr$onda)[tipo == "MOVER"]
  for (i in seq_len(nrow(dd))) {
    d <- dd[i]
    mv <- regmatches(d$movimentos, gregexpr("[0-9;:]+>[0-9]{5}", d$movimentos))[[1]]
    alvo <- unlist(lapply(mv, function(m) { p <- strsplit(m, ">")[[1]]; setNames(rep(p[2], length(pc(p[1]))), pc(p[1])) }))
    if (!length(alvo)) alvo <- setNames(rep(d$para, length(pc(d$celulas))), pc(d$celulas))
    hoje <- cel[names(alvo), g]
    falta <- names(alvo)[hoje != alvo]
    if (!length(falta)) next
    it <- mk("pr_mover", d)
    it$origem <- sprintf("PR #%d (não mergeado)", pr$n)
    it$movs <- lapply(falta, function(k) list(k = k, para = unname(alvo[k])))
    it$parcial <- length(falta) < length(alvo)
    itens[[length(itens)+1]] <- it
  }
}
for (cf in c("BAIXA", "MEDIA")) {
  a <- dec[tipo == "ATRIBUIR" & confianca == cf]
  a[, k := vapply(celulas, function(s) pc(s)[1], "")]
  a[, q := cel[a$k, q]]
  setorder(a, q, k)
  for (i in seq_len(nrow(a))) itens[[length(itens)+1]] <- c(mk(if (cf == "BAIXA") "atrib_baixa" else "atrib_media", a[i]), list(humano = ""))
}
# grupos: nome, caminho, amostra de 2017 e 2024
# todas as edições; até 40 descrições por ano (grupos de nome: todas)
# um bloco por código de produto (sinônimos juntos); todos os códigos, até 12 descrições cada
am <- prd[, .(d = list(head(sort(unique(desc)), 12)), nd = uniqueN(desc)), by = .(cod_final, ano, codigo)]
setorder(am, cod_final, ano, codigo)
anos_g <- c("1987", "1995", "2002", "2008", "2017", "2024")
nsug <- fread("revisao_fila/nomes_sugeridos.csv", sep = "|", colClasses = "character", encoding = "UTF-8")
G <- lapply(seq_len(nrow(grp)), function(i) {
  g <- grp[i]
  list(c = g$Cod_harmo, n = g$nome, nc = {x <- nsug$nome[match(g$Cod_harmo, nsug$cod)]; if (is.na(x)) NULL else x}, n1 = gsub("_", " ", g$nivel1), n2 = gsub("_", " ", g$nivel2),
       a = setNames(lapply(anos_g, function(y) {
         x <- am[cod_final == g$Cod_harmo & ano == y]
         lapply(seq_len(nrow(x)), function(j) list(c = x$codigo[j], d = as.list(x$d[[j]]), n = x$nd[j]))
       }), anos_g))
})
# itens já tratados em ondas (respostas aplicadas) saem da fila
res <- readLines("revisao_fila/resolvidos.txt", encoding = "UTF-8")
res <- res[!grepl("^#", res) & nzchar(res)]
itens <- Filter(function(x) !(x$id %in% res), itens)
# explicações em texto corrido (problema e proposta), escritas à mão para os itens de decisão
ex <- fread("revisao_fila/explicacoes.csv", sep = "|", quote = "", encoding = "UTF-8")
for (i in seq_along(itens)) {
  j <- match(itens[[i]]$id, ex$id)
  if (!is.na(j)) { itens[[i]]$pb <- ex$problema[j]; itens[[i]]$pr <- ex$proposta[j] }
}
cat("explicações casadas:", sum(ex$id %in% vapply(itens, `[[`, "", "id")), "de", nrow(ex), "\n")
meta <- list(gerado = format(Sys.time(), "%Y-%m-%d %H:%M"), commit = system("git log -1 --format=%h", intern = TRUE))
write_json(list(meta = meta, itens = itens), "revisao_fila/itens.json", auto_unbox = TRUE, null = "null")
write_json(G, "revisao_fila/grupos.json", auto_unbox = TRUE)
cat(length(itens), "itens;", table(vapply(itens, `[[`, "", "tipo")), "\n")
print(table(vapply(itens, `[[`, "", "tipo")))
