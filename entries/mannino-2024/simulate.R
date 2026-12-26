# The simulation exercise of Mannino et al. (2024), Methods, Simulation exercise.
#
#   Rscript simulate.R <outdir> <cores> <n datasets> <seeds of the equal design> <seeds of the unequal design>
#
# True means and variances, group sizes and models: Methods, Simulation exercise, paragraphs 2 to 4. rnegbin()
# draws a negative binomial with variance mu + mu^2/theta, so theta = mu^2 / (variance - mu).
# U1: 25 females and 75 males per treatment (Methods). U2: 25 and 50 (Figure 8 and S3.2 legends).
# D1 is the first dataset drawn under a seed, D2 all of them. U2 uses the seed plus 1 (docs/protocol.md).
#
# Every model here is saturated in its groups with one dispersion, so its maximum-likelihood group means are the
# observed group means, the dispersion is a one-dimensional maximum, and var(log mean) = (1/mean + 1/theta) / n.
# `closed` uses this for the many datasets; `glmmTMB_fit` is the paper's software, run on the first datasets of
# each seed, and the largest difference between the two is written out.
suppressWarnings(suppressPackageStartupMessages({ library(glmmTMB); library(emmeans); library(MASS); library(parallel) }))
a <- commandArgs(TRUE); out <- a[1]; cores <- as.integer(a[2]); nsim <- as.integer(a[3])
seeds <- lapply(a[4:5], function(s) as.numeric(strsplit(s, ",")[[1]]))
int32 <- function(s) as.integer(ifelse(s >= 2^31, s - 2^32, s))    # a CRC32 as R's signed integer seed
G <- data.frame(sex = c("F", "F", "M", "M"), trt = c("C", "T", "C", "T"), mu = c(615, 645, 665, 670), v = c(3137, 3419, 3613, 3663))
G$theta <- G$mu^2 / (G$v - G$mu)
SIZES <- list(equal = c(50, 50, 50, 50), U1 = c(25, 25, 75, 75), U2 = c(25, 25, 50, 50))

closed <- function(y, g) {
  m <- tapply(y, g, mean); n <- tabulate(g)
  th <- exp(optimize(function(l) sum(dnbinom(y, mu = m[g], size = exp(l), log = TRUE)), c(0, 16), maximum = TRUE, tol = 1e-7)$maximum)
  list(m = as.numeric(m), se = as.numeric(sqrt((1 / m + 1 / th) / n)), theta = th)
}
glmmTMB_fit <- function(y, g) {
  d <- data.frame(y = y, g = factor(g)); f <- suppressWarnings(glmmTMB(y ~ g, data = d, family = nbinom2()))
  e <- as.data.frame(emmeans(f, ~ g)); list(m = exp(e$emmean), se = e$SE, theta = sigma(f))
}
z <- function(f, i, j) (log(f$m[i]) - log(f$m[j])) / sqrt(f$se[i]^2 + f$se[j]^2)
p1 <- function(z) 2 * pnorm(-abs(z)); p4 <- function(z) ptukey(abs(z) * sqrt(2), 4, Inf, lower.tail = FALSE)
inside <- function(f, i, mu) abs(log(mu) - log(f$m[i])) <= qnorm(.975) * f$se[i]
score <- function(I, M) {
  zs <- z(I, 1, 3); zt <- z(I, 2, 1); k <- c(1, 2, 1, 2)     # the mixed model's group of each of the four
  c(p_sex_T1 = p1(zs), p_trt_T1 = p1(zt), p_sex_T2 = p4(zs), p_trt_T2 = p4(zt), sex_right = zs < 0, trt_right = zt > 0,
    setNames(inside(I, 1:4, G$mu), paste0("in_", G$sex, G$trt)), p_mixed = p1(z(M, 2, 1)),
    setNames(inside(M, k, G$mu), paste0("mixed_in_", G$sex, G$trt)),
    B1_int = 100 * mean(abs(I$m - G$mu) / G$mu), B2_int = mean(abs(I$m - G$mu)),
    B1_mix_C = 100 * mean(abs(M$m[1] - G$mu[c(1, 3)]) / G$mu[c(1, 3)]), B1_mix_T = 100 * mean(abs(M$m[2] - G$mu[c(2, 4)]) / G$mu[c(2, 4)]),
    B2_mix_C = mean(abs(M$m[1] - G$mu[c(1, 3)])), B2_mix_T = mean(abs(M$m[2] - G$mu[c(2, 4)])),
    setNames(I$m, paste0("mean_", G$sex, G$trt)), mean_mix_C = M$m[1], mean_mix_T = M$m[2])
}
run <- function(design, seed) {
  n <- SIZES[[design]]; g <- rep(1:4, n); tr <- c(1, 2, 1, 2)[g]
  set.seed(int32(seed + (design == "U2")))
  Y <- replicate(nsim, unlist(lapply(1:4, function(i) rnegbin(n[i], mu = G$mu[i], theta = G$theta[i]))))
  gap <- 0; first <- NULL
  for (i in 1:3) {
    s1 <- score(closed(Y[, i], g), closed(Y[, i], tr)); s2 <- score(glmmTMB_fit(Y[, i], g), glmmTMB_fit(Y[, i], tr))
    gap <- max(gap, abs(s1 - s2)); if (i == 1) first <- s2
  }
  S <- t(apply(Y, 2, function(y) score(closed(y, g), closed(y, tr))))
  id <- data.frame(design = design, seed = seed, n = sum(n), gap = gap)
  list(D1 = cbind(id, t(first)), all = cbind(id, S))
}
J <- rbind(data.frame(design = "equal", seed = seeds[[1]]), expand.grid(design = c("U1", "U2"), seed = seeds[[2]], stringsAsFactors = FALSE))
R <- mcmapply(run, J$design, J$seed, SIMPLIFY = FALSE, mc.cores = cores, mc.preschedule = FALSE)
write.csv(G, file.path(out, "sim_truth.csv"), row.names = FALSE)
write.csv(do.call(rbind, lapply(R, `[[`, "D1")), file.path(out, "sim_D1.csv"), row.names = FALSE)
write.csv(do.call(rbind, lapply(R, `[[`, "all")), file.path(out, "sim_D2.csv"), row.names = FALSE)
