# The power analysis printed in Supplementary Information S1 of Mannino et al. (2024), with BetaPASS 1.1-2.
#
#   Rscript power.R <outdir> <cores> <library holding BetaPASS> <seeds>
#
# The calls to betapower() are the script's, with its means, standard deviations, grid, trials and link; only the
# seed varies (1 is the script's own).
a <- commandArgs(TRUE); out <- a[1]; cores <- as.integer(a[2]); library(BetaPASS, lib.loc = a[3])
int32 <- function(s) as.integer(ifelse(s >= 2^31, s - 2^32, s))
seeds <- as.numeric(strsplit(a[4], ",")[[1]])
P <- list(NREM = c(0.536, 0.1, .51), REM = c(0.064, 0.007, .061), WAKE = c(0.401, 0.08, .382))
pbapply::pboptions(type = "none")
one <- function(state, seed, ss) {
  q <- P[[state]]
  r <- betapower(mu0 = q[1], sd0 = q[2], mu1.start = q[3], mu1.end = NULL, mu1.by = NULL, ss.start = ss, ss.end = ss + 10,
                 ss.by = 10, sd1 = q[2], equal.precision = TRUE, sig.level = 0.05, trials = 100, seed = int32(seed), link.type = c("logit"))
  m <- as.data.frame(r[[1]]); data.frame(state = state, seed = seed, n = m[["sample size"]], power = m[["beta regression(logit)"]])
}
# betapower() starts each sample size from the same seed, so the grid of 10 to 300 can be run in pairs of sizes.
J <- expand.grid(state = names(P), seed = seeds, ss = seq(290, 10, by = -20), stringsAsFactors = FALSE)
R <- parallel::mcmapply(one, J$state, J$seed, J$ss, SIMPLIFY = FALSE, mc.cores = cores, mc.preschedule = FALSE)
write.csv(do.call(rbind, R), file.path(out, "power.csv"), row.names = FALSE)
