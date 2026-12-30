**Checker:** `claims/mishra-2022.yaml: 15 claims, 15 quotes, 17 statistical values, 0 problems` (same result before and after my edits).

The file is **ready for an attempt** (`ready: true`). All the paper's main findings have a claim, and nothing comes from another source. The expected values, tolerances and recorded statistics match the paper. My recomputed p-values, exp(beta) and interval half-widths agree with the file's own notes.

## Changes
- **Shared method (header):**
  - Added the baseline segment (10 to 70 s), which Methods 2.5.1 extracts along with the click segments before manual cleaning and ICA.
  - Named the paper's undescribed model selection as an open detail (O6).
  - Said how a criterion's own readings combine with the scale readings (O1).
- **`ecg-main-effect-right-po-alpha`:** the criterion now says the scale changes the coefficient's size under all three readings. It had mentioned only the effect on the test under reading (a).
- **`fig4a-left-pf-gamma-interaction`:** added the paper's finding that gamma power rises with ECG power for highly familiar stimuli. It is judged by the slope at familiarity 5, as in `fig4b`.
- **`fig5-arousal-pattern-by-familiarity`:**
  - The quote stopped before two findings: ECG power does not matter at high EEG power, and the interaction is weaker at medium familiarity. Both are now in the statement, quote and criterion.
  - Part 3 now follows the paper's wording.
  - The numeric comparisons standing in for the paper's vague words are labelled as the registry's.
- **`arousal-po-no-three-way`:** the statement read as a two-way interaction. It now names the interaction of EEG power with familiarity and ECG power, and the right prefrontal region.

The `checks` entry is added, no claim id changed, and nothing was committed.

## Still open
- **Figures 4 to 6:** I could not fetch the images, so the familiarity, ECG and EEG values drawn are unknown. The criteria keep alternative readings.
- **`fig4a` and `fig4b`:** the printed F values give p of about 0.060 and 0.052, not the printed 0.043 and 0.045. The criteria allow a partial outcome for this.
- **Printed odds:** none equals exp(beta), and the paper does not explain why. The betas are matched instead.
- **`arousal-po-no-three-way`:** the paper names no band and no correction. Ten uncorrected tests are judged, so one could be significant by chance.
- **Pre-processing and scaling:** the paper does not specify the channel rejection rule, the three deleted ECG recordings or the power scaling. These were already listed as open, with readings for all but the rejection rule, which is left as the author's assumption.
