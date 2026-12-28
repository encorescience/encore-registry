# Attempt on Chu, Chien & Hung 2014 (CRCNS pvc-5)

The attempt is complete through step 6. The last full `all` run passed with 0 errors, the handover is written, and a final `check` also gives 0 errors. Nothing is committed.

The deposit holds only monkey M1, so every outcome speaks for M1 alone.

## 1. Outcomes

The 54 claims split into 14 reproduced, 12 partial, 14 not reproduced and 14 blocked. (A) means the outcome rests on an assumption, (S) that it changes with the seed.

| Outcome | Claims |
|---|---|
| Reproduced (14) | `fig1de-od-depth` (A), `fig1f-od-similarity-skew`, `fig2g-3g-4h-unimodal-similarities`, `fig5-similarity-declines-with-distance`, `firing-rates`, `fig7-significant-fraction`, `fig6jk-cp-declines`, `fig9bd-auc-above-chance`, `fig9bd-auc-above-shuffled`, `pair-cv-slightly-better`, `color-strongest-predictor`, `cv-distance-single-factor` (A), `fig11ef-distance-adds-nothing` (S), `distance-equal-sampling` |
| Partial (12) | `sample-units-pairs`, `table3-similarity-scores`, `fig10ab-factor-correlations`, `fig8-od-pair-types` (A), `fig8-layer4-od` (A), `fig8-depth` (A), `table1-od-non-significant`, `table1-cs-single-factor-variance` (A), `table1-best-predictors` (S), `fig11ad-order-of-factors` (S), `model-selection-three-factors`, `table2-likelihood-ratio` |
| Not reproduced (14) | `fig6hi-raw-peak-declines`, `fig6lm-cs-weak-decline` (A), `fig9ac-cp-explained-variance`, `cs-explained-variance`, `cp-goodness-of-fit`, `cs-shuffled-near-chance`, `table1-cp-single-factor-variance`, `table1-single-factor-betas`, `table1-combined-betas`, `fig11ef-tunings-add` (S), `fig10cd-reduced-additivity`, `vertical-diagonal-distance` (A), `table3-reduced-model-variance`, `table3-reduced-betas` (A, S) |
| Blocked, data missing (14) | `double-detections`, `figs1-temporal-cutoff`, `strf-sta-stc-counts`, `color-tuned-cells`, `fig4fg-hue-luminance-preference`, `figs2-evoked-vs-spontaneous`, `fig7-height-vs-significance`, `fig8-color-pairs`, `od-third-monkey`, `strf-sta-beats-energy`, `orientation-sf-alone`, `table3-consistent-across-monkeys`, `hue-luminance-only-combined`, `od-block-glm` |

- **What holds:** correlation probability falls with distance (r = -0.97). The cross-validated model ranks pairs above chance and above shuffled data (AUC 0.698 and 0.712).
- **What does not hold:** cross-validated explained variance is 6.2% for probability (paper 13.6%) and -6.7% for strength (paper 14.2%).

## 2. Data, assumptions and questions

**Dataset**
- It has one 922.6 s block of spontaneous activity, with 46 spike files for 47 channels that carry units. Channel 127 has no spike file.
- The pair files cover 68 units and 2278 pairs but do not identify the units. I recovered them by matching correlogram peaks to sorted clusters.
- 441 pairs are marked significant (paper: 404).
- The `Tag` field is undocumented and looks inverted.
- 39 pairs have placeholder zero heights.
- Mean SF/phase/orientation similarity is 0.282 (Table 3: 0.17).
- Deposited corrected peak heights are about 4 times smaller than those I recomputed. Smoothing of about 15 ms would explain this.
- The checkerboard parameter files describe a different stimulus.
- 10 of 95 clusters have over 5% of intervals below 2.5 ms.

**Main assumptions**
- Correlation strengths were logged for Fig 6L/M. I had seen both results before choosing: p = 0.17 logged and 0.002 untransformed. The untransformed subsample gives p = 0.019, close to the paper's 0.02, so this outcome depends on the choice.
- "p with cross-validation" means the median p over training fits.
- The ocular dominance (OD) index was recovered from pair similarities only up to sign. I set the sign by assuming a contralateral majority.

**Questions for the paper's authors**
1. How were the cell cross-validation splits made, and how was explained variance computed from them?
2. What is "p with cross-validation"?
3. Were strengths logged in Fig 6L/M?
4. Which jitter variant and smoothing produced `CCG_peakH`?
5. What were the OD class limits, and can the per-unit OD indices be shared?
6. How do the pair counts fit the stated exclusions, and how were the Table 2 likelihoods and p-values computed? The p-values look halved.

I asked no reader any questions.

## 3. Protocol points

1. **Missing animal:** there is no rule for a two-monkey criterion when one monkey is absent. I applied the M1 part and recorded a deviation.
2. **`measured` values:** one is required per expected value, but M2 values cannot exist and nulls are not allowed. I listed M1 values only and recorded a deviation.
3. **Two-part criteria without a partial rule:** I used "partial" when one part held (`table2-likelihood-ratio`, `fig8-od-pair-types`).
4. **Claims that a factor adds nothing:** it is unclear how to score a significant change in the opposite direction. I scored `fig11ef-distance-adds-nothing` as reproduced and marked it seed-sensitive.
5. **Thresholds counted over both monkeys** (such as "nine of twelve"): I scaled them to M1.
6. **Deposited or recomputed values:** the protocol does not say which decides. I used the deposited ones and showed the recomputed ones.
7. **Recovering hidden variables:** there is no guidance. I did it for the OD index as a stated assumption.
8. **Finding cells "load only what they need":** this conflicts with findings that need the matched units. Two cells reuse loaded objects, and the notebook says so.
9. **Equally supported readings:** there is no tie-break. For Fig 6L/M I chose one and disclosed both.
10. **Dataset DOI:** I took it from `targets/crcns.json`.

## 4. Runtime and failures

- The notebook runs in about 9.5 minutes, mostly the jitter test. The run took about 50 minutes, from 05:20 to 06:10 UTC.
- My first jitter code was too slow and my first unit matching allowed invalid clusters. I replaced both before the final run.
- I compared the numbers in the text with the outputs by eye, not mechanically. I did not run the repository's `tests/`.
- **For the commit step:** the only files to stage are `entries/chu-2014/` and `attempts/chu-2014-01.yaml`. Inside my sandbox `git status` also lists placeholders such as `.bashrc`, `.mcp.json` and `scripts`; these should not be committed.
