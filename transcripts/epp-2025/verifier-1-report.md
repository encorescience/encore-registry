## A. Outcomes

No claim is treated as blocked. The claims file has 63 ids: 62 are tested in the main notebook and figs3d in the control-study notebook. My outcomes are 37 reproduced, 20 partially_reproduced, 6 not_reproduced and 0 blocked. Numbers in brackets are cell indices of the main notebook. "Single" and "voxelwise" are the two BOLD baselines.

| Claim | Outcome | Reason |
|---|---|---|
| table1-gm-baseline-values | reproduced | All five means are within tolerance under all four readings [30]. |
| fig2a-pls-first-latent-variable | partially_reproduced | BOLD, CBF, T2* and CMRO2 have P ≤ 0.0007. CBV has P = 0.049 (exact 0.0488), not < 0.001 [32]. |
| fig2b-calc-positive-canonical | reproduced | 0.36 / 6.50 / 3.07 and n = 2.12 as the ratio of medians. The voxelwise n-ratio (1.11) fails [35]. |
| fig2b-calc-negative-near-zero | reproduced | BOLD −0.262, 73% of the positive amplitude, CBF −0.86, CMRO2 +0.49 [37]. |
| fig2c-native-calc-positive | reproduced | P = 5e-8 and 2e-5. All values are in with stored masks, median, ROI-first BOLD and 1/0.75 scaling. With the author's own GLM masks the absolute CMRO2 change is out [40]. |
| fig2c-native-calc-negative-none | partially_reproduced | CBF P = 0.17 and CMRO2 P = 0.74, but OEF rises with P = 0.019 (n = 39) [42]. |
| fig2c-no-negative-cbv-t2star | not_reproduced | T2* falls with P = 0.0007. CBV P = 0.11 (n = 9) [44]. |
| tables1-oef-falls-calc-positive | reproduced | −0.0119 and −3.23%, P = 8e-10 (stored masks) [46]. |
| fig2d-cluster-counts | not_reproduced | No reading gives 8 and 9. Fused counts are 11 and 6–9 with the code's sizes, and 2–3 and 0 at 1,000 voxels [56]. |
| fig2d-cmro2-in-clusters | partially_reproduced | About half the positive clusters rise (5 of 11), but one negative cluster falls in every single-baseline run with the code's sizes. Both parts hold only in some voxelwise runs [58]. |
| fig2d-auditory-clusters-opposed | reproduced | Both clusters rise in 9 of 10 baseline and seed runs. In the main run (single, seed 0) the right one has a CI of −0.44 to 10.45 [60]. |
| figs1-glm-masks-confirm | not_reproduced | CBF against CTRL is −1.12 to −1.46, outside ±1. All four printed values are out under every correction. Only CMRO2 is near zero [62]. |
| figs2c-calc-rest-positive | partially_reproduced | Tests hold and values are in (1.04 / 10.1 / 6.4). The size comparison fails in negative masks: CMRO2 −0.15 against +0.79, T2* −0.32 against −0.41 [48]. The criterion has no exact category for this. |
| figs2c-calc-rest-negative-none | reproduced | CBF P = 0.076, CMRO2 P = 0.41. At z < −3.1, CBF P = 0.036 [50]. |
| figs2-pls-other-contrasts | reproduced | Every P = 0.00033 [64]. |
| figs2g-mem-positive | reproduced | 0.525 / 6.00 / 5.32, P ≤ 0.00016 (stored masks, median). Own masks are out [52]. |
| figs2g-mem-negative-none | reproduced | CBF P = 0.25, CMRO2 P = 0.81. BOLD is −0.354 (voxelwise) [54]. |
| figs5-semiquantitative-calc-negative | partially_reproduced | Both semi changes are positive (1.20, 0.75), but 1.7 and −0.6 are missed [66]. |
| figs2h-conjunction-voxels | partially_reproduced | At most 4 of 6 values are in. The pattern holds with semi CMRO2, not with full [68]. |
| figs2f-mem-positive-in-dmn | reproduced | DMN share 54.7% / 53.7%. CALC BOLD in the DMN is −0.19% [70]. |
| figs3a-cbf-peak-range | reproduced | Legend range with a 5 mm diameter: −10.9 and +30.9, mean n 1.47 against 1.34, in every seed. The text's −9 is missed. With a 5 mm radius and BSR ranking the mean n order reverses [73]. |
| figs3b-negative-cbf-pattern-pet | reproduced | 8 of 13 peaks are below zero, which meets the criterion's assumed measure. This is weak: chance P = 0.051 [75]. |
| figs3b-cbf-decreases-more-localized | reproduced | 4,024 against 7,825 voxels; in the DMN 2,538 against 5,204 [77]. |
| figs3c-oef-homogeneity-pet | partially_reproduced | The mean agrees (0.411 against 0.40). Homogeneity does not: VIS is +15%, VAN −10%, and 23% of regions are within 5% [79]. This is my judgement, as the criterion sets no limit. |
| figs3d-bold-stable-3min | partially_reproduced | Stability holds (last/middle ≥ 0.93). CALC-positive is 0.31–0.41 against 0.60 in every reading (control notebook [10]). |
| figs3e-cbf-stable-6min | reproduced | Half-to-half differences are at most 3.4% [81]. |
| fig3c-discordant-shares-calc | partially_reproduced | Negative 61.6% is in; positive 23.9% is out [85]. |
| fig3c-discordant-share-dmn | reproduced | 59.9% against 61.6%, a −2.8% difference [87]. |
| fig3c-no-amplitude-preference | partially_reproduced | The top quartile holds 21.6–22.0%, below 22.5%. The largest count ratio is 1.30 [89]. |
| fig3c-no-spatial-preference | reproduced | Every network and hemisphere has at least 437 discordant voxels. Shares differ widely, 19–63% [91]. |
| figs4-discordant-shares-other-contrasts | partially_reproduced | CALC-REST 32.8 / 55.8 is in; MEM 7.4 / 43.5 is out [93]. |
| abstract-forty-percent-discordant | reproduced | 37.4% under reading (a) only. Readings (b) and (c) give 33% [95]. |
| fig3d-concordant-n-ratios | partially_reproduced | By medians 1.72 (out) and 1.51 (in). Both exceed 1 [97]. |
| fig3d-discordant-small-cbf | reproduced | CBF 1.6 against 7.8 and −1.2 against 3.5. BOLD ratios are 0.93 and 0.94 [99]. |
| figs6-replication-discordant | not_reproduced | 35.3% and 53.2%, both out in the main reading. The code's 60% limit brings only the positive share in [110]. |
| figs6-replication-n-ratios | partially_reproduced | Positive 1.77 is in; negative 1.43 is out. Both exceed 1 [112]. |
| figs6-replication-small-cbf | reproduced | 0.80 against 9.64 and −3.29 against 5.77 [114]. |
| figs6-replication-pls | reproduced | CBF P = 0.031, CMRO2 P = 0.067, stable over seeds [116]. |
| figs7-davis-parameters | reproduced | Alpha 0.374 / 0.381, M 11.4 [105]. |
| figs7-davis-discordant | reproduced | 38.6% and 69.3% [107]. |
| fig3b-positive-voxels-above-unity | reproduced | 81% of positive voxels are above the line, 39% of negative [101]. |
| figs8-control-masks | partially_reproduced | (c) with full CMRO2 and (d) pass. (b) fails at 6.9% positive, and (c) with semi fails [103]. |
| fig4a-voxel-classes | partially_reproduced | One direction: mixed 64%, concordant 35%, discordant 2%, so the order holds. In both directions (code and legend) concordant is largest [120]. |
| fig4b-voxel-class-location | partially_reproduced | Two of three classes hold in the one-direction reading, one in the other. Discordant-only voxels are never mainly in the VAN [122]. |
| fig4b-concordant-only-canonical | reproduced | By medians 1.73 and 1.53, just inside the 1.5 bound [124]. |
| fig4b-discordant-only-not-canonical | reproduced | CBF is smaller for both signs and n < 1 in every reading [126]. |
| fig4b-mixed-voxels-cbf | reproduced | Both directions: n 1.83, CBF when BOLD falls P = 0.26. One direction: CBF is +1.9% with P = 6e-38 [128]. |
| fig4b-mixed-voxels-cmro2-rises | partially_reproduced | Both rises are significant, but the ratio is 0.44 (at most 0.86) [130]. |
| fig4c-baseline-oef-order | reproduced | 0.406 > 0.357 > 0.289, both at the P floor, in the both-direction reading only [132]. |
| fig5a-task-involved-shares | not_reproduced | At most 2 of 3 shares are in. Discordant is 13.5–18.1% against 22%. The criterion has no partial outcome [136]. |
| fig5a-baseline-correlations | reproduced | All bounds hold with the code's limits. Without them r for CBF is 0.11 in uninvolved voxels [138]. |
| fig5-baseline-regression-concordant | reproduced | 5 of 5 with joined lists and the code's limits [141]. |
| fig5-baseline-regression-discordant | reproduced | 5 of 5 with voxelwise joined lists and the code's limits, a reading that also passes for concordant voxels [143]. |
| fig5-baseline-oef-dominates | reproduced | Bounds hold in both models with the code's limits, never without them [145]. |
| fig5-discordant-lower-baseline-cmro2 | reproduced | Lower in 120 of 120 readings and seeds, −5.8 to −9.8% [147]. |
| fig5b-baseline-differences | partially_reproduced | All three tests have P < 0.001 in the stated direction. CBV is 1.73% (out), and no reading has all three in [149]. |
| fig5c-external-qsm | not_reproduced | Lower by 0.0001, P = 0.22–0.78 [151]. |
| fig5c-external-venous-density | reproduced | 0.399 against 0.372, P = 0.0005 after smoothing. Not robust to sampling (B4) [153]. |
| fig5d-cmro2-cbf-correlation | reproduced | 0.898 and 0.491 (40 subjects, no filter) [156]. |
| fig5d-cmro2-oef-correlation | reproduced | −0.372 and 0.605 (40 subjects, both filtered) [158]. |
| fig5d-cmro2-cbv-correlation | reproduced | −0.030 and −0.445 (own voxelwise CBV, single baseline, no filter). Other readings miss [160]. |
| fig5-task-regression-concordant | partially_reproduced | 4 of 6 values are in. CBF has 88% of explained variance; the OEF share and intercept are out [163]. |
| fig5-task-regression-discordant | partially_reproduced | 5 of 6 values are in. OEF has 57%; the intercept 1.53 is out [165]. |

