**Round-2 verification: Bianchi et al. 2022 (attempt bianchi-2022-01)**

**1. Outcomes**

The claims file has 16 claims, and the attempt record gives 16 outcomes. I agree with all 16.

| Claim | Outcome in record | Agree | Assumption (`assumed: true`) |
|---|---|---|---|
| lab2-recordings | reproduced | yes | none |
| fig1-dbl-increases-with-current | reproduced | yes | none |
| fig2a-dbl-up-to-60mv | reproduced | yes | none |
| fig1-ap-amplitude-unchanged | reproduced | yes | none |
| fig2a-labs-differ | blocked, data_missing | yes | none |
| fig2b-threshold-increases-with-current | reproduced | yes | none |
| fig3a-threshold-shift-10mv | blocked, data_missing | yes | none |
| fig3bc, fig4a, fig4b, fig9 | blocked, methods_underspecified | yes | none. In round 1 I wrote data_missing. The author's reason holds: the claims are `data: elsewhere`, and the paper gives no parameters for these models. Model notebook cell 4 now shows ModelDB has no other model, no synapse and no persistent Na+ mechanism. The README (and both notebooks' summaries) say "models not deposited" while the record says methods_underspecified. The wording differs; the substance does not. |
| fig5-dynamic-model-fits-two-cells | partially_reproduced | yes | The qt value in can2.mod. It is stated, and it is reasonable: the other Ca2+ channels use the same line, and qt = 1 gives the same result (model cells 7, 12). |
| fig6-dbl-deviation-few-mv | reproduced | yes | Same qt assumption, stated and reasonable. |
| fig6-cells-differ-dbl-range | partially_reproduced | yes | The reading of the currents (ii) is stated. It is reasonable because it compares the two cells at the same currents. Both readings are shown in cell 28: 0 of 8 variants pass under (ii) and 8 of 8 under (i). |
| fig7-predicted-shifts | reproduced | yes | Same qt assumption. The step-end timing is allowed by the criterion, and the step-maximum result is reported. |
| fig8-ion-concentration-change | not_reproduced | yes | The initial concentrations are stated, and all four readings fail on K+ (model cell 21). The outcome is still affected by the claims-file problem in section 3. |

**2. Sentences against the printed outputs**

I checked every "**Result:**" cell, both Summary cells, the README and the record's notes. Every number in them matches the outputs. Only these are imprecise:

- Reproduce cell 13 and the lab2-recordings notes say the resting range is "about 1.5 mV wider than the stated -74 to -62 mV at each end". Cell 12 prints -75.5 to -60.2. The low end is 1.5 mV wider, but the high end is 1.8 mV wider; per cell the figures are 1.2 and 1.2.
- Model cell 23 (Summary) says the two qt readings "give the same results within 0.1 mV". For the DBL deviations, cells 12 and 15 show up to 0.11 mV (2.45 against 2.56). The fig5 notes correctly say 0.11.
- The fig5 deviation says "the main hoc file sets 500 ms and is overridden by ttt.ses". No output shows the main file's 500 ms; cell 6 shows only the 400 ms step as run. The model.py docstring states it.
- The record's finding 7 gives "4.6 to 8.0 mM for Na+ and 12.0 to 14.2 mM for K+". These are the step-maximum values only. The step-end values go down to 4.2 and 10.9 mM (cell 21). This does not change the outcome.

My round-1 reasons are reproduced faithfully. They are close to my wording, and some of my B and C points are folded into the claim reasons (B2 into fig1-ap, B4 into fig2b, B9 and B11 into fig8, B10 into fig7). Nothing is misstated.

**3. Round-1 points**

Resolved:
- **B1** (fig6 readings): both readings are now run with 16 variants, the outcome changed, and the question goes to the authors as a finding.
- **B2**: the 3 traces are named (170529_2 c/d/e at 400 pA; cell 22).
- **B4**: compared with eFEL at DerivativeThreshold 20 (median 0, max 3.97 mV), plus an eFEL variant giving 7 of 7 cells (cells 10, 25).
- **B6, B8**: dbl.py docstrings corrected.
- **B7**: the file is named, 170529_3e.ABF (cell 4).
- **B9**: two matched-concentration readings added (model cell 21).
- From C:
  - eFEL version printed (5.7.34).
  - The 170529_2 events are full APs: peak-minus-trough is at least 36.9 mV and a trace is plotted (cell 19). This also found a split AP in 170518_3a, which does not bear on the maximum.
  - ModelDB file list and code search added (model cell 4).
  - fig6 ranges over the shared DBL currents added (cell 28).

Acknowledged with no change, which is acceptable: B3, B5, B10.

Remaining points that bear on a conclusion:
- **fig8, claims-file misreading (B11).** The expected values (20 mM, ×10, −15%) fit a roughly 65 mV K+ shift, which is cell 170518_4e's range. The notebook's reference line gives 21.8 mM, −16.1%, ×9.70. Cell 203030003_R's shift is 29 to 53 mV, so testing it against these values cannot pass. The `not_reproduced` outcome therefore says little about the paper. The question is sent to a reader, not resolved.
- **fig6-cells-differ.** The outcome depends on an assumed reading. It is now stated and asked of the authors, but it is still open.
- **Claims file, opening comment.** It says the deposited model uses a 500 ms step; ttt.ses sets 400 ms. This is sent to a reader and does not change an outcome.
- **Not done (outside the run's reach):** the comparison with the paper's Figs 5 and 6, and which cell the paper shows with the larger range. This bears on fig6-cells-differ.

**4. Critical findings**

No finding in the attempt record is rated `critical`, and I would not rate any of them critical:
- Finding 1 (laboratory 1 missing, `major`): blocks two claims, and the user would notice. The rating is right.
- Findings 2 to 4 (`minor`): each is evident from the files or the descriptor. The ratings are right.
- Findings 5 to 9 are about the paper and carry no severity.

None of the findings describes mislabelled, duplicated or misaligned data. Cell 4 found no duplicate files: the highest correlation of sweep 5 between two files is 0.911, between two repeats of the same cell.
