# The mixed models of Mannino et al. (2024), in the paper's own software (glmmTMB, emmeans).
#
#   Rscript models.R hourly <csv> <outdir> <cores>    hourly percentages and bout lengths
#   Rscript models.R daily  <csv> <outdir> <cores>    minutes per day
#
# Where the choices come from (claims/mannino-2024.yaml, opening comment, unless said otherwise):
# - formulas, families, nesting: Methods, Statistical analyses, paragraphs 1 and 2.
# - K1, K2 (the spline), Z1, Z2 (percentages of 0 or 1), N1, N2 (negative-binomial form), A1, A2 (the
#   family of Tukey's adjustment): the readings the claims file names; all are fitted.
# - Zdep: the percentages as the authors deposited them for modelling (the "dec" columns), in which they had
#   already replaced 0 by 0.001 and 1 by 0.9999. These hold no 0 or 1, so the reading Z does not apply to them.
# - no4: a variant for total sleep bout lengths without cohort 4, whose values are out of scale (see the notebook).
# - re = "animal": a variant with random intercepts for animals and none for cohorts, to see how far the p-values
#   of the sex contrasts depend on the cohort term. Every cohort is of one sex.
# - sumround, roundsum: minutes per day as the sum of the deposited whole minutes per hour (the column made for a
#   count model), or as the rounded sum of the unrounded minutes.
# - bouts0: a variant that keeps the hours without a bout (stored as length 0), which the claims file leaves out.
# - REML off, link functions and optimiser: glmmTMB's defaults (standard choices).
suppressWarnings(suppressPackageStartupMessages({
  library(glmmTMB); library(emmeans); library(splines); library(parallel)
}))
emm_options(msg.interaction = FALSE, msg.nesting = FALSE)
a <- commandArgs(TRUE); what <- a[1]; csv <- a[2]; out <- a[3]; cores <- as.integer(a[4])

d <- read.csv(csv, check.names = FALSE)
d$animal <- factor(d$animal_ID); d$cohort <- factor(d$Cohort)
d$sex <- factor(d$Sex, levels = c("M", "F")); d$day <- factor(d$Timepoint, levels = c("A", "B"))
COLS <- list(
  total = c("percent_sleep", "percent_sleepdec", "mean_bout_round", "total_min"),
  NREM  = c("nREM_percent_sleep", "nREM_percent_sleepdec", "nREM_mean_bout_round", "nREM_total_min"),
  REM   = c("REM_percent_sleep", "REM_percent_sleepdec", "REM_mean_bout_round", "REM_total_min"),
  WAKE  = c("WAKE_percent", "WAKE_percent_dec", "WAKE_mean_bout_round", "WAKE_total_min"))

spline_term <- function(x, K, knots) {        # numeric knots, so that predictions use the fitted basis
  k <- if (K == "K1") knots else knots - 3L   # K1: that many interior knots; K2: df = 3 or 5
  b <- c(0, 23)
  if (k == 0L) return("bs(ZT, Boundary.knots = c(0, 23))")
  q <- quantile(x, seq_len(k) / (k + 1), names = FALSE)   # where bs(df = ) puts them
  sprintf("bs(ZT, knots = c(%s), Boundary.knots = c(0, 23))", paste(format(q, digits = 10), collapse = ", "))
}

report <- function(m, tag, hourly, warn) {
  spec <- if (hourly) list(ZT = 0:23) else list()
  by <- function(v) if (hourly) c(v, "ZT") else v
  f <- function(rhs) emmeans(m, as.formula(rhs), at = spec)
  one <- f(if (hourly) "~ sex | day * ZT" else "~ sex | day")
  dfr <- function(x) { x <- as.data.frame(x); if (is.null(x$ZT)) x$ZT <- NA; x }
  s1 <- dfr(contrast(one, "revpairwise"))                       # F - M within a day (and ZT), A1
  e1 <- dfr(eff_size(one, sigma = sigma(m), edf = Inf))         # E1: emmeans' eff_size, M - F
  dy <- dfr(contrast(f(if (hourly) "~ day | sex * ZT" else "~ day | sex"), "revpairwise"))
  four <- f(if (hourly) "~ sex * day | ZT" else "~ sex * day")
  s4 <- dfr(contrast(four, "pairwise", adjust = "tukey"))       # A2: the four sex by day means
  key <- function(x) as.character(x$contrast)
  pick <- function(x, p, q) x[key(x) %in% c(paste(p, "-", q), paste(q, "-", p)), ]
  sa <- pick(s4, "M A", "F A"); sb <- pick(s4, "M B", "F B")
  s4p <- rbind(data.frame(day = "A", ZT = sa$ZT, pA2 = sa$p.value), data.frame(day = "B", ZT = sb$ZT, pA2 = sb$p.value))
  da <- pick(s4, "M A", "M B"); db <- pick(s4, "F A", "F B")
  d4p <- rbind(data.frame(sex = "M", ZT = da$ZT, pA2 = da$p.value), data.frame(sex = "F", ZT = db$ZT, pA2 = db$p.value))
  sex <- data.frame(day = s1$day, ZT = s1$ZT, est = s1$estimate, se = s1$SE, pA1 = s1$p.value)
  sex <- merge(sex, s4p, by = c("day", "ZT"))
  sex <- merge(sex, data.frame(day = e1$day, ZT = e1$ZT, dE1 = -e1$effect.size), by = c("day", "ZT"))
  days <- merge(data.frame(sex = dy$sex, ZT = dy$ZT, est = dy$estimate, se = dy$SE, pA1 = dy$p.value), d4p, by = c("sex", "ZT"))
  # emmeans against glmmTMB's own population-level prediction
  g <- as.data.frame(four); g$cohort <- NA; g$animal <- NA
  gap <- max(abs(predict(m, g, re.form = NA) - g$emmean))
  resp <- as.data.frame(summary(four, type = "response"))
  means <- data.frame(sex = resp$sex, day = resp$day, ZT = if (hourly) resp$ZT else NA, mean = resp$response,
                      lo = resp$asymp.LCL, hi = resp$asymp.UCL)
  re <- as.data.frame(ranef(m)); re <- re[re$grpvar == "cohort", ]
  co <- if (nrow(re)) data.frame(cohort = as.character(re$grp), mode = re$condval, sd = re$condsd)
  cf <- summary(m)$coefficients$cond["sexF:dayB", ]
  vc <- VarCorr(m)$cond
  fit <- data.frame(n = nobs(m), beta = cf[1], se = cf[2], p = cf[4], sigma = sigma(m), logLik = as.numeric(logLik(m)),
                    AIC = AIC(m), conv = m$fit$convergence, pdHess = isTRUE(m$sdr$pdHess), gap = gap,
                    sd_cohort = if (nrow(re)) sqrt(vc[["cohort"]][1]) else NA,
                    sd_animal = sqrt(vc[[if (nrow(re)) "animal:cohort" else "animal"]][1]),
                    warnings = paste(warn, collapse = " | "))
  lapply(list(fit = fit, sex = sex, days = days, means = means, cohorts = co), function(x) if (!is.null(x)) cbind(tag, x, row.names = NULL))
}

