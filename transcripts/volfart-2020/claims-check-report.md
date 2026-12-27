**Checker result:** `claims/volfart-2020.yaml: 39 claims, 39 quotes, 65 statistical values, 0 problems`

I read all 39 claims against the full text and checked the toolbox code at the cited commits. The statements, quotes, p-values, expected values and SEEG contact names match the paper. No claim comes from another source. The file is **ready for an attempt** (`ready: true`).

## Changes
- **Amplitude scale (opening comment, new open detail S):** the file said the toolbox settles this, but it does not.
  - In Letswave 5, normalizing and keeping half the spectrum (which doubles it) are user options. Letswave 6 keeps half without doubling.
  - The paper does not state the scale, so μV values could differ by a factor of 2. Both readings are now listed.
  - `exp1-roi-middle-lower`, `exp1-base-roi`, `exp2-scalp-face-name-larger` and `exp2-base-face-only-larger` now cite it.
- **Opening comment, inconsistencies:** added that the Results list of summed harmonics omits 1.142 Hz, while the Methods include it. The check of printed d values is now stated as holding to within 0.02.
- **`exp1-task-and-recognition`:** tolerances are now the paper's printed standard deviations (2.05, 59, 15) instead of 10%, and it has a criterion.
- **`exp1-roi-noise-equal`:** the S1 Fig legend was cited for a mean over participants, which it does not say.
- **`exp1-base-harmonics`:** removed Figure 3A as a source, because it shows only the summed response.
- **`exp2-scalp-harmonics-by-condition`:** the criterion now requires the harmonics the paper names, not only their counts.
- **`exp2-roi-noise-equal`:** the ANOVA is now described as inferred from the degrees of freedom, since the paper names no test.
- **`exp2-sum-not-lateralized`:** added the unrecorded noise comparison (p = 0.135), which does not decide the outcome.
- **`exp2-task-equal`:** removed an instruction to block the test, which is the author's decision.
- **`seeg-task-equal`:** added the number of units under each reading (7 and 11).

## Still open
- The printed F(2,38) = 5.996 in `exp2-roi-face-name-larger` does not fit its p < 0.001 and d = 2.27.
- F(2,16) in `seeg-task-equal` implies nine units, which neither reading gives.
- `exp1-topography` and `exp2-subtraction-left-lateralized` rest on maps without a test, so their decision rules are not the paper's own.
- The cuts for a partial outcome are the first reader's, not the paper's.
- Two secondary findings have no claim: the right middle occipital map of the base response, and the Experiment 2a questionnaire (89.25% of famous faces known).

I did not look at the dataset's data, and nothing was committed or pushed.
