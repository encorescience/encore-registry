**The claims file is ready for an attempt.** I corrected `claims/berg-2018.yaml` and added a `checks` entry with `ready: true`.

Checker result: `claims/berg-2018.yaml: 37 claims, 35 quotes, 2 statistical values, 0 problems`

All expected values and tolerances match the paper, including Tables 2 and 3. No claim id was changed, and every claim comes from this paper.

**Changes**
- **Header [F] (fitting):** how the expected cost in Equation 11 is integrated is now marked OPEN. The Methods give the 50 bins only for a later step, and the choice can change p0.
- **Header [A] (model comparison):** the sign rule was wrong for two comparisons that favor the other model. The sign now follows each quantity.
- **`fig2bc-e5-errors-widen`:** I removed a Spearman correlation that the paper does not name. The claim is now judged on set size 8 against 1.
- **`fig3b-model-accounts-for-set-size`:** reading (b) now says what is correlated, fitted against observed means.
- **`table2-parameters-e1-e7`:** I removed "differ widely between experiments", which the paper does not say of these estimates.
- **`fig4a-e7-model-fit`** (also affects `fig4a-e8-e9-precision-and-fit`): the criterion required kurtosis, but the paper does not name the statistic in Figure 4A. It is now OPEN, with two readings.
- **`fig5b-change-detection-regimes`** (also affects `fig5d-change-detection-set-size`): the concentration in the second display is now OPEN, with the reading taken.
- **Two claims added for findings that had none:**
  - `fig3d-model-total-resource-non-monotonic`
  - `fig4b-total-resource-non-monotonic`

**Still open**
- **Code:** the deposited Matlab code is unread, because it shares the deposit with the data. It may settle details marked OPEN.
- **Figures:** no PDF was supplied, so I could not check what the figures draw.
- **Thresholds:** the paper gives none for "accounts well", "closely match", "several" or "very similar". Those bounds, and most rules for partial reproduction, are the file's own choices.
- **E8 and E9 data:** the paper names no archive for them. If they are not public, the claims that need them would be blocked as `data_missing`.
- **Sims (2015) cost function:** it is cited but not printed, so `aic-sims-cost` needs that paper or the code.
