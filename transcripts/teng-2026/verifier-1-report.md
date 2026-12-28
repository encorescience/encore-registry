**A. Outcomes** (33 claims in `teng-2026.yaml`; the notebook marks none as blocked)

| claim | outcome | reason |
|---|---|---|
| methods-participants | reproduced | Cell 9 counts 21, 20, 18/18, 31, 33, 55, 67 and 216 participants. The Exp 2, 6, 7 and 8 exclusions can't be re-applied because the excluded people are not in the tables. Cell 9 finds no remaining Exp 2 participant beyond 3 SD (lowest z = −1.58). |
| exp1-density-error-below-permutation | reproduced | Cell 11: reduction 47.71% ± 5.49% (shuffled within sample size) and 47.83% ± 5.47% (over all trials); all 21 participants have p ≤ 0.0001. |
| fig1b-emd-decreases-with-samples | reproduced | Cell 13: F(1,20) = 83.21, F(3,60) = 15.13, interaction F = 0.89, p = 0.449. EMD is lower at 70 samples for 21 of 21 participants. |
| fig1c-moments-track-samples | reproduced | Cell 15: all three slopes are positive with p < 1e-10 under both readings. |
| fig1c-slopes-fall-with-moment-order | reproduced | Cell 17, reading (b): mean − SD = 0.302 (t = 6.30); SD − skew = 0.138 (t = 3.17, Tukey p = 0.0128). Both are inside tolerance. |
| exp1-mostly-two-or-three-clusters | reproduced | Cell 19: 79.00% ± 18.06% (2 or 3 clusters) and 2.02% ± 2.50% (1 cluster). |
| fig1d-more-clusters-with-more-samples | reproduced | Cell 21: F = 125.03, 12.11 and 6.21, all p < 0.001 and within tolerance. The `reported_k` variant gives exactly 124.31, 12.06 and 6.24. |
| fig1d-gaussian-overclustered-at-70 | reproduced | Cell 23: differences 0.357, 0.320 and 0.246; Tukey p = 0.0002, 0.0027 and 0.0258. All are within the CI tolerances. |
| exp1-gaussian-three-clusters | reproduced | Cell 25, reading (a): 3.038 ± 0.556. |
| exp1-four-clusters-underreported | reproduced | Cell 27: means are 2.585 at 10 samples and 3.217 at 70, both below 4. |
| fig1e-clusters-barely-overlap | reproduced | Cell 29: the median participant is at 8.8%, 5.2% and 8.1% under readings (a), (b) and the code's (c), all below the claims file's 10%. It fails at a 5% threshold, and the 70-sample median under (c) is 10.9%. |
| fig1g-exp2-replicates | reproduced | Cell 31: 82.2% of all trials and 72.5% of Gaussian trials have 2 or 3 clusters. The median overlap is below 10% only under reading (b) (6.2%); (a) gives 11.7% and the code's (c) gives 10.4%. The criterion accepts one reading. |
| exp2-twin-trials-more-consistent | reproduced | Cell 33, reading (a): 0.0295 (t = 2.27, p = 0.035) and 0.0872 (t = 5.21). Both are within tolerance. |
| exp2-same-number-54-percent | reproduced | Cell 35: 54.20% ± 10.70%. |
| fig2b-numeric-overclustering | reproduced | Cell 37: all 6 and all 12 tests are above the true number with p < 0.001. Sample-size F = 118.39 under readings (c)/(d) and 120.12 under the code's design (e), with 70 > 10. |
| fig2b-no-scale-effect-on-cluster-number | reproduced | Cell 39: group p = 0.80 under (c)/(d) and 0.831 under (e). |
| fig2c-distance-scales-with-distribution | reproduced | Cell 41: group p = 0.776, 0.991 and 0.808 (the last with F(1,33) = 0.060, matching the paper). Raw distances are 104 vs 532. |
| exp3-numeric-more-clusters-than-visual | reproduced | Cell 43, reading (a): F(1,55) = 4.956, p = 0.030; numeric 3.59 vs visual 3.04. |
| fig3d-dee-best-model | reproduced | Cell 47, on the deposited fits: DEE has the lowest mean ΔAIC among the three models and the highest pxp in Exp 1, Exp 2, Exp 3 pooled and each Exp 3 group. This holds for pxp over both 3 and 13 models. |
| figs6-crp-variants-not-better | not_reproduced | Cell 49: in Exp 3, Distorted Only has a lower mean ΔAIC than DEE (7.80 vs 8.55). Distorted Only is also significantly better than the CRP at p < 0.05 in all three experiments (Exp 2 p = 0.040). Both parts of the criterion therefore fail. |
| fig3c-expansion-decays-weights-distorted | reproduced | Cell 51: median r is 1.0 to 1.9 and median β is 0.61 to 0.88 in every set. All one-sample t-tests have p < 0.05. |
| fig3c-relative-prior-width-one-third | partially_reproduced | Cell 53: only Exp 3 1x (median 0.311) is inside 0.333 ± 0.033. Exp 1 is 0.228, Exp 2 0.223 (mean 0.260) and Exp 3 5x 0.191 (mean 0.247). |
| fig3efg-dee-reproduces-behavior | not_reproduced | Cell 55: 20 of 34 comparisons (58.8%) are within 2 SEM, against the 80% required. Simulated SD and skew slopes are about 0.17 to 0.29 too high in Exp 1. Correlation signs (7 of 7) and the sample-size direction do match. |
| figs7-parameter-recovery | reproduced | Cell 57, on the deposited refits: r = 0.759 ± 0.176, slope 0.983 ± 0.226, intercept 0.491 ± 0.746. |
| fig4b-recognition-bias-two-three | reproduced | Cell 59: p < 1e-5 in all four experiments; the 2-or-3 share is 0.58 to 0.65. |
| figs8a-accuracy-rises-with-samples | reproduced | Cell 61: only the log2 N readings give p < 0.002 in all four experiments (Exp 6 p = 0.0015 / 0.0014). Linear N gives 0.0029 and the code's logit gives 0.0028 in Exp 6. |
| exp7-lures-chosen-over-gaussian | reproduced | Cell 63: 2f − 1 = 0.205 (p = 0.0018) and 0.201 (p = 0.0024), both within tolerance. |
| exp5-exp6-lures-chosen-over-gaussian | reproduced | Cell 65: Exp 5 0.094, t(32) = 3.42; Exp 6 0.096, t(54) = 2.50. Both match the paper. |
| exp4-bimodal-lure-not-significant | reproduced | Cell 67: +0.047, p = 0.27. |
| fig4c-dee-explains-recognition | reproduced | Cell 69: DEE has the lowest summed and mean AIC and BIC in all four experiments. Its simulated 2-or-3 share is above its 1-or-4 share in all four. Support in Exp 5 is thin (point 10). |
| fig5-exp8-prefers-dee-lure | reproduced | Cell 71: f = 0.644, t(215) = 8.71; 2f − 1 = 0.287, CI [0.222, 0.352], d = 0.593. |
| exp8-experimental-above-control | reproduced | Cell 73, reading (a): 0.0949, t(215) = 5.03, CI [0.058, 0.132]. |
| fig5b-bias-from-first-trial | reproduced | Cell 75: the lure share is above 0.5 at all 13 positions (0.670 at position 1). The counts per position equal the legend's n and sum to 1296. |

