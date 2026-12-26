**Checker:** `claims/collomb-clerc-2023.yaml: 27 claims, 27 quotes, 25 statistical values, 0 problems` (same before and after my edits)

I checked all 27 claims against the full text and equations 1 to 14 against the Europe PMC XML. The statistics, expected values and sources match the paper. Every main finding has a claim, and no claim comes from outside the paper.

**Changes**
- **Header M2:** added the paper's trial exclusion rates (6.1% per patient on average, 20.6% in two patients) as a check for the author.
- **Header O1 (claims on Q):** the sum of the two Q-values can no longer decide a claim, because the paper never sums them. The Q of the chosen option is now the reading taken.
- **Header O2 (punishment claims):** counting a loss as +1 is now named the better supported reading. The signed reading contradicts the paper's statement that LFO drops more after losses.
- **`figs2-s3-no-nucleus-side`:** this claim of absence listed two tests without saying which decides. The unpaired test across sites now decides, marked as an assumption. The epochs compared are named as open, so all three are tested.
- **`figs6-seven-of-eight`:** using equation 1 was stated as fact and is now marked as an assumption. Reading (c) now has a defined measure and window.
- **`bms-lfo-only`:**
  - The statement said delta "added no information"; it now says delta's information was redundant with that of LFO, as in the paper.
  - The criterion now notes that equations 3 to 10 are printed without an intercept.

**Still open**
- **Supplement:** Table S1 and Figures S1 to S6 were not supplied, and my download attempts failed with server errors. Four claims therefore rest on assumed tests: `figs2-s3-no-nucleus-side`, `figs5-outcome-against-neutral`, `figs6-seven-of-eight` and `figs4-cortex-similar`.
- **`fig1h-ql-better-than-random`:** the printed AIC values contradict the paper's own sentence. Both readings are named.
- **`fig2d-qr-before-choice`:** the window end of 1.32 s may have lost a minus sign. Both readings are named.
- **Regression estimates:** the paper does not say what its ± values measure, so the 10% tolerance stays.

**Ready:** yes, `ready: true`. The main results rest on the main text; the four supplement-based claims should be judged with the supplement if it can be supplied. The check entry is at the end of the file, and nothing was committed or pushed.
