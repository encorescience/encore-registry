# The Cox models of the notebook fitted with the paper's own software, the R package coxme.
#   Rscript coxme_fits.R <fish.csv> <output directory>
# fish.csv is the table guppy_lifespan.load returns. Writes fits.csv (one row per model and fixed effect) and
# ph.csv (tests of proportional hazards), and zph_on_coxme.csv (how cox.zph ends when given a coxme fit).
#
# sparse: coxme's default, c(50, .02), treats the individual term as sparse, leaving out off-diagonal terms of the
# information matrix, but only when that term comes first in the formula. "full" turns it off.
suppressMessages(library(coxme))
args <- commandArgs(TRUE)
fish <- read.csv(args[1])
fish$dead <- 1
fish$ordered_selection <- factor(fish$selection, ordered = TRUE)
fish$ordered_sex <- factor(fish$sex, ordered = TRUE)

random <- c("(a)" = "(1 | replicate) + (1 | line) + (1 | ID)",
            "(a), individual first" = "(1 | ID) + (1 | replicate) + (1 | line)",
            "(b)" = "(1 | line)",
            "(c)" = "(1 | replicate) + (1 | line)")
sparse <- list(default = c(50, 0.02), full = c(1000, 0.0001))
model <- function(fixed, reading, time, setting) {
  coxme(as.formula(paste0("Surv(", time, ", dead) ~ ", fixed, " + ", random[[reading]])), fish,
        sparse = sparse[[setting]])
}
grid <- expand.grid(setting = names(sparse), reading = names(random), time = c("lifespan", "week"),
                    fixed = c("selection + sex", "selection * sex", "ordered_selection + ordered_sex"),
                    stringsAsFactors = FALSE)
fits <- do.call(rbind, lapply(seq_len(nrow(grid)), function(i) {
  g <- grid[i, ]
  m <- model(g$fixed, g$reading, g$time, g$setting)
  b <- fixef(m)
  se <- sqrt(diag(as.matrix(vcov(m))))
  v <- sapply(VarCorr(m), function(x) x[[1]])
  data.frame(fixed = g$fixed, reading = g$reading, time = g$time, sparse_setting = g$setting, term = names(b), coef = b,
             se = se, z = b / se, p = 2 * pnorm(-abs(b / se)), var_line = v["line"], var_replicate = v["replicate"],
             var_individual = v["ID"], row.names = NULL)
}))
write.csv(fits, file.path(args[2], "fits.csv"), row.names = FALSE)

# Scaled Schoenfeld residuals (survival::cox.zph), against three functions of time. cox.zph crashes on a coxme fit
# with these versions (shown at the end), so the models here have no random effects, and one of them is stratified by
# replicate.
models <- list("no random effects" = coxph(Surv(lifespan, dead) ~ selection + sex, fish),
               "stratified by replicate" = coxph(Surv(lifespan, dead) ~ selection + sex + strata(replicate), fish))
ph <- do.call(rbind, lapply(names(models), function(name) do.call(rbind, lapply(c("km", "rank", "identity"), function(tr) {
  t <- cox.zph(models[[name]], transform = tr)$table
  data.frame(model = name, time_scale = tr, term = rownames(t), chisq = t[, "chisq"], df = t[, "df"], p = t[, "p"],
             row.names = NULL)
}))))
write.csv(ph, file.path(args[2], "ph.csv"), row.names = FALSE)

# cox.zph on the coxme fits of readings (a), (b) and (c). The crash ends the whole R process, where tryCatch cannot
# reach it, so each call has a process of its own, and its exit status and first error line are kept.
attempts <- do.call(rbind, lapply(c("(a)", "(b)", "(c)"), function(reading) {
  code <- sprintf("library(coxme); fish <- read.csv('%s'); fish$dead <- 1; print(cox.zph(coxme(Surv(lifespan, dead) ~ selection + sex + %s, fish)))",
                  args[1], random[[reading]])
  out <- suppressWarnings(system2(file.path(R.home("bin"), "Rscript"), c("-e", shQuote(code)), stdout = TRUE, stderr = TRUE))
  status <- attr(out, "status")
  data.frame(reading = reading, exit_status = if (is.null(status)) 0 else status,
             message = c(trimws(grep("caught|Error", out, value = TRUE)), "")[1])
}))
write.csv(attempts, file.path(args[2], "zph_on_coxme.csv"), row.names = FALSE)
cat(R.version.string, "| coxme", as.character(packageVersion("coxme")), "| survival",
    as.character(packageVersion("survival")), "\n")
