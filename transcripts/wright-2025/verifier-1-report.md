## A. Outcomes

I checked the notebook, `gapdet.py`, the claims file, the paper and the archive's file list and metadata. I did not download any data files or re-run the notebook. Unless noted, outcomes use the main settings: S1, C1, R1, T1, 5 MAD, mouse 1465 left out.

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-startle-group-effect | reproduced | KW p = 0.019 (cell 24). Significant in 7 of 8 readings. With 1465 included, S1/C1 gives p = 0.057. |
| fig1b-ketamine-raises-startle-5xfad | reproduced, conditional on dropping 1465 | p = 0.006, eta2 0.109, Ket larger, p45 values overlap (cell 26). With 1465, p = 0.040, which is only partial. |
| fig1b-wt-startle-not-significant | reproduced | p = 0.085, above 0.0125, with Ket smaller (cell 28). |
| table1-startle-genotype-age-interaction | reproduced | SRH p = 0.013 and genotype p = 0.68. The WT mean rises from 257 to 726, while 5XFAD goes from 350 to 339 (cell 30). |
| fig1b-saline-startle-decline | reproduced | (a), (b) and the Ket condition hold in all 8 readings (cell 32). Support is weak: 3 of 7 Sal mice rise, and the signed-rank p is 0.94. |
| fig1cd-short-gaps-no-effect | reproduced | None of the eight tests is significant; the smallest p is 0.094 (cell 34). |
| fig1e-256ms-group-effect | reproduced | p = 0.0003 (cell 36). |
| fig1e-256ms-5xfad-deficit-worsens | reproduced | Genotype p = 0.00015 and SRH p = 0.010. The WT minus 5XFAD gap grows from 1.5 to 26.1 points (cell 38). |
| fig1e-256ms-no-ketamine-effect-5xfad | reproduced | p = 0.11 (cell 40). |
| fig1e-256ms-wt-treatment-difference | partially_reproduced | p = 0.127 (C2 0.054), so the test fails. WT-Ket is lower at p45, 65.5 against 69.0, so that part holds (cell 42). |
| fig1f-chronic-body-weight | blocked (data_missing) | No weights are deposited (see below). |
| fig2-no-plaques-in-wt | blocked (data_missing) | All 24 histology mice are 5XFAD. |
| fig2-chronic-no-effect-actx | reproduced | None of the nine tests is significant; the smallest p is 0.110 (cell 64). Treatment p stays at or above 0.11 at every threshold. |
| fig2d-chronic-larger-plaques-prnc | not_reproduced | Treatment p = 0.48 and KW p = 0.66. No threshold gives treatment p below 0.33 (cell 66). |
| table2-chronic-prnc-coverage-density | reproduced | Treatment p = 0.95 and 0.66 (cell 68). |
| fig3b-acute-startle-no-effect | not_reproduced | WT-Sal falls from baseline to post, SR p = 0.036, exact 0.039 (cell 44). The criterion makes any significant SR test a failure. S2 gives 0.050. |
| fig3c-acute-256ms-genotype | partially_reproduced | Genotype p = 0.017 with 5XFAD lower, but KW p = 0.069 (cell 46). |
| fig3c-acute-32ms-genotype | not_reproduced | p = 0.060, right direction. The criterion has no partial level (cell 48). |
| fig3c-acute-no-change-long-gaps | reproduced | The smallest of eight p values is 0.173 (cell 50). With 4 mice, 5XFAD-Sal could never reach p < 0.05. |
| fig3c-acute-4ms-improves | reproduced | Means rise in all four groups; WT-Ket p = 0.043 and WT-Sal p = 0.025 (cell 52). Under T2, WT-Ket is 0.062, which would be partial. |
| fig3d-acute-body-weight | blocked (data_missing) | No weights are deposited. |
| fig4-acute-no-treatment-effect-actx | reproduced on the printed output, **provisional** | Treatment p = 0.39, 0.20 and 0.67 (cell 70). Mouse 2013's layers are inverted (B1), and correcting that could make density significant. |
| fig4-acute-sex-effect-actx | not_reproduced | Middle image: sex p = 0.117 and 0.175, KW p = 0.34 and 0.21 (cell 72). This is fragile: three thresholds, and the "all images" variant, give at least one sex p below 0.05. |
| fig4-acute-prnc-no-effect | reproduced | The smallest of nine p values is 0.175 (cell 74). |
| acute-plaque-power-analysis | blocked (methods_underspecified) | The method, power and alpha are not in the paper. The notebook's readings give 53, 108, 23 and 48 mice, none within 62 ± 6.2 (cell 76). |
| fig5a-chronic-p120-startle | reproduced | eta2 = 0.182 and acute p = 0.83 (cell 54). Only S1/C1 without 1465 falls inside tolerance; the other seven readings give 0.108 to 0.245. |
| fig5a-chronic-ket-matches-acute | reproduced | SE overlap, MW p ≥ 0.23, and chronic Sal lowest in every reading (cell 56). |
| fig5bc-chronic-better-4ms | partially_reproduced | Chronic is higher, but R1/C1 gives p = 0.055. R2 gives p = 0.0001, and R1 with 1465 gives 0.043 (cell 58). R1 is the reading the claims file favours. |
| fig5bc-genotype-trend-acute-only | not_reproduced | At 256 ms acute mice show p = 0.083, but chronic mice show p = 0.009, so (b) fails. (a) and (c) show no acute trend (cell 60). |
| fig6a-chronic-actx-correlation | partially_reproduced | Both are negative with p < 0.05. r2 = 0.384 for size is within tolerance; 0.403 for coverage is not (cell 80). |
| fig6b-acute-actx-correlation | not_reproduced | No pair is significant under any reading or threshold (cell 82). |
| fig6c-acute-prnc-correlation | not_reproduced under R1 | Two of six pairs are significant, and three are needed (cell 84). R2 gives three, and 8 and 12 MAD give four, which would be partial. |
| table5-chronic-prnc-no-correlation | reproduced | The smallest of 12 p values is 0.302 (cell 86). One threshold, 10% over background, gives 0.012. |
| ketamine-no-effect-on-correlations | blocked (methods_underspecified) | The paper names no test, and the groups are 6 and 4 mice in the acute data. See B6. |