## B. Problems

1. **[affects a conclusion]** Cell 48, figs2c-calc-rest-positive. The "larger vs REST" column tests `x < y` in negative masks, which is a signed comparison. The criterion asks for larger in size. CMRO2 (−0.15 against +0.79, and against +0.35 in the same 30 subjects) is printed True and should be False.
2. **[affects a conclusion]** `native`, `load_subject`. Positive masks come from the deposited z maps and negative masks from the author's own GLM, because the stored maps have no negative values.
   - The two GLMs agree poorly: median Dice is 0.41 for CALC and 0.30 for MEM [20].
   - Own-GLM BOLD falls are larger than the paper's with ROI-first BOLD (−0.41 against −0.34).
   - The OEF and T2* results in negative areas rest on this substitute GLM. It uses home-made motion estimates and tissue signals, and AR(1) rounded to 0.05.
3. **[affects a conclusion]** Cell 44. The follow-up T2* test in 23 subjects (P = 0.064) should not soften the T2* result.
   - It drops 16 of 39 subjects with a cut of r ≥ 0.35 that is the author's own.
   - That cut uses the unsmoothed r over stored z > 0, not the smoothed r that flagged four subjects in cell 20.
   - The higher P may simply reflect the smaller sample.
4. **[affects a conclusion]** Cell 153, venous density. Smoothing before sampling is the author's choice, with no source given in the notebook. With nearest-voxel sampling the joined-list reading gives P = 0.038 (single) and 0.85 (voxelwise), which would not be "reproduced". The paper says only "downsampled to 2-mm". The claims file says FSL flirt, and blurring when downsampling is, as far as I know, its default.
5. **[affects a conclusion]** `load_control`, figs3d. The 480 s high-pass cutoff replaces the paper's 100 s. That is reasonable for 3-min blocks and is stated in the code. There is also no grey-matter mask, no distortion correction and no CSF or WM regressors. The low CALC-positive amplitude may come from this pipeline and not from the data.
6. **[affects a conclusion]** `load_subject`, `semi`. Semi CMRO2 for CALC-REST is always computed by the author, while the CTRL contrasts use stored maps. The author's maps correlate with the stored ones at 0.73–1.00 (medians 0.88–0.93) [4]. CALC-REST positive (32.8%) passes its lower bound of 32.4% narrowly.
7. **[affects a conclusion]** `fuse`, cells 56 and 58. The 6 mm same-network rule implements the claims file's second fusion reading. The code's fusion list was not applied, and the notebook does not say so. Region counts (13–14 and 7–10) do not match the code's 12 and 11, so the list could not apply directly.
8. **[does not affect a conclusion]** sub-p067 is left out of the native-space tests and the single-baseline PLS (n = 39, CBV n = 9). The notebook says its preprocessed BOLD is missing, but not that its raw BOLD and events file are in the archive, which I confirmed. The author realigned raw data for the control study and could have tried it here.
9. **[does not affect a conclusion]** `segment_gm`. Grey matter for 17 subjects is a home-made three-class segmentation at a 0.7 threshold. It is described only in the helper's docstring, which says 16 subjects and gives a Dice of 0.80–0.86 that no output shows.
10. **[does not affect a conclusion]** Cell 81. The criterion names group masks as a second reading, and only native masks were run. The pCASL series also align poorly with the stored CBF in some cases (r from 0.10). Differences are far below 10%.
11. **[does not affect a conclusion]** Cell 2. Voxels with baseline signal below 10% of the median are dropped (394–2,818 per subject). This is stated in a comment but has no source and no run without it.
12. **[does not affect a conclusion]** Cell 107. Davis maps use alpha 0.38, the nearest grid value to the fitted 0.374. Shares at 0.34 and 0.38 both pass.
13. **[does not affect a conclusion]** Cells 128 and 130. Tests over voxels treat neighbours as independent. This follows the criterion, but the tiny P values carry little weight.
14. **Claims file.** All quotes match the paper's text, and I found no misreading that changes a test. Two criteria leave gaps: figs2c-calc-rest-positive has no outcome for "tests and values hold, comparison fails", and fig5a-task-involved-shares has no partial outcome.

