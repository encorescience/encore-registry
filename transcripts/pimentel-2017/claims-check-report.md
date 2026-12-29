**Checker:** `claims/pimentel-2017.yaml: 33 claims, 26 quotes, 48 statistical values, 0 problems`, both before and after my edits.

I checked every claim against the text and Table I, and viewed Figures 2 to 4 from the PDF. All other expected values, p-values, intervals and sources match the paper. The main findings each have a claim, and no claim comes from outside the paper.

**Ready:** yes, `ready: true` is recorded under `checks`. Nothing was committed.

## Changes
- **Header A5 (spectrum scale):** I swapped the two readings, so the spectrum scaled by the noise term is now the main one. Figure 2(e) to 2(g) cannot come from the unscaled formula, because its low-order curves stay far below 1. The formula as printed stays as the second reading. This is the change most likely to affect results.
- **Header K3:** added sample and population standard deviation as readings for Karlen's limit of 4 breaths per minute.
- **Header S2 and A2:** named reference 34 as the source of the beat agreement measure, and noted how Figure 2(a) pairs troughs with peaks.
- **`capnobase-proposed-mae-32s`, `-64s`:** the tolerance on the quartile 0.3 goes from 0.03 to 0.05, since 0.03 was finer than the printed digit.
- **`bidmc-larger-window-trend`, `capnobase-larger-window-trend`:** "reproduced" now needs at least four of the five methods. The medians in the paper's own Table I fail the old rule of five.
- **`bidmc-karlen-larger-error`:** "does not improve" is now "may not improve", as the Discussion says.
- **`bidmc-proposed-underestimates`:** corrected what Figure 4(b) plots, which is estimate against reference.
- **`bidmc-underestimation-low-frequency`:** noted that the Results say only "may be caused by".
- **`capnobase-comparators-mae-32s`, `-64s`:** removed the two-annotator validity rule, which applies only to BIDMC.
- **Four retention claims:** added the Section IV-B sentence that bears on the open denominator.

## Still open
- The supplement is missing, so the criterion of `controlled-vs-spontaneous-no-difference` rests on an assumed test and dataset.
- The paper does not say whether its post-hoc p-values are printed after Bonferroni correction. Both readings are named.
- The flat-line threshold, Fleming's filter and how Nilsson's method was automated are not in the paper. Readings are named.
- The 10% tolerances on the proposed method's retention (94% and 92%) also accept 100%.
- Four criteria use thresholds or tests set in the file because the paper gives none: `bidmc-proposed-underestimates`, `bidmc-underestimation-low-frequency`, `bidmc-spectrum-magnitude-weights-noise` and `capnobase-largest-errors-low-rr`. Each says so.
- I did not recheck the header's notes on the RRest toolbox and the Borealis record, which come from outside the paper.
