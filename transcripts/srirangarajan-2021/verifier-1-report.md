## A. Outcomes

The claims file has 28 claims. My outcomes are 21 reproduced, 5 partially reproduced, 1 not reproduced and 1 blocked. No attempt record was supplied, so I could not compare counts with one. The paper states no chance level for any selection.

| Claim | Outcome | Reason |
|---|---|---|
| fig1-nacc-single-vs-multi | reproduced | Weighted means are 2.390 and 0.640, with t(42) = 4.16 and p = 0.00016 (cell 68). |
| fig1-mpfc-single-vs-multi | reproduced | The values are 1.469 (all rows) and 0.441, both within tolerance (cell 70). |
| fig2-publication-bias | reproduced | With fixed effects, z = 7.55 and 19.50, and the difference is significant under both readings (cell 72). The printed z values are not recovered. With mixed effects the single-band association is not significant (p = 0.20). |
| meta-brand-field-strength | reproduced | Brand p = 0.962 and field p = 0.802 (cell 74). The printed F of 2.15 is not recovered, as the claims file foresaw. |
| meta-peak-location | blocked (data_missing) | See the note below the table. |
| meta-age-trend | reproduced | Means are 1.905 and 2.507, p = 0.078 (cell 76). |
| meta-covariates | reproduced | r = -0.420, -0.313 and 0.360, all with p < 0.05. Voxel size has p = 0.25 (cell 78). |
| table3-ancova-band | reproduced | Band has F = 7.64 and p = 0.009. Every other term has p > 0.2 (cell 80). |
| meta-mb-factor | reproduced | Pearson r = -0.404, p = 0.281 (cell 82). |
| fig3a-nacc-effect-size | partially_reproduced | The test holds (t = -2.20, p = 0.029), but d is 2.97, 2.04 and 2.42: outside tolerance and not in order (cell 25). The criterion has no branch for this case (B1). The result is fragile: p = 0.051 with the O9 b mask, and the test fails at one of five alignment seeds. |
| fig3a-mpfc-effect-size | partially_reproduced | On the criterion's main contrast, p = 0.75 and d is highest at MB1. The d values are 0.08, -0.43 and -0.15, so there is essentially no outcome effect to compare (cell 28, B2). |
| fig3a-control-vois | partially_reproduced | AIns (p = 0.25) and M1 (p = 0.12) hold. V1 falls with multi-band factor (t = -3.50, p = 0.001). Only 7 of 9 d values exceed 1.5 (cell 30). |
| order-effects | reproduced | With O5 b, AIns has t = 2.10 and p = 0.036, and the other four have p > 0.17 (cell 32). With O5 a, AIns has p = 0.061. It needs the scan order taken from OSF (B5). |
| fig3b-single-band-responses | reproduced | Four VOIs have p ≤ 0.0001. The MPFC passes only with O3 c, hits minus misses (p = 0.006). It fails for +$5 minus +$0 (p = 0.84) and for hits only (p = 0.10) (cell 34, B3). |
| tables2-nacc-activity | not_reproduced | One of six values is within tolerance under every reading and seed (cell 36). |
| figs1-high-frequency-peak | partially_reproduced | The peak is at 0.976 Hz at MB4 but 0.369 Hz at MB8. Single subjects number 6 and 2, where 6 and 3 are needed (cell 38). |
| figs3-filtering-no-effect | reproduced | The filter has p ≥ 0.858 in all VOIs on the deciding reading, and p > 0.27 on the others (cell 40, B8). |
| figs3-scan-effect-persists | reproduced | NAcc has t = -2.40, p = 0.016. V1 has t = -4.00, p = 0.0001 (cell 42). |
| fig4-mean-and-sd-lower | reproduced | Brain-average mean and SD are lower at MB4 and MB8 (all p < 0.0001), in 94 to 100% of voxels (cell 46). The SD result reverses under O7 b. |
| fig4-tsnr-subcortical | reproduced | All NAcc voxels are significantly lower, against 20 to 24% in V1 and 3% in M1 (cell 48). About 30% of the brain is also lower, and no MPFC voxel is. |
| figs4-downsampled-tsnr | reproduced | The NAcc share is 0.76 and 0.88, against at most 0.04 in V1 and M1. The VOI tests have p < 0.0001 (cell 50). |
| fig4-nacc-coefficient-not-lower | reproduced | No surviving cluster overlaps the NAcc in the Z or coefficient maps (cell 52). This is weak evidence: mean Z falls from 1.11 to 0.70, with p = 0.18 and 0.11. |
| fig4-residual-sd-larger | reproduced | NAcc residual SD rises from 0.43 to 1.09 and 1.17. The NAcc share is 0.96 and 1.00, against 0.57 to 0.74 in the control VOIs. Reading (b) agrees (cell 54). |
| fig5-mediation-paths | reproduced | t = -3.41, -8.14 and 4.79, all p ≤ 0.001 (cell 58). |
| fig5-direct-effect | reproduced | t goes from -3.41 to -0.09, p = 0.93 (cell 60). |
| fig5-acme | reproduced (fragile) | The effect is -0.074 with p = 0.012. The share is 96.8%, just under the 97.394% limit, and the direct effect has p = 0.93 (cell 62). See B4. |
| figs5-downsampled-mediation | reproduced | Detrended, the effect is -0.063 with p = 0.012 and the direct effect has p = 0.65. Without detrending it fails (p = 0.12) (cell 64). |
| link-osf-subjects | partially_reproduced | 35 of 36 runs match fully. sub-12 at MB8 matches 35 of 37 response times because the OSF table has only 69 trials for it, so 11 subjects pass in full (cell 16). |