**Checks that passed**
- On synthetic data, `PLS` was not anti-conservative under the null, and its bootstrap ratio tracked t (r > 0.999).
- `regress` matched pingouin's coefficients and relative importance.
- `semi` matched equations 2–4, and the Davis inversion returned the input value.
- `clusters`, `glm`, `perm_median` and `Realign` behaved as expected.
- There is no train/test split, so leakage does not arise. The paper states no chance level for a selection.

**Archive**
- The API lists 38,692 files for 2.0.7, matching the notebook.
- It has no confounds files and no second-level maps.
- It has 99 first-level maps and no derivatives for the control study.

## C. What I could not check

1. **Segmented grey-matter masks.** I could not judge their quality or effect. A per-subject Dice table, and the native tests in the subjects with stored maps only, would show it.
2. **Own GLM against the paper's.** Native negative-mask results with a standard tool (nilearn), and a count of voxels shared with the stored positive masks by subject, would show whether the OEF and T2* changes depend on the GLM.
3. **Semi CMRO2.** Discordant shares for CALC-CTRL and MEM-CTRL using the author's own semi maps throughout would show how far cell 93's CALC-REST shares depend on them.
4. **Control study.** Amplitudes restricted to grey matter, and with the 100 s filter, would show whether the low CALC-positive value is a pipeline effect.
5. **Replication registration.** The helper says it does not repeat exactly. Shares from two or three repeated registrations would give the spread.
6. **Outside inputs.** I did not check the Shulman coordinates, the Hyder values, the VENAT and Glasser files, or the paper's code repository against their sources.
7. **Figures.** I worked from the notebook's text outputs and did not view its plots or the supplement's figure panels. Panel-only values, such as 54% in Fig. S2f and the shares in Fig. S8, are taken from the claims file.
