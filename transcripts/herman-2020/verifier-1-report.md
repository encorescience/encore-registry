**A. Outcomes** (25 claims in `herman-2020.yaml`)

| claim | outcome | reason |
|---|---|---|
| fig1d-cue-contra-hit-rate-falls | reproduced | Under the `phase_swapped` reading (cell 14), the hit rate falls in 13 of 13 sessions and significantly in 12 (the criterion needs ≥12). Session 10 has p=0.043. The smallest significant χ² is 7.15, against the paper's ">9.5". |
| fig1e-cue-contra-false-alarms-rise | reproduced | The false-alarm rate rises in 11 of 13 sessions, with a mean change of +0.095 (cell 16). |
| fig1f-cue-ipsi-hit-rate-rises | reproduced | Exactly 5 sessions show a significant rise, the smallest χ² is 8.17 and the mean change is +0.12 (cell 18). |
| fig1g-cue-ipsi-false-alarms-unchanged | reproduced | 1 of 13 sessions is significant. Mean absolute change is 0.058 for cue-ipsi against 0.098 for cue-contra (cell 20). |
| methods-behavior-stable-within-phase | blocked (data_missing) | The deposit has counts per phase only, not per half-phase. I confirmed this from the Dryad file list (53 files). |
| methods-unit-counts | partially_reproduced | 196+85 = 281 MSNs, which matches. The continuously isolated counts (141 and 53) cannot be tested: no file labels them (cell 22). |
| fig2abcd-example-same-side | partially_reproduced | 8 of 9 stated epoch results match. In the during phase, epoch 2's deposited CI [0.397, 0.498] excludes 0.5, but the paper says it is not significant (cell 24). |
| fig2efgh-example-opposite-side | partially_reproduced | All 5 before-epochs are cue-ipsi. In the during phase only epochs 2 and 5 are significant: epoch 3's CI upper bound is 0.5003. The across-epoch ROC area is not deposited (cell 26). |
| fig3s1-no-epoch-dependence | partially_reproduced | The prevalence logistic regression on the independent subpopulations has no epoch term with p<0.05 (smallest p 0.158 under reading a, 0.18 under b; cell 28). The continuously isolated ANOVA and logistic regressions cannot be run. |
| fig3ab-same-side-redistribution | blocked (data_missing) | No continuously isolated data are deposited. The archive's figure3 files are the independent subpopulations (paper Figure 4). |
| fig3s2-opposite-side-preferences | blocked (data_missing) | Same as fig3ab. |
| fig3cd-redistribution-not-shift | blocked (data_missing) | Same as fig3ab. |
| fig4-independent-proportions | reproduced | All 8 of 8 percentages are within tolerance (e.g. 24.49→9.74 and 15.10→24.71). These use the deposited significance codes (cell 30). |
| fig4-logistic-same-side | reproduced | Reading (b) gives the state term tStat −3.2336 (p=0.0012), the interaction 4.2445 and epoch 0.3151 (p=0.75), with χ² against the constant model 109.46. These match the paper's printed values (cell 32). |
| fig4-logistic-opposite-side | reproduced | Reading (b) reproduces the paper's printed statistics exactly (0.5689, −1.1691, −1.3342, χ² 9.24) and no term has p<0.05. Reading (a) gives a cue×state interaction with p=0.013, but (b) is evidently the paper's model (cell 34). |
| fig4i-same-side-skew-and-mean | not_reproduced | All four values are within tolerance and the mean intervals separate. The skewness intervals overlap, though narrowly: [−0.091, 0.326] against [−0.498, −0.091], and they overlap under all 5 seeds. The paper's non-overlap test (Methods ¶9, percentile intervals) therefore fails, and that also rules out "partially" (cell 36). |
| methods-opposite-side-mean-skew | not_reproduced | The means are within tolerance, but their intervals overlap ([0.4898, 0.5015] against [0.5004, 0.5123]). The criterion needs non-overlap (cell 38). |
| fig4s3-not-microsaccades | blocked (data_missing) | There are no eye traces or trial-level spikes. Only the "all trials" χ² can be computed (73.87 and 28.08, against the paper's 73.72 and 24.21; cell 30). |
| fig5-same-side-correlations-narrow | partially_reproduced | The narrowing is significant under both test readings (permutation p=0.0001, bootstrap intervals separate). The MLE widths c are 0.0675 and 0.0548, outside 0.071±0.001 and 0.057±0.001 (cell 40). |
| fig5-opposite-side-correlations | reproduced | The width change is not significant (permutation p≈0.13–0.14; bootstrap-difference p≈0.08; intervals overlap). Sample skewness rises from 0.82 [0.66, 0.99] to 1.93 [1.72, 2.13], with intervals that do not overlap and values within tolerance (cell 42). |
| fig3s1gh-single-neuron-rates | blocked (data_missing) | No spike data are deposited. |
| fig3s1ip-population-rates-unchanged | blocked (data_missing) | No ISIs or spikes are deposited. |
| fig6-same-side-classifier | reproduced | Reading (a) gives 69.8% before and 46.5% during. The state term is negative (tStat −3.14, p=0.0017), and all the breakdowns are within tolerance (cell 44). The cue-side-error versus epoch-error interaction in the statement does not reproduce (see B7). |
| fig6-opposite-side-classifier | reproduced | 71.2% before and 72.2% during. No state term or interaction has p<0.9 (cell 46). |
| methods-bdt-best-classifier | blocked (data_missing) | The other six classifiers' results are not deposited. |

Tally: 10 reproduced, 5 partially reproduced, 2 not reproduced, 8 blocked.

**B. Problems**

1. **[does not affect a conclusion] Behaviour-label reading, `behavior_rates`, cell 6.** All four fig1 results depend on the `phase_swapped` assumption. The notebook never runs one alternative: phases as labelled, with x counting non-releases. That reading gives identical χ² values and directions for fig1d and fig1f but reverses fig1e. The data exclude it, though the notebook never says so: session 13's labelled-"before" phase has 648 completed trials, more than the 544-trial maximum the Methods give for the before phase. The notebook should state this check.
2. **[affects a conclusion] fig2abcd and fig2efgh, cells 24 and 26.** Significance is judged only by whether the deposited bootstrap CI excludes 0.5. The notebook never reads the deposited per-epoch significance code for the same units:
   - For the Figure 2A–D unit, that is figure3 panel B (and A), row 8. Row alignment between A/B and E/F is not shown either; only multiset equality is.
   - The Figure 2E–H unit is never located in panels G and H.

   If the paper's own codes mark epoch 2 (same-side) or epoch 3 (opposite-side) differently, the 8/9 result and the "2 of 3" result change.
3. **[affects a conclusion] fig5 pair counts, cells 11, 40 and 42.** The notebook compares the number of deposited values with the paper's pair counts only after dividing by 10. Divided by 5 instead, they match the pair counts within tolerance: 4340, 4042 (exact), 2316 and 1502. So the deposit appears to hold 5 values per pair, not 10, which would mean the pooled fit covers half the epoch × cue-side conditions. That may explain why c comes out about 5% below the paper, which is what makes fig5-same-side partial. The notebook neither states nor checks this.
4. **[does not affect a conclusion] fig4i and methods-opposite-side-mean-skew, cells 36 and 38.** Both failures are narrow, by 0.0003 and 0.001 respectively. The method is the paper's own (percentile intervals, 10,000 resamples, non-overlap; Methods ¶9), and five seeds agree. However, the notebook's skewness intervals are about 20% wider than the paper's for the same point values (0.42 against 0.34). The opposite-side before mean is 0.4956 against the paper's 0.494. This suggests the deposited ROC areas are not exactly the ones the paper tested. The notebook does not discuss this.
5. **[does not affect a conclusion] fig4-logistic-*, cells 32 and 34.** Reading (b) matches the paper's tStats to four decimals and its χ² against the constant model to two, which identifies it as the paper's model. The notebook never says so. The opposite-side outcome depends on that identification, because reading (a) has a term with p=0.013.
6. **[does not affect a conclusion] `width_tests`.** The 10,000 refits use McCulloch's quantile estimator rather than MLE. This is a stated deviation. Same-side significance is overwhelming, and for opposite-side the MLE difference is smaller than the quantile-estimator one (−0.0008 against −0.0021), so the null result holds. `stable_mle` reports no convergence status. My synthetic test recovered c=0.0697 for a true 0.07.
7. **[does not affect a conclusion] `class_logistic`, cell 44.** The fig6-same-side statement includes "cue-side errors rose significantly more than epoch errors" (paper tStat 2.27, p=0.03). The notebook's model gives tStat 0.52, p=0.60 for that contrast, and its state tStat is −3.14 against the paper's −2.39, so the model differs from the paper's. The claims-file criterion does not judge this part of its own statement. The notebook reports it without flagging it.
8. **[does not affect a conclusion] Helper checks.** `chi2_2x2` gives 0.6928 for 15/53 against 19/53, and 26.77 and 11.76 for the Figure 3 counts, as the claims file says. `bootstrap_mean_skew` returns the biased skewness, which is MATLAB's default. `overlap` behaves correctly. The G/L panel swap is verified (H = L − F to 1e−17). Panels E–H column 3 duplicate column 2, and the notebook correctly uses panels A–D instead.
9. **[does not affect a conclusion] methods-bdt-best-classifier is partly testable.** The deposited boosted-tree per-session rates include two sessions that fit the paper's "session 1" (59%→35%) and "session 2" (58%→35%) values within tolerance: 58.8%→33.9% and 57.7%→34.8% (cell 44). The naive Bayes comparison remains blocked.

**C. What I could not check**

- I could not check the deposited values themselves, because I did not download the data. Some notebook outputs would have let me:
  - the figure3 panel B row-8 codes and A/B against E/F row alignment (B2);
  - the rows of panels G/H that hold the Figure 2E–H unit (B2);
  - the structure of the figure4 correlation values: count per pair, and any repetition pattern (B3).
- The mapping of behaviour rows to sessions rests on group order and the monkey column. An output of per-session trial totals against each session's block count would confirm it.
- Whether the paper's narrower skewness intervals come from different ROC values. An output of the figure3 E–H ROC histograms against the deposited `binEdges` (the paper's Figure 4E–H) would show it.
- The MLE convergence flags and log-likelihoods of `stable_mle`.
