**Round 1 verification, doi:10.1371/journal.pcbi.1005171 on DRYAD:0r9p1 v3521**

The claims file has 35 claims. The notebook tests 22 and blocks 13. My outcomes for the tested claims are 20 reproduced, 1 partially reproduced and 1 not reproduced. "Best reading" means the one the claims file names as best supported.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig2a-pe-learning-rate | reproduced | Cells 13-14: positive with p < .001 in 32 of 32 readings (best t = 7.5). |
| fig2a-pe-noise-interaction | reproduced | Best reading p = .00012, steeper at SD 10. p < .001 in 30 of 32 readings; the other two (0/1 codes, three-way) have p of about .003. |
| fig2b-learning-rate-after-change-point | reproduced | Cell 16: criterion met in 4 of 4 conditions under all four readings. In 187 of 200 posterior draws it also holds in all four, and in the other 13 in three. This rests on inferred change points (B1, B2). |
| fig3a-p3-centroparietal | blocked (data_missing) | No EEG in the archive. |
| fig3b-pe-p3 | reproduced | Best reading b = 0.0147, p = .00011. Two of 8 readings (0/1 codes, three-way) give only p = .001 to .003, which would be partial. |
| fig3b-p3-no-noise-effect | reproduced | Best reading: noise p = .12, interaction p = .57. Neither is significant in any reading. |
| fig3b-p3-zero-pe | reproduced | b = 3.03, p = 2e-11, similar in all readings; all 27 participants have such trials. |
| fig3b-p3-saturates | reproduced, on an assumption | Reading (b), 20 to 80: slope 0.469 against 0.203 per 100 above 80. Reading (a), 1 to 80: slope -0.037, which fails (B3). |
| fig3c-p3-predicts-learning-rate | reproduced | Cell 24: 95% intervals above 0 in both sessions under both readings. |
| fig3d-path-b | reproduced, on an assumption | Best reading p = 5e-5. Across the 8 readings: 5 reproduced, 1 partial, 2 not significant (p about .08) (B4). |
| fig3d-p3-mediates-pe | reproduced, on an assumption | Best reading a*b p = .0025, c' p = 1.5e-6. a*b is significant in 5 of 8 readings (B4). |
| erp-mediators-specificity | blocked (data_missing) | No EEG in the archive. |
| erp-p2-negative | blocked (data_missing) | No EEG in the archive. |
| model-variables-correlations | reproduced | Pearson, trials with a P3: .76 to .853; p > .05 in 20 and 24 of 27, the paper's exact counts. Spearman fails the relative-uncertainty part. |
| fig4b-cpp-p3 | reproduced | Path a p ≤ 6e-7 in every reading. |
| fig4b-ru-p3 | reproduced | Path a p ≤ 4.4e-5 in every reading. |
| fig4a-p3-mediates-cpp | reproduced, on an assumption | Best reading a*b p = .0003 to .0005; p < .05 in 18 of 24 readings (B4). |
| fig4a-p3-mediates-ru | reproduced, on an assumption | Best reading a*b p = .0025; 18 of 24 readings (B4). Path c' has p = .037, where Figure 4A marks p < .001. |
| atx-no-group-effect-learning-rate | reproduced | p = .72; .54 to .99 over all readings. |
| atx-no-group-effect-p3 | reproduced | b = 0.20 µV, p = .74. |
| atx-no-interactions | reproduced | Lowest p over all readings is .233. The paper's "all p's > .38" is not matched (P3, PE x drug: p = .31), but the criterion is p < .05. |
| atx-no-effect-hazard-rate | partially_reproduced | p = .31, but the means are .418 and .381, both outside tolerance, in all four readings. |
| hazard-rate-overestimated | reproduced | Means .418 and .381 against .084, which is within .072 to .088. |
| change-point-trial-classes | blocked (data_missing) | No change points deposited. Partly testable from Figure 1A (B1). |
| normative-learning-rates-change-points | blocked (data_missing) | Same (B1). |
| fig5b-baseline-dependent-learning-rate | blocked (data_missing) | Needs the nonobvious class for all sequences. |
| atx-hazard-rate-not-baseline-dependent | not_reproduced | R = -.45, p = .018 (p = .018 to .024 in all four readings); the criterion needs p > .05. See B5 and B6. |
| fig5c-beyond-regression-to-mean | blocked (data_missing) | As fig5b. |
| pitman-variance-learning-rate | blocked (data_missing) | As fig5b. |
| baseline-effect-controlling-subjective-state | blocked (data_missing) | No ratings in the archive. |
| subjective-state-no-drug-effect | blocked (data_missing) | No ratings in the archive. |
| p3-baseline-correlation | blocked (data_missing) | As fig5b. |
| p3-baseline-is-regression-to-mean | blocked (data_missing) | As fig5b. |
| p3-variance-no-difference | blocked (data_missing) | As fig5b. The two approximated classes show no difference (p = .82 and .98). |
| no-between-subject-lr-p3-correlation | reproduced | R = .16 (p = .43) and .15 (p = .45). |

**Archive check.** The Dryad API lists one version with two files: `RepositedData.mat` (696,588 bytes) and the README (1,087 bytes). Both MD5s match the notebook's. Nothing in the listing indicates EEG, subjective-state ratings or change points.

