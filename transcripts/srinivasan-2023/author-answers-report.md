All 32 affected claims now follow the amended file, and the entry has been run, checked and handed over. Across the 50 claims, 36 are reproduced, 9 partially reproduced and 5 not reproduced (before: 27, 17 and 6). Lock and check finished with 0 errors, all three notebooks passed from a clean environment, and nothing was committed or pushed.

## The question and what its answer changed

**`mouse-fig1f-per-trial`: should the trace be dF/F?** The reader said yes. Outcomes are now judged on percent dF/F of F minus 0.7 times neuropil, and the undivided signal is only a variant.

The reader left the smoothing and baseline to me, and I recorded them as an assumption:
- **Steps:** the signal is smoothed with a Gaussian of SD 1 frame, and the baseline is a running minimum then maximum over 271 frames.
- **Support:** these steps give the paper's S12 Data the same call in 0.9998 of cell trials. No other smoothing or baseline I tried exceeds 0.974.
- **Alternatives:** I ran every claim with two other readings of dF/F, Suite2p's default baseline and each trial's own background. Both leave the signal unsmoothed.

The smoothing decides most outcomes, and nothing in the paper's text supports it. It was chosen on mouse 164, so agreement there is partly built in. The other four mice played no part in the choice, and all their Table E values are met.

## Outcomes that changed

"Assumed" marks outcomes that differ under another reading of dF/F.

| Claim | Earlier | Now |
|---|---|---|
| `mouse-fig1f-per-trial` | partial | reproduced, assumed |
| `mouse-fig1g-across-trials` | partial | reproduced, assumed |
| `mouse-table-e-fractions` | partial | reproduced, assumed |
| `mouse-table-e-exponents` | partial | reproduced, assumed |
| `mouse-fig2e-reliability-gamma` | not reproduced | reproduced, assumed |
| `mouse-fig2f-size-gamma` | partial | reproduced, assumed |
| `mouse-fig2g-overlap-gamma` | partial | reproduced, assumed |
| `mouse-fige-overlap-similar-vs-dissimilar` | partial | reproduced, assumed |
| `mouse-fige-similarity-uniform` | not reproduced | reproduced |
| `mouse-figd-bias` | partial | reproduced, assumed |
| `mouse-fig5e-lda-accuracy` | partial | reproduced, assumed |
| `mouse-figc-auc-similar-dissimilar` | reproduced | partial |
| `mouse-fig5f-lda-auc` | reproduced | partial, assumed |
| `mouse-figf-mixed-reliability` | partial | not reproduced, assumed |

My original question did not predict the last two:
- **`mouse-fig5f-lda-auc`:** it misses on one value. The AUC for all cells is 0.706, and the limit is 0.704.
- **`mouse-figf-mixed-reliability`:** the count is now met (568 against 544 +/- 54), but one part of the criterion fails.

## Outcomes that stayed the same

- **Reproduced, now assumed:** `mouse-fig2g-overlap-low`, `mouse-fig6-similar-odors-harder`.
- **Reproduced:**
  - `mouse-odor-name-link`
  - `mouse-fig1h-size-reliability`
  - `mouse-figb-variability`
  - `mouse-figb-sd-signal`
  - `figb-mouse-more-variable-than-fly`
  - `mouse-figc-unreliable-decorrelated`
  - `mouse-fig4e-overlap-similar`
  - `mouse-figd-class-sizes`
  - `mouse-fig5c-sparsening`
  - `mouse-fig5d-top-bottom-cells`
  - `mouse-figh-top-quartile`
  - `mouse-fig6cd-unreliable-gain`
  - `mouse-fig6f-low-reliability-gain`
  - `mouse-figi-cell-numbers`
  - `mouse-figi-discrimination-robust`
- **Partially reproduced:** `mouse-fig4g-overlap-dissimilar`, `mouse-figc-knn-svm`.

`mouse-fig8-motion-negligible` (partial) uses no trace. The fly claims and model claims were not affected.

## Open questions

- **For a reader (new):** the `mouse-figf-mixed-reliability` criterion requires more pairs with four or five later responses than predicted. The paper does not say this, and its own S12 Data fail it (20 pairs against 25.7). I applied the criterion as written and added the question to `questions/srinivasan-2023.yaml`. Without that part the claim would be reproduced.
- **For the paper's authors:** were the smoothing and baseline above the steps they used? This is in the record's findings.
