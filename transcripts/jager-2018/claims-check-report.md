The claims file is ready for an attempt. I corrected eight things and left two questions open, both noted in the file.

**Checker result:** `claims/jager-2018.yaml: 26 claims, 26 quotes, 4 statistical values, 3 problems`. All 26 quotes match the text word for word. The 3 problems are the three `p: 0.001` entries in `term-above-preterm-pa-b1`. They are not errors: the text file prints them as "≤ 1 −3" (10⁻³ garbled when the text was extracted), and I confirmed them by reading Table 2. The only bound the schema allows is "<", so "≤" can't be recorded exactly.

I checked every expected value against Tables 1 to 10, and they all match the paper. Every main finding has a claim, and all claims come from this paper. The TPEHG DB claims are correctly marked as using data held elsewhere.

**Changes, by claim:**
- **`fig13-dummy-above-contraction`:** the criterion said the TOCO dummy-to-contraction ratio in Table 1 ranges from 0.68 to 1.46. The real low end is 0.64 (preterm labor, 0.016 against 0.025). The range is now 0.64 to 1.46, widened by 10% to 0.58 to 1.61.
- **`table6-nonpregnant-one-toco-feature`:** the statement said every selected feature is a sample entropy. Table 6 also selects median-frequency features (non-pregnant against term contraction, S2 and S3). The paper says sample entropies were selected in every case, and the statement now says that.
- **`table1-ratio-toco-s2`:** added the second ratio the paper names (term nonlabor against the larger preterm median: 4.920, 1.583, 5.250, 3.310). It shows the same TOCO-then-S2 order, and the criterion now requires that order.
- **`table3-pa-b1-classification`:** added the paper's ordering for all intervals with S2 and TOCO (contraction CA 74.53% above dummy 70.75%) to the statement and criterion. It is judged on accuracy, because the dummy intervals have the higher AUC.
- **`fig15-dummy-more-separable`:** the statement says "for each signal", which includes S1, but the criterion only reported S1. S1 is now required for "reproduced"; S2, S3 and TOCO alone give "partially reproduced".
- **`term-above-preterm-pa-b1`:** the criterion now says that the p < 0.01 level is this file's choice, not the paper's, and why it was set there (to admit the printed 0.002).
- **`tpehgdb-table10-classification`:** added the 5-fold early-record values the statement cites. The four 100% values now have a one-point tolerance, since 10% would accept 90%. This matches `table7-nonpregnant-classification`.
- **`tpehgt-composition`:** gave the reason for using a 10% tolerance on mean interval lengths instead of the printed standard deviations.

**Still open:**
- Several criteria use a measure the paper never defines: the band-power ratio for Figs 5 and 6, the 0.1 Hz harmonic match, "closer median" for the non-pregnant comparison, and the count thresholds for Table 4 and Table 9. Each criterion says the measure was fixed in the claims file. The paper shows these findings only in figures, or gives no threshold.
- `fig13-term-labor-drop` is judged on TOCO only. Table 1 does not show the S2 and S3 drop the paper describes, and the Fig 13 box plots can't be read from the text.

I did not commit or push.