**Blocked claim.** I checked four places for peak coordinates:
- The OpenNeuro 1.0.1 listing has 93 files, all images, events and metadata.
- The OSF listing has one meta-analysis file, whose header has no coordinate columns.
- The text of the supplement does not contain the words "coordinate", "peak" or "Talairach".
- The claims file says Table 2 lacks them too.

No part is testable from the deposits. The coordinates could only be re-collected from the 44 source papers.

## B. Problems

1. **[affects a conclusion]** `judge`, fig3a-nacc-effect-size. The criterion gives "partially" only when the test holds **and** d falls from MB1 to MB4 to MB8. That order never occurs (`in order` is False at all five seeds). The function awards "partially" on the test alone. A code comment admits this, but the markdown I have does not. Read strictly, no branch applies. I accept "partially" because both multi-band d values are below MB1 and the test holds, but it must be stated as a departure. The pairwise MB1 with MB4 test is also not significant (p = 0.21).

2. **[affects a conclusion]** Claims file (M5, O3) and cells 18 and 28, MPFC contrast.
   - The printed MPFC d values are for +$5 hits minus misses, not +$5 minus +$0. I recomputed them from the authors' summary table and got 1.441, 1.091 and 0.881, exactly the printed values.
   - Cell 18 also gets the printed t of -0.37 only with that contrast. The notebook never says that this settles O3.
   - On that contrast the notebook finds p = 0.53 and d of 0.89, 1.04 and 1.04. MB1 is then lowest, not highest, so "partially" rests on the contrast the paper did not use for its numbers.

3. **[affects a conclusion]** Cell 34 and `judge`, fig3b. The MPFC pass uses hits minus misses within +$5 trials, which is not "gain versus nongain outcome". The claims file allows it. The conclusion must say that the contrast as worded shows nothing (p = 0.84). Without O3 c the outcome would be partial.

4. **[affects a conclusion]** Cells 23 and 62, fig5-acme. "Reproduced" depends on random seeds.
   - Four of five alignment seeds give "partially", with shares of 100.5 to 107.6%.
   - One of five mediation seeds is also outside tolerance.
   - O2 b (p = 0.28) and O7 b (p = 0.32) show no mediation.
   - O8 without detrending passes (94.0%), at the first alignment seed only.
   - The robust statement is a significant negative mediated effect with no direct effect. The 88.54% figure is not robustly matched.

5. **[affects a conclusion]** Cells 11 and 32. Scan order for sub-09 and sub-10 comes from the OSF table, not from participants.tsv. The response-time match justifies this well. With the deposited order the AIns effect is not significant (p = 0.14 and 0.10), so order-effects would be only partial.

6. **[does not affect a conclusion]** Cells 7 and 8. The alignment method was changed after results with the first method had been seen. This is disclosed and justified by registration measures. The "own affine" variant is shown for the VOI tests (NAcc p = 0.020), but not for the maps, TSNR or mediation.

7. **[does not affect a conclusion]** Cell 16. The line "subjects whose matched runs are all one OSF subject: 12" counts only fully matched runs, so it hides that sub-12 has two such runs. The criterion's count is 11.

8. **[does not affect a conclusion]** Cell 40. Without the product term, the filter does affect NAcc per-run d (p = 0.020 and 0.0013) and AIns d (p = 0.019). This is not the criterion's model, but it qualifies "no effect". In the product model, the filter term is the effect extrapolated to multi-band factor 0.

9. **[does not affect a conclusion]** `process_run`. The first 12 s (`early`) are copied before slice-timing correction and never corrected, so the O7 b maps mix corrected and uncorrected volumes. They also include non-steady-state volumes, which explains the reversed SD. Only a variant is affected.

10. **[does not affect a conclusion]** `process_run` and `remlfit`. The data are high-pass filtered before the GLM, but the degrees of freedom do not count the removed frequencies. This slightly inflates Z, mostly at MB1, which works against the "not lower" claim.

11. **[does not affect a conclusion]** Cell 21. Agreement with the authors' per-run values is only moderate: r = 0.59 for the NAcc contrast and 0.51 for the MPFC anticipation contrast. Mean left M1 contrasts are about half the published ones. The notebook shows that the statistics are not the cause. The remaining candidates are preprocessing, alignment and masks, and they are not separated.

**Checks that passed**
- `lmm` and `test` match statsmodels in t and likelihood-ratio p on three synthetic sets.
- `epochs` selects 6 to <10 s and 12 to <14 s at both repetition times.
- `slice_time` shifts in the right direction (error falls from 0.20 to 0.001).
- `Motion` recovers a known shift to about 0.01 mm.
- `remlfit` gives null t values with SD 1.03.
- The reversed slice times and the restored sub-10 labels are well supported (cells 10 and 12).
- I found no hard-coded results and no training/test leakage; no claim uses a classifier.

## C. What I could not check

- **Registration to MNI.** The figure in cell 7 shows one slice per run. A per-subject overlap between the T1 or EPI and the template, or a NAcc overlay on each T1, would help, especially for sub-12 and sub-06, where the NAcc moves 3.3 and 2.1 mm between seeds.
- **Source of the NAcc amplitude mismatch.** The published values are lower at every protocol. NAcc time courses from the two sources overlaid, or results without the 3.4 mm regridding, would show whether mask or preprocessing is responsible.
- **Robustness of the ACME share.** A table of every O2, O4, O5, O8 and O9 combination at each alignment seed would show how often it falls within tolerance.
- **Mediation code.** `mediate` was not compared with R's `mediation` package. Running it on the authors' table and comparing with the printed -0.046 and 88.54% would settle this. Cell 18 compares only the path t values.
- **MB4 and MB8 with slice times as listed.** Only MB1 was run that way.
- **Figures 1 to 5 of the paper.** Their images were not supplied, so I made no visual comparison.
