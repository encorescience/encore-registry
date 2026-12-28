I checked `claims/fan-2026.yaml` against the paper and made four small method corrections. It is ready for an attempt, with a few points still open (listed below).

**Checker result:** `claims/fan-2026.yaml: 41 claims, 41 quotes, 54 statistical values, 0 problems`, both before and after my edits.

**What holds up:** All 41 statements match the paper. Every recorded statistic is a result, not a threshold for counting cells. The expected values are the paper's own numbers, and the tolerances based on confidence intervals are correct for Figures S1A and S1B. I also recomputed the Figure S7A odds ratios (2.8, 2.5 and 0.89) from the S7 cell counts and they match. Every main finding has a claim, phasic and tonic, and no claim comes from outside the paper.

**Changes, by claim:**
- **M5 (shared PCA method):** The Methods say the poles are scaled to +1 and −1. I added a note on why this means the no-stimulation scale applied to both conditions. If each condition were scaled to its own poles, every mixture and concentration dynamic-range ratio would come out at exactly 1.
- **M7 (shared modulation-type method) and `fig4ehk-modulation-types`:** The Methods' wording also allows a stricter rule for choosing between the model types than the one the code uses. I added it as a variant.
- **`figs4a-sucrose-separation`** (its readings are reused by `figs4b` and `figs4c`): Reading (b) divided distance changes by the no-stimulation pole distance. The Methods and the Figure S4 legend divide by the no-stimulation dynamic range, so I corrected it.
- **`figs2-brief-access-palatability`:** The legend does not say which pairs the post hoc tests compared. The criterion had assumed adjacent pairs only; it now names adjacent pairs and all six pairs as the two readings.

**What remains open** (recorded under `checks`):
- **Figure values:** Numbers printed only inside figure panels could not be read: the permutation p-values, ratios and angles, the Figure S4 pairwise values, and the Figure 4F/I/L correlations. There is no PDF of the main text, and no PDF renderer is installed. Those claims are judged on direction and significance only.
- **Undefined measures:** `fig2e-orthogonal-shift`, `figs5bc-procrustes-palatability-order` and `figs4b-mixture-pairwise` use measures the paper does not define. Each is labelled as a reading, not as the paper's method.
- **Code not re-read:** I did not re-read the analysis code, so the details the criteria take from it rest on the first reader's record.
- **`figs9-tonic-all-discriminative`:** The Results and the Figure S9 title disagree on which axes rotate. The claim follows the Results and reports the title's version as a variant.

The new `checks` entry has `ready: true`. Nothing is committed or pushed.
