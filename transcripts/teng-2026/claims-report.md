I've written `claims/teng-2026.yaml`. The quote checker passes: 32 claims, 32 quotes, 55 statistical values, 0 problems. Nothing is committed.

**Text read**
- The version of record, from the open-access Europe PMC text (PMC13547380): main text, figure legends and Methods.
- The Supplementary Information PDF, as extracted text: the model, the recognition models, the task instructions and the legends of Figs. S1 to S11. Table S1 comes out partly garbled.
- No PDF of the main article was supplied and no page could be rendered, so no number comes from a figure.
- **Code was not read.** The paper's code is in the same OSF project as the data (`code/code_release_2026_June8.zip`), so it counts as one of the dataset's files. The header says so, and that the author may use it to settle the details left open.

**Claims**
- 32 claims, all with quotes. 18 record statistics, 18 have expected values, and all 32 have a criterion.
- They cover:
  - the participant counts;
  - Experiment 1: density error against a permutation baseline, the error ANOVA, the moment slopes and their order, the 2–3 cluster bias, the effect of sample size on cluster number, the Gaussian post hoc tests, the 3.03 clusters for a single Gaussian, low overlap;
  - Experiment 2: the replication, twin-trial consistency, the 54.1% figure;
  - Experiment 3: over-clustering, no effect of scale on cluster number or on normalized distance, numeric versus visual;
  - modelling: DEE best by AIC and pxp, the 11 CRP variants, r > 0 and β < 1, relative σ0 ≈ 1/3, simulated behaviour, parameter recovery;
  - Experiments 4–8: the 2–3 cluster recognition bias, accuracy rising with samples, the lure tests in Experiments 4 to 7, the recognition-model comparison, the Experiment 8 lure preference, experimental versus control trials, and the bias already in the first trial.
- When a test gives a 95% CI, the expected value is the CI midpoint with the half-width as tolerance. Where the paper gives a spread across participants (such as 79.0% ± 18.0%), that spread is the tolerance, as the protocol says. The checks on p-values settle two points: the Experiment 1 post hoc tests are Tukey-corrected, and the Experiment 2, 5, 6 and 7 t-tests are uncorrected.

**Details the paper leaves open, with the readings named**
- **Sphericity:** afex corrects by default but the paper prints integer degrees of freedom, so the ANOVAs are run uncorrected and with Greenhouse-Geisser correction.
- **Slopes:** fitted over both sample sizes together, or per sample size and averaged.
- **Earth mover distance:** the grid and the number of permutations aren't given; a standard choice is named. The shuffle can be within each sample-size condition or across all trials.
- **Overlap ratio:** not defined. Two readings are named (shared area over the smaller cluster's weight, or over unit-mass components). The 10% threshold for "almost non-overlapping" is my choice and is stated as such.
- **3.03 clusters for a single Gaussian:** from both sample sizes pooled, or from 70 samples only.
- **Experiment 2 non-twin pairs:** all pairs of that type, or randomly matched pairs.
- **Experiment 3:** which conditions "all conditions" covers, whether distribution is a factor in the ANOVA, and what "only the matched condition of Experiment 1" means (three readings).
- **Accuracy against sample size:** the number of samples or its log₂.
- **Lure-preference measures (Experiments 7 and 8):** lure minus Gaussian choice probability (2f − 1), or f − 0.5.
- **Recognition-model comparison:** AIC or BIC, and the optimizer.
- **pxp implementation:** SPM's spm_BMS or an equivalent, a standard choice.
- **Model claims:** the deposited fitted parameters, or a refit by the paper's procedure.
- **r > 0 and β < 1:** the paper reports no test, so the group median is used, with one-sample t-tests shown alongside.
- **DEE reproducing behaviour:** the paper gives no measure of agreement. The within-2-SEM rule is a threshold I set.
- **Parameter recovery:** whether "parameter pairs" means joint draws of all free parameters.
- **Fig. 5B bars:** read as trial positions, with n = 97 at the first trial as a check on that reading.

**Missing from the paper**
- The ΔAIC, pxp and Fig. 4C values exist only in figures, which I couldn't open, so those model claims have no expected numbers.
- The "prediction errors" in Fig. S6 are not defined, and are not judged.
