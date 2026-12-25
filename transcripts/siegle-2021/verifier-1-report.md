# Verification report, round 1: Siegle, Jia et al. 2021

S = `survey_and_hierarchy.ipynb`, C = `cross_correlograms.ipynb`, B = `behaviour_tables.ipynb`. Numbers in brackets are cell indices.

Of the 41 claims in the claims file, I find 25 reproduced, 10 partially reproduced, 4 not reproduced and 2 blocked.

## A. Outcomes

The Methods' definitions decide, as the claims file says. CCG claims are read under (b), all non-noise units, where readings differ. Reading (b) is nearest to the paper's 2,089,890 possible pairs.

| Claim | Outcome | Reason |
|---|---|---|
| methods-sessions-passing-qc | reproduced | 58 sessions and 58 mice; genotypes 30/8/12/8, all exact (S[12]). |
| survey-total-units | reproduced | 99,844 non-noise units (S[14]). |
| methods-probes-ccf | reproduced | 332 probes, 284 mapped, 5.72 per mouse (S[16]). |
| methods-area-targeting | partially_reproduced | Reading (a): AM, V1, AL and RL are within tolerance. PM (62.1% against 72%) and LM (72.4% against 85%) are not (S[18]). Four of six meets the partial rule. |
| ed1jk-units-per-experiment | reproduced | 686 ± 145, 120 ± 48, 56 ± 30 and 6.1 ± 1.1 (S[20]). |
| fig1g-receptive-fields | partially_reproduced | Visual 0.609 is within. Hippocampus is 0.0161 pooled and 0.0173 per mouse, above the 0.0154 limit under all five seeds; chance is 0.01. The AllenSDK test gives 0.0137 and 0.0144, both within (S[22]). See B1. |
| fig2-sharp-peak-pairs | reproduced | Reading (b): 17,326 peaks of 2,116,259 pairs, 0.92% per mouse, all within (C[7]). Readings (a) and (c) miss. |
| fig2d-v1-leads-lm-example | reproduced | At least two mice match under every reading, three of 14 under (b) (C[9]). The test is lenient. |
| fig2-neighbour-offsets-across-mice | partially_reproduced | Four of five pairs agree under every reading. AL-PM is significant (p = 0.022 under (b)), where the paper has 0.081 (C[11]). |
| ed7a-offset-spread | partially_reproduced | The neighbour mean is 0.98 ms under (b), within. The SD is 4.22 to 4.63 ms, outside 3.5 to 3.9 under every reading (C[13]). |
| ed7c-v1-leads-am-follows | partially_reproduced | Seven of nine pairs are positive under every reading. V1-RL and PM-AM are negative (C[15]). |
| ed7d-median-offset-vs-hierarchy | reproduced | r = 0.78, p = 3e-5 under (b); significant under all readings (C[17]). |
| fig2f-directionality-vs-anatomy | reproduced | r = 0.795 (b) and 0.756 (c) are within 0.666 to 0.814. Reading (a), 0.823, is just outside (C[19]). |
| ed7e-distance-does-not-explain | blocked (metadata_insufficient) | The z coordinate copies y in every session file. I confirmed the same in probe files (see below). |
| ed7fg-absent-in-spontaneous | reproduced | p = 0.51, 0.23 and 0.98 with units chosen in the grey period (C[26]). The evidence is weak; see B6. |
| ed8-total-hierarchy-score | partially_reproduced | THS is 0.773 under (b), below the 0.801 limit, but lies between 0.15 and 1.54. It is 0.933 (a) and 0.869 (c), both within (C[22]). The criterion defines no partial; strictly under (b) it fails. |
| fig3c-latency-hierarchy | reproduced | r = 0.958, p = 0.00018 (S[33]). |
| ed9a-latency-pairs | partially_reproduced | One of 28 pairs disagrees, RL-AL (S[43]). |
| fig3f-rf-size-hierarchy | reproduced | r = 0.958, p = 0.00018 (S[35]). |
| ed9d-rf-size-pairs | partially_reproduced | Two pairs disagree, LM-AL and RL-AL (S[45]). |
| fig3i-modulation-index-hierarchy | reproduced | r = -0.953, p = 0.00026, LGN highest (S[37]). |
| ed9e-modulation-index-pairs | not_reproduced | Four pairs disagree, above the limit of two. The code's definitions give none (S[47]). |
| ed9fg-intrinsic-timescale-not-correlated | reproduced | r = -0.147, p = 0.73 (S[51]). See B7. |
| fig3l-response-decay-timescale-hierarchy | reproduced | r = 0.808, p = 0.015, within 0.774 to 0.946 (S[39]). |
| ed9h-response-decay-pairs | not_reproduced | Five pairs disagree. The code's window gives none (S[49]). |
| fig3-unit-counts | not_reproduced | 13,333 and 5,871 are both below tolerance. The code's definitions give 16,960 and 8,348, both within (S[31]). |
| ed9bc-spontaneous-latency | reproduced | Reading (a): p = 0.50 with hierarchy; r = -0.987 with firing rate (S[53]). |
| ed9ij-firing-rate-not-correlated | reproduced | r = -0.325, p = 0.43 (S[55]). |
| ed10b-layerwise-hierarchy | reproduced | 16 of 16 signs as expected (S[57]). |
| ed10b-layers | not_reproduced | All four differences have the stated sign and are significant. Only receptive field area (106 deg²) is within tolerance; latency 1.37 ms, MI 0.115 and decay 7.73 ms are not (S[59]). Partial needs two parts. |
| ed10ce-superficial-lead-deep | reproduced | DS is 0.33 (mean over areas) and 0.29 (pooled) under (b), positive under every reading (C[28]). |
| anatomical-hierarchy-order | reproduced | The scores give the stated order (B[6]). The bootstrap test was not run, and the notebook does not say so. |
| fig4b-behaviour-performance | blocked (data_missing) | No deposit of the 21 sessions is named (see below). |
| fig4e-behaviour-latency-hierarchy | reproduced | r = 0.917, p = 0.0013 (B[8]). |
| fig4f-change-modulation-hierarchy | reproduced | r = 0.828, p = 0.011; active is positive and above passive in 8 of 8 areas (B[10]). |
| ed9k-cmi-hit-not-miss | reproduced | Hit r = 0.853, p = 0.007; miss p = 0.197 (B[12]). |
| ed9lmn-other-responses-not-correlated | reproduced | Active p = 0.129, 0.568 and 0.801 (B[14]). |
| fig4h-decoder-behaviour-hierarchy | reproduced | r = 0.881, p = 0.004. The LGN interval, -0.047 to 0.017, includes zero, on three sessions (B[16]). |
| ed9p-decoders-above-chance | reproduced | All eight areas are above 0.5 under both readings; hierarchy p = 0.144 (B[18]). |
| link-unit-tables | partially_reproduced | All ids match and both timescales agree for 99.9% of units. Latency agrees for only 25.9% (S[27]). |
| methods-gaze-stability | partially_reproduced | On `raw` gaze the mean is within, but the maximum (15.96 radial, 15.06 per axis) exceeds 14.96. On `filtered` gaze both values are within under both readings (S[24]). The criterion defines no partial. |

