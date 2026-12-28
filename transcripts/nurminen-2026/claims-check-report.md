The claims file is ready for an attempt, and `ready: true` is recorded in the new `checks` entry. I found no wrong expected values, tolerances or p-values. Most corrections are to code variants and wording.

**Checker:** `claims/nurminen-2026.yaml: 53 claims, 53 quotes, 81 statistical values, 0 problems` (52 claims before my edits).

I read the full text and checked most of the code citations against the paper's repository, at the commit the file names. I did not open the dataset or the repository's precomputed results.

## Changes to the header
- **M2:** added the variance-to-mean slope as a variant, since the Methods say it gave the same findings.
- **M6:** added the code's different p-value rule for Figures 2D and 2E as a variant.
- **M11:** noted a code slip that reads MUs without a 0.1° grating one diameter too low. The intended diameter is used.

## Changes by claim
- **`fig1-example-units`:** added the code's window (50 to 450 ms) and the slope measure it uses for the IG unit, as variants.
- **`fig2c-sg-quenched-more-than-ig`:** "does not differ" is now "does not differ significantly".
- **`fig2e-per-neuron-surround`, `fig2f-far-surround-raises-sg`:** removed or corrected sample sizes the paper does not print.
- **`fig2g-size-at-lowest-fano`:** filled a gap where one possible result had no outcome.
- **`fig2k-far-surround-correlation`:** the G-layer r is reported but does not decide.
- **`fano-increases-larger-than-decreases`:** corrected how the code overwrites its magnitude variable.
- **`su-units-vary-in-every-layer`:** new claim, because the variety of single-unit effects had none.
- **`su-far-surround`:** the side of the test is now named as open, with both readings.
- **`su-size-at-highest-fano`:** "more units" is now "a larger fraction", and the quote covers it.
- **`fig3d-increases-smaller-than-decreases`:** noted that the panel's script removes no outliers, as a variant.
- **`figs3-1-not-eye-movements`:** noted that the legend's unit counts disagree (17 against 7 + 3 + 8).
- **`figs5-1-mean-matched-far-surround-ig-no-effect`:** noted that the code uses 3 times the RF where the text says 4.

## Still open
- The authors' helper library is not public, so the fifth fit parameter, the outlier rule and the mean matching are known only indirectly.
- The Methods and the code differ on which spike counts enter the Factor Analysis. Using the Figure 4 example to choose between readings is this file's choice, not the paper's.
- Three printed values cannot be resolved from the text: the single 1.65 for RF against 26°, "1.8, 2.6, 5.3", and "p = 2 –12".
- No PDF was supplied, so findings visible only in figures were not checked.
- The remark that firing rates to small stimuli look similar across layers has no claim, because the paper gives no number or test for it.