In total: 30 reproduced, 1 partially reproduced, 2 not reproduced, 0 blocked.

**B. Problems**

1. [affects a conclusion] Cell 49, figs6. The not_reproduced outcome turns on Exp 3, where Distorted Only beats DEE by 0.76 AIC (Wilcoxon p = 0.60), and on Distorted Only reaching significance in Exp 2 (p = 0.040). At the code's p < 0.01 colouring, Distorted Only is not significant in Exp 2, but the Exp 3 mean-AIC failure remains either way. Cell 47 confirms Distorted Only is also lowest for the Exp 3 5x group.
2. [affects a conclusion] Cell 55, fig3efg. The outcome rests on the claims file's own 2 SEM / 80% rule, which uses only the human SEM and ignores sampling error in the simulated mean. The sd/skew slope gap is large enough that the outcome would not change, but the rule is not the paper's.
3. [affects a conclusion] Cell 53, fig3c-relative. The cell assumes Exp 1/2 σ0 is in screen-height units, but cites code only for the Exp 3 normalisation (×5.52). If Exp 1/2 were also fitted on normalised samples, the outcome would change.
   - The Exp 2 refit range in Cell 57 (σ0 from 0.018 to 0.081) fits screen heights, but no cell shows the code's Exp 1/2 normalisation.
   - Claims-file issue (reported, not corrected): a ±10% tolerance on the paper's "roughly one-third" is the reader's choice. The values 0.19 to 0.31 might count as "roughly" for the authors.