**Blocked claims, checked on the archive**
- **ed7e:** I read the electrode tables of six probe files (three per dandiset) and one session file. In all seven, z equals y, so the probe files offer no way round. 000253 holds a different experiment. No part is testable as stated. The two-coordinate correlation in C[24] (r = 0.567, p = 0.007) is significant, so the block should not be read as support for the claim.
- **fig4b:** 000021, 000022 and 000253 do not hold these sessions. DANDI:000713 ("Allen Institute - Visual Behavior - Neuropixels", 81 subjects) looks related from its title. The paper does not name it, and I did not establish whether it contains the 21 sessions. No part is testable from the named data.

## B. Problems

1. **[affects a conclusion]** `session_metrics`, S[22], S[37], S[47], S[59]: the criteria for fig1g and fig3i name AllenSDK metrics (`p_value_rf`, `mod_idx_dg`) beside the Methods' description. The notebook treats the SDK versions only as variants.
   - fig1g becomes reproduced with the SDK test.
   - ed9e becomes partial with the SDK index alone, and reproduced with the full code set.
   - ed10b-layers becomes partial with the SDK index alone (MI 0.088).
   - The write-up should say these outcomes depend on the definition.
2. **[affects a conclusion]** S[29], S[31], S[49], S[59]: the misses in fig3-unit-counts, ed9h and ed10b-layers come from the Methods' windows. With the code's windows the first two are met and ed10b-layers has three of four parts. These are discrepancies between the paper's text and its code, not evidence against the findings. The choice of the Methods follows the claims file.
3. **[affects a conclusion]** C[1], C[22]: 26 mice are used, not the paper's 25, because the ids cannot be matched. The criterion allows this. Leaving out one mouse moves THS under (b) from 0.701 to 0.856, which crosses the 0.801 limit, so the ed8 miss is not robust. The same check is absent for AL-PM (p = 0.022, six mice) and for fig2f (0.795 against a limit of 0.814).
4. **[affects a conclusion]** S[24]: "frames with a valid ellipse fit" is equated with `raw_gaze_mapping` without evidence. The Methods describe NaN for failed fits and no blink filter, so the choice is reasonable. It still decides the outcome and should be stated as an assumption.
5. **[does not affect a conclusion]** `offsets(both=True)`, C[17], C[19]: entering within-area pairs in both directions forces the six diagonal DS values and medians to zero. Six of the 21 points are then fixed near the origin.
   - Without the diagonal, fig2f under (b) falls to r = 0.652 (I get p = 0.009 from the printed matrix).
   - Counting pairs once gives 0.809, still within tolerance.
   - The 15-pair result is not shown for ed7d.
   - Doubling also inflates n in the rank-sum tests of C[11], but the single-count variant agrees.