**Blocked claims, checked on the archive**
- **Weights:** 002175 has 2272 assets. No asset's metadata mentions weight, and the subject fields are only age, sex, strain, species, genotype and identifier. Cell 8 finds no weight field in any processed file. Neither weight claim can be tested in part.
- **WT sections:** `participants.tsv` in 002037 lists 24 mice, all 5XFAD+/-. The claim cannot be tested in part.
- **The two methods_underspecified claims:** the data exist and the notebook shows calculations for both. The block concerns the paper's method, not the data.

## B. Problems

1. **[affects a conclusion]** `cortex()`, cell 19: the cortical layers of mouse 2013 (acute, saline, male) are inverted.
   - **Cause:** `cortex()` takes the largest dark region as the outside of the brain. For this mouse it chose dark tissue on the white-matter side.
   - **Evidence:** in the cell 19 figure, the 50% and 100% depth curves lie a constant 533 and 1066 um from that patch. The printed maximum thickness is 1065 um, against a median of 774. A synthetic image with a large dark area on the white-matter side reproduces the failure.
   - **Effect on the values:** the "deep layers" of 2013 are its superficial half, and tissue beyond the cortex enters its all-layer value.
   - **Effect on fig4 treatment:** counting outlines on the figure gives about 84 plaques per mm2 in the region used and about 174 in the true deep region. Using densities read off the cell 62 plot, treatment p moves from 0.20 to 0.055, or to 0.033 if the corrected value exceeds about 176. My estimate is too coarse to say which side it falls on.
   - **Effect on other claims:** the middle-image sex tests stay non-significant for any corrected value. For fig6b (R3, R1), changing any one saline mouse's coverage never brought a coverage correlation below p = 0.05; I did not test density. The power-analysis inputs and the 6B rows of cell 88 also change.
   - **Fix:** correct the mask, rerun, and check every image, including the side images.

2. **[affects a conclusion]** Cells 6, 7 and 26: mouse 1465 was excluded after the results were seen.
   - The exclusion is disclosed and reasonable. It is the only chronic 5XFAD mouse without histology, the sex count then matches the Methods, and the group means match Figure 1.
   - Matching to Figure 1 is partly circular as support for Figure 1 claims.
   - It decides fig1b-ketamine (reproduced or partial), fig5a-chronic-p120 (eta2 0.182 or 0.108) and fig5bc-4ms (0.055 or 0.043). Each conclusion should say so.