fit_one <- function(j) {
  cols <- COLS[[j$state]]; x <- d
  if (j$measure == "percent") {
    x$y <- if (j$zeros == "Zdep") x[[cols[2]]] else x[[cols[1]]] / 100
    if (j$zeros == "Z1") x$y <- (x$y * (nrow(x) - 1) + 0.5) / nrow(x)
    if (j$zeros == "Z2") x <- x[x$y > 0 & x$y < 1, ]
    fam <- beta_family(); sp <- spline_term(x$ZT, j$K, 3L)
  } else if (j$measure == "bout") {
    x$y <- x[[cols[3]]]; if (j$zeros != "bouts0") x <- x[x$y > 0, ]
    if (j$zeros == "no4") x <- droplevels(x[x$cohort != "4", ])
    fam <- if (j$N == "N1") nbinom2() else nbinom1(); sp <- spline_term(x$ZT, j$K, 5L)
  } else {
    v <- if (j$zeros == "sumround") x[[paste0(cols[4], "_round")]] else x[[cols[4]]]
    x <- aggregate(list(y = v), x[c("cohort", "animal", "sex", "day")], sum); x$y <- round(x$y)
    fam <- if (j$N == "N1") nbinom2() else nbinom1()
  }
  hourly <- j$measure != "minutes"
  form <- as.formula(paste("y ~ sex * day", if (hourly) paste("*", sp), if (j$re == "nested") "+ (1 | cohort/animal)" else "+ (1 | animal)"))
  warn <- character()
  m <- withCallingHandlers(do.call(glmmTMB, list(form, data = x, family = fam)),
                           warning = function(w) { warn <<- c(warn, conditionMessage(w)); invokeRestart("muffleWarning") })
  tag <- data.frame(measure = j$measure, state = j$state, K = j$K, N = j$N, zeros = j$zeros, re = j$re)
  report(m, tag, hourly, warn)
}

S <- names(COLS)
jobs <- if (what == "hourly") rbind(
    expand.grid(state = S, K = c("K1", "K2"), N = "", zeros = c("Zdep", "Z1", "Z2"), measure = "percent", stringsAsFactors = FALSE),
    expand.grid(state = S, K = c("K1", "K2"), N = c("N1", "N2"), zeros = c("drop0", "bouts0"), measure = "bout", stringsAsFactors = FALSE)
  ) else expand.grid(state = S, K = "", N = c("N1", "N2"), zeros = c("roundsum", "sumround"), measure = "minutes", stringsAsFactors = FALSE)
# The random part: the paper's, and as a variant animals without cohorts.
# The two variants are fitted for the readings that match the paper's Table 1 (K2, N2), to save time.
v <- jobs$K != "K1" & jobs$N != "N1" & jobs$zeros %in% c("Zdep", "drop0", "bouts0", "sumround")
jobs <- rbind(cbind(jobs, re = "nested"), cbind(jobs[v, ], re = "animal"))
jobs <- jobs[!(jobs$state == "WAKE" & jobs$zeros == "bouts0"), ]          # WAKE has no hour without a bout
jobs <- jobs[!(jobs$zeros == "bouts0" & (jobs$K == "K1" | jobs$N == "N1")), ]
if (what == "hourly") jobs <- rbind(jobs, data.frame(state = "total", K = "K2", N = "N2", zeros = "no4", measure = "bout", re = "nested"))
if (length(a) > 4) jobs <- jobs[eval(parse(text = a[5]), jobs), ]          # a subset, while developing
res <- mclapply(split(jobs, seq_len(nrow(jobs))), fit_one, mc.cores = cores, mc.preschedule = FALSE)
bad <- vapply(res, inherits, TRUE, "try-error"); if (any(bad)) stop(res[bad][[1]])
for (t in c("fit", "sex", "days", "means", "cohorts"))
  write.csv(do.call(rbind, lapply(res, `[[`, t)), file.path(out, paste0(what, "_", t, ".csv")), row.names = FALSE)
