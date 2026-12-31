The claims file is **ready for an attempt**: I corrected it, and none of the open points below blocks one.

**Checker:** `claims/cavanagh-2019.yaml: 50 claims, 49 quotes, 36 statistical values, 0 problems` (49 claims before my changes).

I compared every claim with the full text. I also checked the criteria against the main analysis scripts at the paper's public link. I opened no subject data, and I did not commit or push.

**Changes, by claim**
- **Header:**
  - The Methods put the mastoid reference after the ICA and the code puts it before. This is now listed, with the Methods as the main version.
  - The bad-channel rule contradicted the `fig3b-rewp-depression` criterion. It is now listed as open in the paper and settled by the code.
- **`fig3b-rewp-depression`:** the reference order now follows the Methods. I added the FCz reference that the code uses for the FASTER channel measures.
- **`power-pe-coupling-weaker`:** the file misread the code. The sign change applies to both conditions; the reward values do not repeat the punishment ones.
- **`unique-variance-unchanged`:** the statement left out that most conclusions were stronger, and the test left out depression with delta power (Figure 4D). Both are added, and the outcome rule is adjusted.
- **`fig5ab-ctl-pe-split-erps`:** new claim. The Figure 5 legend reports the high against low prediction error contrast in the ERPs, and no claim covered it.
- **`model-comparison`:** the code's AIC penalty is one less than twice the number of parameters, not "one more or less".
- **`fig3cd-pe-coupling-robust`:** the code's test may include the excluded subject 544. This is now stated, with a variant.
- **`fig2b-anxiety-rt-bias`:** the direction now cites the Figure 2B legend, not only the code.
- **`table1-performance-no-group-difference`:** the trial count definition and the handling of unanswered test trials are now named as open.

**Still open**
- **Reaction times:** the paper does not say whether they are means or medians, or which trials enter. All four readings are to be run.
- **Blink components:** the authors' hand-made list belongs to an ICA decomposition that the scripts do not give, so the EEG results may depend on which components are removed.
- **Source maps (Figure 5):** the paper gives no threshold, so an outcome resting only on the reading without one is weak evidence.
- **`fig4ab-theta-and-delta`, `fig5cd-quartile-erps`, `fig5e-topography-over-time`:** the paper gives no test or measure. The criteria mark theirs as readings or assumptions.
- **`fig5ab-ctl-pe-split-erps`:** the paper gives no test on the ERPs themselves, so the paired t test at FCz is my assumption and is marked as one in the criterion.