3. **[affects a conclusion]** `SECTIONS`, cells 12 and 18: regions were chosen by eye.
   - ACtx is "the middle 100X image", supported by a comparison for two mice that is described but not shown. PRNc is every whole 200X pontine field, with no boundary applied, although the paper aligned regions to the CCFv3.
   - The fig4 sex effect depends on this choice: sex p is 0.117 for the middle image and 0.016 for all images.
   - The PRNc claims (fig2d, fig6c) carry the same uncertainty.

4. **[affects a conclusion]** `_objects`, cells 18 and 20: automatic thresholds replace manual outlining.
   - The substitution is unavoidable and is stated, with eight thresholds run. The main one gives deep-layer coverage of 1.9 to 5.4% by layer and sizes of 160 to 338 um2. The paper's pooled deep values are 6 to 9.5% and 450 to 495 um2.
   - Outcomes change with threshold for fig4-sex, fig6a (3 of 8 give "not" under R3), fig6c and table5.
   - A miss on fig2d is therefore weak evidence against the paper.

5. **[does not affect a conclusion, as far as I can tell]** `_cortex_job`, cell 19: some outlined objects are not plaques. Elongated, vessel-like shapes are outlined in the superficial cortex of 2007, 2008 and 2013. There is no shape criterion.

6. **[does not affect a conclusion while blocked]** Cell 88: the output is not uniformly "no effect". For PRNc density, 256 ms gives p = 0.028 (Fisher) and 0.009 (interaction), and 32 ms gives 0.054 and 0.040. These are uncorrected, with 6 and 4 mice. The write-up must not cite this cell as support for the claim.

7. **[does not affect a conclusion]** `cortex()`: depth is measured to the nearest visible outside pixel. Where the pia leaves the frame (1975 and 2008, lower right), the layer curves bend and layers there are misassigned.

8. **[does not affect a conclusion]** Cell 10: 12 of 23 acute mice had baseline at p123, not p119. For them the R2 "p120 session" is p124. The ages are printed, but the consequence for R2 is not stated.

9. **[does not affect a conclusion]** Cell 11: nine mice are recorded as "Cdh23 hom". The paper excluded one Cdh23 homozygous class, and the notation is ambiguous. The notebook prints the counts but neither discusses them nor tests sensitivity.

10. **[does not affect a conclusion]** Cell 18: two statements cannot be checked from the notebook, that the 5 MAD threshold was set before any group comparison and that the scale was measured on Figure 2A. The scale is plausible: the archive's stated 0.3225 um divided by a 0.63x camera adapter gives 0.512 um, close to the 0.519 used. The adapter is my inference.

11. **[does not affect a conclusion]** Sample sizes differ from the paper: acute 23 against 29 mice, chronic WT 16 against 19, acute histology 10 against 13. The near misses (fig3c-256 KW, fig3c-32, fig6b, fig6c) should be reported with this loss of power.

**Checks that passed**
- Stored and recomputed gap detection agree exactly, and `startle_area` matches the rectified 0 to 100 ms trace within 0.1%.
- Acclimation and baseline selection, period assignment, pairing and alpha levels follow the claims file.
- On synthetic inputs, `mann_whitney` and `signed_rank` returned the expected values, and `scheirer_ray_hare` had a 5.7% false positive rate under the null.
- No model is trained, so leakage does not apply.
- I found no misreading of the paper in the claims file that changes a criterion.

## C. What I could not check

1. **The corrected result for mouse 2013.** Needed: a fixed mask, then cells 62 to 88 rerun, with a per-mouse table of thickness, deep-layer area, coverage, density and size.
2. **Layer assignment in the 46 side images** behind the "all images" variants. Needed: the cell 19 overlay for positions 0 and 2.
3. **ACtx placement.** Needed: each 100X image outlined on its 12.5X overview, and the Figure 2A comparison for 1403 and 1484.
4. **PRNc placement and field splitting.** Needed: the pontine fields outlined on the overviews, and all 105 fields displayed. Only the first field per mouse is shown.
5. **The 200X scale of every pontine field.** Cell 16 tests one image per mouse. Needed: the registration ratio for each field.
6. **Segmentation accuracy.** Needed: agreement with hand outlines on a few images.
7. **Body weight inside the raw NWB files.** I checked only their archive metadata. Needed: a listing of the raw files' subject and lab metadata fields.