6. **[does not affect a conclusion]** C[26]: the absence in ed7fg rests on few between-area peaks (138, 227 and 87 across 15 area pairs and 26 mice). With grating-selected units, reading (a) is significant (r = 0.531, p = 0.013). The result is "not detected", with low power.
7. **[does not affect a conclusion]** S[51]: 8,844 of the 15,971 intrinsic timescales sit at the 1 ms fit bound, so the area means are not meaningful timescales. The absence holds without them (p = 0.82).
8. **[does not affect a conclusion]** S[33]: the latency correlation vanishes for dark flashes alone (r = -0.399, p = 0.33) and is 0.797 for light flashes alone. This should accompany the fig3c result.
9. **[does not affect a conclusion]** S[27]: the latency table is compared only with the 200 ms window. Layer codes above zero also fall on about 14,500 hippocampal units. That check passes only with depth above zero, a condition the criterion does not state.
10. **[does not affect a conclusion]** S[18]: all six rates fall below the paper's. If the paper's rates are counts out of 61, PM should be at least 41 of 58 and LM at least 49. The files give 36 and 42, so the three unreleased sessions cannot explain the gap. The notebook does not discuss this.
11. **[does not affect a conclusion]** S[0]: the fig4b block does not mention DANDI:000713.
12. **[does not affect a conclusion]** Claims file: fig4b-behaviour-performance has `data: dataset` but lists no dataset. In the passages I compared, I found no misreading of the paper.

**Helper functions tested on synthetic input, no fault found**
- `ccg_peaks` recovered planted lags of 4 ms and 0 ms and matched a brute-force calculation. It gave no false peaks in 1,770 independent pairs.
- `rf_pvalues` gave 1.2% below 0.01 on null data and detected all tuned units.
- `modulation_index`, `first_spike`, `fit_exp`, `rf_area` and `ds` behaved as expected.
- The printed DS matrix gives r = 0.794 and THS = 0.772, matching the notebook.

I found no train/test leakage: no decoder is trained here.

## C. What I could not check

- **The paper's code.** It was outside my materials, so I did not confirm that the notebook's descriptions of it are right (both-direction offsets, `autocorr2D`, the 1e-5 added to p, the hierarchy scores). Printing the cited lines would allow it.
- **Sensitivity to the 26th mouse.** Leave-one-out ranges for the peak counts, the five neighbour p-values, ed7a, ed7c and fig2f would show it.
- **Which gaze product the paper used.** The number of mice and frames dropped by each, with the distribution per mouse, would help.
- **Origin of the authors' latency table.** Agreement of `tfs_csv` with the 250 and 500 ms windows, and by flash colour, would help.
- **Power of the spontaneous test.** Peaks per area pair, and the grating correlation after subsampling to the same number of peaks, would show whether an effect was detectable.
- **ed7d without the diagonal.** The correlation over 15 pairs was not printed.
- **Raw spike data.** I did not re-run the notebook, so its outputs are taken as executed.
