The claims file for `xiao-2024` is ready for an attempt. I made nine corrections. The rest of the file, including all 28 claims, agrees with the paper and with its code (`willwx/free_viewing` at 8b0c4af), which I cloned to check the points the criteria cite. Nothing was committed.

**Checker:** `claims/xiao-2024.yaml: 28 claims, 28 quotes, 17 statistical values, 0 problems`. Before my edits it read 23 statistical values; the drop to 17 is the removed thresholds below.

**Changes, by claim**
- **`fig3b-visually-selective`, `fig3c-gaze-specific`, `fig2b-few-fsi-differ`, `fig5f-no-individual-face-prediction`, `fig5hi-no-individual-feature-prediction`:** I removed their `statistics` entries. Each was the per-neuron significance cut used to count neurons, which the protocol treats as a method, not a result. Each criterion still names the test.
- **`dataset-scale`:** the tolerance on the 13 monkeys is now 0 (it was 1.3). A subject count is a small integer and is judged exactly, as in `areas-per-monkey`.
- **`fig3h-gaze-specific-dynamics`:** the main reading is now the legend's one-tailed tests in each direction. The code's two-sided test becomes a variant, since the paper comes before its code.
- **`ed2a-within-between`:** the criterion said the panel pools areas, but neither the legend nor the code says so. Both readings, pooled and per area, are now named.
- **`ed2bc-zeroth-vs-nonzeroth`:** the tolerance on the 0.03 difference is now 0.005 (it was 0.003), half a unit of the printed precision. The reason is stated.
- **`fig6b-models-predict-free-viewing`:** the Methods do not give the 200-ms window for Fig. 6b. The criterion now cites the code that sets it and says the Methods leave it open.
- **`fig6d-example-rf`:** "about 3 dva across" is now open between two readings, the Gaussian FWHM and twice the s.d. The test of agreement with conventionally mapped RFs is marked as chosen here, not taken from the paper.
- **`fig7d-no-expansion-limited-prediction`:** the one-bin margin and the 50-ms cut are marked as chosen here. A note says the history check is weak, because the adjustment is fitted on the same RF 1 curves it compares.
- **`fig2e-face-responses-follow-fixation`:** the time-course binning is now cited to the code (`script_1a`), since the Methods give none.

**Confirmed in the code with no change needed:** the FSI excludes face fixations followed by a face fixation, the adaptation test is two-sided, and Fig. 5a,b use the units and latencies the criteria name.

**Still open (recorded under `checks`)**
- Several pass/fail rules are the file's own choices, not the paper's, and each criterion labels them so. They cover the Fig. 1g windows, the adaptation window, "remained different" (Fig. 4c), "similar" (Fig. 6b) and the thresholds for "partially reproduced".
- In `fig5c-fixation-faster-than-image`, the tolerance on the 19-ms mean is the 29-ms s.d. across neurons. The protocol allows this, but it is wide for a mean over 787 neurons; the one-tailed Wilcoxon test in the criterion still requires fixation latencies to be smaller.
- A few minor results have no claim: Fig. 5h left, and Extended Data Figs. 3, 6 and 8. None is a main finding.