4. [does not affect a conclusion] Cell 51. The notebook says r = `alpha2` = raw `log_alpha[1]` and is unconstrained, which contradicts the claims file's statement that r is positive by construction (log space, Table S1). Either the claims file misreads Table S1 or the code differs. All fitted r are positive (minimum 0.046), so the outcome is unaffected.
5. [does not affect a conclusion] Cell 41, fig2c. The paper says the excluded participant "reported only one cluster in all trials of the 10-sample condition". The data show no such participant: P13 reported 2 clusters on 3 of 12 such trials. P13 drops out only through an empty Gaussian-at-10 cell under readings (c) and (e). Every reading gives p > 0.7.
6. [does not affect a conclusion] Cells 3 and 6, methods-participants. Exp 4 to 7 lack 134, 148, 59 and 43 trials against the design, and the paper states no trial exclusion. The notebook does not investigate why (the maximum RT of 4.95 s suggests timed-out trials were removed). Trial counts per participant are reported, as the criterion asks.
7. [does not affect a conclusion] Cells 29 and 31, fig1e and fig1g. Both pass only on the claims file's 10% threshold. fig1g passes only under detail E reading (b); the code's own measure, which Fig. S3C plots, gives 10.4%.
8. [does not affect a conclusion] Cell 61, figs8a. Exp 6 clears p < 0.002 only under log2 N (0.0015). The code's own logistic reading gives 0.0028, so the paper's "all p < 0.002" is not matched by its own method on the deposited trials.
9. [does not affect a conclusion] The model claims (fig3d, figs6, both fig3c, fig3efg, figs7, fig4c) use only detail F reading (a): the deposited fits and refits. The refit reading (b) was not run, for GPU reasons the notebook states. These outcomes check consistency with the authors' outputs, not an independent fit.
10. [does not affect a conclusion] Cell 69, fig4c. Exp 5 support is weak: DEE is best for 14 of 33 participants by AIC and 7 of 33 by BIC, pxp is 0.64, and summed BIC is 33045 for DEE against 33052 for MLE.
11. [does not affect a conclusion] Cell 23. Cohen's d differs from the paper (1.18 vs 0.74) while t, CI and p match, so the paper uses a different denominator.
12. Helper checks, all passed on synthetic data:
    - `rm_anova` matches statsmodels AnovaRM in a repeated-measures design.
    - Its between-subjects effect matches a one-way ANOVA with unequal groups, and its interaction matches a one-way ANOVA on the within-subject differences.
    - `mixture_moments`, `emd_from_cdfs` (against `scipy.stats.wasserstein_distance`), `overlap_adjacent`, `overlap_code` and `tukey_pairs` all agree with independent calculations.

**C. Not checked**

- **Code zip contents:** I couldn't read the code zip. That leaves unverified the choices the notebook attributes to the code: the 5 shuffles, the Tukey families, r as raw `log_alpha[1]`, the σ0 units and normalisation for Exp 1/2, the trial order of the simulations, and the Exp 3 ANOVA design (e). Printing the cited code lines in the notebook would settle these.
- **OSF archive:** the API call returned a non-JSON response, apparently blocked from this sandbox, so I couldn't confirm the file list. No claim is blocked, so step 4 does not apply.
- **Exp 2 trial alignment (fig3efg):** whether simulated reports line up with the right repeat within each twin pair. A per-trial residual check of simulated minus sample mean would show it.
- **Figure S6 per Exp 3 group:** a Cell 49 table per scale group with Wilcoxon p values would settle whether the Exp 3 failure in figs6 holds per group.
- **Missing trials in Exp 4 to 7:** a tabulation of why trials are missing (RT or response fields) would test whether they were dropped for timing out.
