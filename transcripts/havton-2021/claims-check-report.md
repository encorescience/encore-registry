**Checker result:** `claims/havton-2021.yaml: 30 claims, 30 quotes, 2 statistical values, 0 problems`

**The file is ready for an attempt** (`ready: true`). No expected value, tolerance or claim id changed. I recomputed the Table 1 means, SEs, max/min ratios and p-values, and they agree with the file except where noted below. All the paper's main findings have a claim, and none comes from outside the paper.

**Changes to the opening comment**
- **Figure 4 areas:** "roughly 100 and 500 um2" is now 75 to 105 and 485 to 730 um2, marked as this file's estimate.
- **ROI method:** I added how the paper places the ROI. How fibers cut by its edge are counted is named as open.
- **Exact p:** it is now called an inference from its match with the printed 0.0025, since the paper does not say how p was computed. The chi-square p for the ratio is 0.0044.
- **New inconsistency in the paper:** EM is reported for 8 subjects, but the ages and sexes in Table 1 need at least 10 donors.

**Changes by claim**
- `donor-age-by-sex`: added the missing outcome for no difference with a mean outside tolerance.
- `fig1a-cervical-fascicles-vary`: the quote now covers the perineurium and the numerous axons. The criterion says axon numbers are not scored.
- `fig1fg-cervical-two-size-peaks`: removed the unsupported statement that peaks were judged by eye, and marked the peak rule as a reading.
- `fig3abc-abdominal-sparse-myelinated`: the density comparison with the cervical nerve is now marked as a reading, because the cited passage does not make it.
- `fig3kl-abdominal-em-unmyelinated-dominate`: the quote now covers collagen. The 21.8% is limited to the Figure 4D area, and both parts are marked as readings.
- `fig5b-more-myelinated-cervical`: the statement now gives both printed means, 19,770 (Table 1) and 19,990 (Results).
- `majority-unmyelinated`: the share is now computed from the estimated counts, not taken from the paper's own table.

**What remains open** (also listed under `checks`)
- The SAE diameter formula is only in the paper's reference 14, so readings S1 and S2 stand.
- No figures were available, so the histogram bin widths and the peak rule are this file's choices.
- The abdominal myelinated SE is printed as 1209, but the Table 1 rows give 1029. The printed value stays as the tolerance.
- The paper does not name the test for each comparison or say how p was computed. It also does not say how G-ratios were combined within a sample, or how Schwann cell nuclei were assigned to myelinated axons.
- Thresholds for words such as "typically", "extensively" and "modest", and the rules for judging micrographs by eye, are this file's readings.

Nothing was committed or pushed.