## B. Problems

1. **[affects a conclusion] Cells 10-12, 41-42: published change points were not used.**
   - Figure 1A marks obvious (solid) and nonobvious (dotted) change points for one SD 10 and one SD 25 sequence. I read 11 solid and 7 dotted lines in the first, and 17 and 4 in the second.
   - Cell 12 says these two sequences match two recovered ones, but marks this "Not run here". The SD 10 panel's range does fit recovered sequence 0, mirrored.
   - The statement that nonobvious change points "cannot" be placed is therefore true from the outcomes alone, but not for half the sequences.
   - Learning rates by class, participant and model, could be computed on those two sequences. That would test part of change-point-trial-classes and normative-learning-rates-change-points.
   - The across-participant claims may stay blocked. They need both sessions per participant, and the notebook does not show how sequences pair within sessions.
2. **[does not affect a conclusion] Cells 11, 16: the inferred change points are not validated against Figure 1A.** The 53 used are nearly all obvious ones (49 pass .5 as obvious, none as nonobvious). The posterior draws cover this adequately for fig2b.
3. **[affects a conclusion] Cells 21-22: the outcome of fig3b-p3-saturates depends on the choice of 20 to 80.**
   - The claims file lists both ranges and does not say which is best supported. Cell 22 adopts (b) in the text after the results.
   - I find it reasonable, because the published Figure 3B shows the same early fall and later rise. It must still be stated as deciding the outcome.
   - About two thirds of the trials from 1 to 80 lie below 20 and are excluded.
   - In the placebo session the two slopes are nearly equal (.335 and .308), and no test of the difference is given.
4. **[affects a conclusion] Cells 26, 31, 32: four mediation outcomes depend on how learning rates of exactly 1 are handled.**
   - These are 1,566 trials (7.25%). With the printed formula and those trials left out, path b for prediction error is not significant (p about .08). a*b is also not significant for prediction error or relative uncertainty.
   - For change-point probability, a*b then fails with precision weights only. It also fails under logit / extreme / precision, as does a*b for prediction error.
   - The replacement value is the claims file's own choice, so the dependence should accompany each outcome.
5. **[affects a conclusion] Cell 37, `fit_hazard`: the mismatch with the paper's hazard rates is unexplained.**
   - The notebook shows the missing participants cannot explain the placebo mean: it would be .377 over 30 even if all three had a rate of 0. The paper's fit must therefore differ in some way.
   - One reading was not run: a model prediction made one step ahead from the participant's own previous prediction. The paper's wording favours the free-running version used, but does not exclude the other.
   - This bears on both atx-no-effect-hazard-rate and atx-hazard-rate-not-baseline-dependent.
6. **[does not affect a conclusion] Cell 37: 27 participants are used where the criterion says 30.** In a rough simulation, adding three typical participants made R non-significant in about 3% of runs. Unusual participants could do more. The caveat belongs with the not_reproduced outcome. The permutation share of .49 also shows that this R is what regression to the mean predicts.
7. **[does not affect a conclusion] Cells 13-16: the learning-rate and Figure 2B claims also use 27 participants, not 30.** Cell 0 says so, but the individual sections do not.
8. **[does not affect a conclusion] Cells 11, 38: the ".08" check is indirect.** One figure is the hazard rate behind the deposited columns. The other is a posterior expectation that assumes the generating process. They agree (.084), but neither is a count of change points.
9. **[does not affect a conclusion] `mediation`: the bootstrap p-values are somewhat too small with 27 participants.** In my null simulation (149 datasets, 4,000 bootstrap samples), path b had p < .05 in 8% and p < .001 in 2%. This comes from the paper's method, not from a coding error.
10. **[does not affect a conclusion] `recover`: it crashes if a sequence spans the full 0 to 300 line** (IndexError on `np.sort(worst)[1]`). The real sequences do not trigger this.

**Claims file.** I found no misreading of the paper that changes an outcome. Its account of Figures 3D and 4A matches the published images. It omits that Figure 1A shows change points for two sequences, which is the origin of B1.

**Code checks passed**
- On synthetic data, `recover` returned the true outcomes and predictions, up to mirror image.
- `fit_hazard` recovered known rates to 1e-7.
- Equal-weight `regression` matched statsmodels, and `pitman` matched the closed formula.
- `change_probabilities` was calibrated (702 and 198 expected, 695 and 202 true), and `draw_changes` agreed with it.
- `precision_weights` and the BCa p-value follow the cited toolbox files at the named commits.
- I found no hard-coded results. Train/test leakage does not arise.

## C. What I could not check

- **The match between Figure 1A and the recovered sequences.** Needed: an overlay of the digitised points on the sequences, and the inferred change points beside the printed ones.
- **Whether the two Figure 1A sequences fall in the same session.** Needed: a table of sequence pairs by participant and session.
- **The cause of the hazard-rate mismatch.** Needed: the fitted rates per participant, the cost curves, and the one-step-ahead fit.
- **Whether single participants drive R = -.45.** Needed: a scatter plot or a leave-one-out range.
- **How much the mediation depends on the replacement value.** Needed: the value used per participant, and a*b under one or two other finite caps.
- **Loading and the deposited values.** I did not download the data or re-run the notebook, so `load` and all printed numbers are taken from the executed outputs.
