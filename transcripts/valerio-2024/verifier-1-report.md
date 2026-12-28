**Verifier report, round 1: doi:10.1126/sciadv.adi7624, DRYAD:rn8pk0pj5 (version 269976)**

The claims file has 46 claims; the notebook tests 28 and treats 18 as blocked. My outcomes for the 28 are 19 reproduced, 6 partially reproduced and 3 not reproduced. No attempt record was among my materials, so I took the counts from the claims file and the notebook's status table.

## A. Outcomes

### Tested claims

| Claim | My outcome | Reason |
|---|---|---|
| fig1f-icc-csi-stable | reproduced | F = 0.51, df 302, p = 0.675. The smallest adjusted pair p is 0.77 (cell 18). |
| fig1g-mgv-csi-drops-p30 | reproduced | F = 12.58, df 364. P20 is above P30, P40 and P50 (adjusted p ≤ 6e-5), and the later pairs have p ≥ 0.76 (cell 19). |
| fig1h-a1-csi-drops-p50 | reproduced | F = 28.05, df 615. P50 is below P20, P30 and P40 (adjusted p ≤ 2.4e-9) (cell 20). P20 against P30 is also significant (0.029), which the criterion reports without judging. |
| fig1-sequential-maturation | reproduced | All three claims it depends on are reproduced. |
| fig1i-icc-lowest | reproduced | 8 of 8 comparisons hold (cell 22). At P20, F is 47.10 with df 306, against the printed 46.83 and 309. |
| fig1i-a1-against-mgv | reproduced | A1 is higher at P30 (1.5e-4) and P40 (2.1e-6), with no difference at P20 (0.35) or P50 (0.95) (cell 23). |
| figs3-bf-sampling | not_reproduced | CSI correlates with BF at p < 0.05 in 4 groups on the octave scale and 3 in kHz (cell 24). The criterion fails if any group is significant, so the untested BF-to-deviant distance cannot rescue it. |
| fig2a-adaptation-first-trials | reproduced | Holds in 12 of 12 groups under both time axes (cell 25). The summary measure is the claims file's stated assumption. |
| fig2c-deviant-grows-with-standards | partially_reproduced | Reading (a) holds in 12 of 12 groups. Reading (b) holds in 9 of 12 and fails in ICC P20, ICC P50 and MGV P30 (cell 26). The readings disagree, and (b) is closer to "increases with the number". |
| fig2d-standard-flat-within-sequence | partially_reproduced | Reading (a) finds no departure (all position ANOVAs p ≥ 0.25; across ages p ≥ 0.19). Under reading (b), 11 of 12 groups have positions more than 1 SEM from 1 (cell 27). The criterion defines no partial outcome; I use it because the readings conflict. |
| fig3a-spontaneous-stable | reproduced | ANOVA p = 0.94, 0.44 and 0.057, and no adjusted pair is below 0.05. A1 is close to the limit: P40 against P50 has p = 0.0546 (cell 28). |
| fig3c-bandwidth-across-ages | reproduced | ICC P40 exceeds the other ages (0.00015, 0.0052, 0.033), as does A1 P50 (≤ 6.7e-5). No other pair differs (cell 29). |
| fig3b-csi-spontaneous-uncorrelated | not_reproduced | ICC P30 (r = 0.62) and MGV P20 (r = -0.27) are significant (cell 31). The paper's own Table S1 shows the same. |
| fig3d-csi-bandwidth-uncorrelated | not_reproduced | A1 P30 is significant (r = -0.238, p = 0.0013) (cell 32), as in Table S1. |
| tables1-control-coefficients | partially_reproduced | 23 of 36 are within tolerance; 24 could be computed. A1 P20 bandwidth misses (0.058 against 0.051), and the 12 threshold rows are absent (cell 30). |
| fig4c-wn-mgv-unchanged | reproduced | p = 0.97, difference -0.0015 (cell 33). |
| fig4e-wn-a1-prevents-decrease | reproduced | WN is higher (0.443 against 0.330, p = 3.8e-8) and nearer the younger mice under both readings (cell 34). |
| fig4h-oddball-a1-prevents-decrease | reproduced | 0.593 against 0.330, p = 1e-25 (cell 35). |
| fig5d-deep-layers-decrease | reproduced | Deep P50 is below P20, P30 and P40 in every reading. Superficial and input layers show no adjusted difference; the closest is 0.0598 (cell 36). |
| fig5d-exposure-deep-only | partially_reproduced | Both groups differ in deep layers. The t test, which the Figure 5 legend names for exposure, also gives superficial Odd p = 0.011. That pair is n.s. only with 15-pair correction (0.149); with 2 pairs it is 0.021 (cell 37). |
| fig5f-both-cell-types | partially_reproduced | RS holds in full. FS P20 and P30 against P50 fail (0.24 and 0.23, or 0.10 for the claim's pairs). FS P40 against P50 is 0.067 over all pairs, which does not round to 0.06, and 0.034 for the claim's pairs (cell 38). Only reading (b) with the narrower correction gives reproduced. |
| fig5g-both-cell-types-deep | partially_reproduced | Every direction holds, but FS control against WN has p = 0.12, so this is partial under every reading (cell 39). |
| figs6d-genotypes-similar | reproduced | All p ≥ 0.099 over every pairing kept (cell 42). It rests on rebuilt light-off values, with 85 of 101 units at P20. |
| fig6c-a1-silencing-lowers-mgv-csi | reproduced | p = 0.0017, 1.3e-5, 2.9e-4 and 3.9e-4 on the deposited differences (cell 40). P20 has 85 units, not 101, and does not give the printed 0.0001. |
| fig6c-delta-csi-size | reproduced | Means are 0.127, 0.132, 0.146 and 0.157. They rise in order, and the ANOVA has p = 0.945 (cell 41). |
| fig6d-no-maturation-with-light | reproduced | F = 1.60, df 424, p = 0.188; P20 pairs ≥ 0.21 (cell 43). This is reading (a); see problem 2. |
| fig6f-icc-unaffected | reproduced | p = 0.237, and 0.131 with light-on CSI above 0 (cell 44). |
| fig6h-l6-corticothalamic | reproduced, fragile | p = 0.0474 with 69 pairs. With light-on CSI above 0, p = 0.20 (cell 45). See problems 1 and 2. |

### Blocked claims

I checked these against Dryad's file list and the README text held in the DataCite record. The archive has six CSV files and a README. All six hashes match the helper, and 269976 is the only version listed.

| Claim | My outcome | Reason |
|---|---|---|
| figs2a-si-distributions, figs2b-csi-all-units, figs2c-csi-without-si-1 | blocked, data_missing | No SI values are deposited, and no control units with SI at or below 0. |
| figs2de-both-sexes | blocked, data_missing | No sex or animal is given for any unit. |
| fig2a-steady-state-gap-a1 | blocked, data_missing | Figure 2A holds standards only. |
| figs4-exponential-fits | blocked, data_missing | Part of it could have been tested; see problem 4. |
| figs4e-csi-without-first-repetitions | blocked, data_missing | No spikes and no recomputed CSI are deposited. |
| fig3e-threshold-decreases, fig3f-csi-threshold-uncorrelated | blocked, data_missing | The README calls columns 25 to 36 threshold in dB SPL. The values lie on the 0.1-octave tone grid and the file header says BF (cell 6). |
| figs5-wn-properties, figs5-odd-properties, figs5-exposed-csi-uncorrelated, tables1-exposed-coefficients | blocked, data_missing | Only CSI is deposited for exposed mice. |
| figs6b-a1-silencing, figs6e-a1-csi-pv-chr2 | blocked, data_missing | There are no A1 data from PV-ChR2 mice. |
| fig7-reduction-relative-to-a1 | blocked, data_missing | The MGV numerators are available, but the A1 denominators are not. |
| figs7-ear-movement, pupil-snout-unchanged | blocked, data_missing | There are no video or tracking data. |

## B. Problems

1. **[affects a conclusion: fig6h]** Cell 45 pairs light-off and light-on by row without checking alignment.
   - The columns hold 71 and 69 values, and cell 10 shows that rows are misaligned in Figures 6C and 6D of the same file.
   - The positions of the two blanks are never printed. If values were shifted up, the pairs are wrong, and p = 0.0474 leaves no margin.
   - Figure 6F has equal counts, so the risk there is lower, but its pairing is also unverified.

2. **[affects a conclusion: fig6d, fig6h]** The SI reading changes the result.
   - With light-on CSI above 0, fig6d fails (F = 5.00, p = 0.002; P20 against P30 p = 0.003) and fig6h becomes n.s.
   - I follow reading (a) because the deposited light-on columns include values at or below 0, so the authors did not require SI above 0 with light on. A conclusion should state this dependence.
   - The filter used is necessary but not sufficient for reading (b), since one SI can be negative while CSI is positive.

3. **[affects a conclusion if reading (b) is kept open: fig6c, fig6c-delta]** Cells 40 and 41 never run reading (b), although the claims file lists it for both.
   - It could be approximated row by row at P20 and through the cell 42 pairings at the other ages.
   - Dropping units with light-on CSI at or below 0 tends to remove large reductions, so the means and p-values could change.

4. **[does not affect a conclusion]** The notebook calls figs4-exponential-fits fully blocked, which overstates it.
   - Under the claims file's reading (b), resampling tones, the standard fits can be run on the deposited Figure 2A averages. That covers 6 of the 12 tests.
   - The outcome stays blocked, because a partial result needs 7.

5. **[affects a conclusion: fig2c, fig2d]** Only reading (i), dividing within each unit, is run.
   - Reading (ii), dividing group means, cannot be run because only ratios are deposited. The notebook should say so.
   - A mean of ratios with a noisy denominator is biased upward, so a mean above 1 is weak evidence of an increase. Group medians in cell 26 are often 1.0, and ICC P50 is 1 at every position.

6. **[affects a conclusion: fig2d]** The reading (a) ANOVA in cell 27 compares positions 1 to 9 with each other and never with position 0, which is fixed at 1.
   - It cannot detect a drop after the first standard. Medians are below 1 at nearly every position, and ICC P20 is beyond 1 SEM at all nine.
   - It also treats repeated positions of one unit as independent.

7. **[affects how firmly figs6d can be stated]** The light-off values come from the author's own alignment method (`ssa.light_off`, cell 42).
   - On 60 synthetic cases with one inserted row, it always recovered the true alignment. It found none in 60 shuffled cases.
   - At P20, the light-off CSI of about 15 units cannot be recovered. The p of 0.099 therefore covers only 85 units.

8. **[does not affect a conclusion]** The contrast behind "no longer" in fig6d is weak in these mice. In the rebuilt light-off data only P20 against P30 is significant (0.004); P40 has p = 0.13 and P50 p = 0.42 (cell 43).

9. **[does not affect a conclusion]** The "Sidak over 6 comparisons" in cell 37 is inferred from matching one printed p (0.0120), not taken from the paper. It gives superficial Odd p = 0.062, so it should not be used to upgrade fig5d-exposure-deep-only.

10. **[does not affect a conclusion]** The row match between CSI and BF is assumed. The Table S1 match supports it for spontaneous activity and bandwidth only. Five A1 units with BF above 64 kHz break the paper's selection rule and are kept without a sensitivity run. ICC P30 and MGV P20 contain none of them and are significant regardless.

11. **[does not affect a conclusion]** Units from one mouse are treated as independent, as in the paper. No animal identifiers are deposited, so this cannot be examined.

12. **[does not affect a conclusion]** Some statistics differ from the printed ones on the deposited data: the input layer (F = 0.62, df 69, against 0.68 and 64) and Figure 1I at P20.

**Code checks.** Results derive from the loaded files. The printed values typed into the code serve only as comparison targets. On synthetic data `anova` matched SciPy, the Holm-Sidak values in `anova_pairs` matched a manual calculation, and its two-group case matched the t test. Taking Figure 3 columns by position is justified by the unit counts and the Table S1 match. There is no model fitting, so leakage does not apply, and no claim states a chance level.

**Claims file.** I found no misreading in the passages I compared (Figures 2, 5 and 6 legends, statistics, adaptation analysis). I did not re-check every claim against the paper.

## C. What I could not check

- **Pairing in Figures 6H and 6F.** Printing the row positions of blanks in columns 9 to 12, and the result under shifted alignments, would settle problem 1.
- **Reading (b) for fig6c and fig6c-delta.** This needs the paired tests, means and ANOVA restricted to light-on CSI above 0, over all pairings.
- **P20 light-off sensitivity.** Bounds on the p-value for the units missing from Figure 6C would show whether figs6d holds.
- **Position 0 in fig2d.** A one-sample or paired test of positions 1 to 9 against 1, per group, would show whether the drop after the first standard is significant.
- **Standard-response fits.** The tone-resampled fits of the Figure 2A averages would test half of figs4-exponential-fits.
- **CSI, SI, FRA, layer and cell-type assignment.** These are taken as deposited. No notebook output could verify them, because the archive has no spikes.
- **Not done.** I did not open the dataset files, view the notebook's figure images, or read the supplementary PDF's page images.
