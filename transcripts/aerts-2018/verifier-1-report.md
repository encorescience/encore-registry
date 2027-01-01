**A. Outcomes** (31 claims: 27 reproduced, 1 partially reproduced, 3 not reproduced, 0 blocked)

"Rule (b)" is the 3.06 Hz rate tuning of the main notebook. "Rule (a)" is the input-current tuning in `seeds_and_tuning.ipynb`. "Seeds" are the five in that notebook.

| Claim | My outcome | Reason |
|---|---|---|
| link-participants | reproduced | 25 patients and 11 controls. No Table 1 ID is missing, there are no sex, age or group mismatches, and group ages and female counts are identical (cell 17). |
| model-fit-mean | reproduced | Mean is 0.264 (SD 0.086), against 0.33 ± 0.09. Seeds give 0.255–0.288 and rule (a) 0.296. It depends on G sitting at its upper limit (B1). |
| model-fit-tracks-sc-fc | reproduced, fragile | r = 0.816, just under the 0.82 limit. Four of five seeds exceed it (0.821–0.835), so they fail for being too strong. Rule (a) gives 0.763. |
| model-fit-no-group-difference | reproduced | p = 0.554, and ≥ 0.386 over the seeds. |
| model-fit-no-lesion-size-effect | reproduced | p = 0.869, n = 36. |
| fig2-optimization-improves-fit | reproduced | p < 1e-16, and D is above A and B in all 9 readings. F is 35–70, against 6.34 in the paper. |
| fig2-individual-beats-average-parameters | not_reproduced | With one J, D−A = 0.156 and D−B = 0.153, both outside tolerance. Only "A: J per region" gives a partial result (D−A = 0.060). Six readings fail and three are partial. |
| fig2-average-sc-as-good | reproduced | Tukey p is 0.57–0.99 in all readings. |
| fig3a-j-tumor-more-variable | reproduced | Levene p = 0.0007, and both patient SDs are larger. It fails with the neuroparc atlas at thresholds 0.25 and 0.1. |
| fig3a-j-tumor-mean-trend | not_reproduced | Means are higher in both patient groups, but p = 0.041, so the criterion fails. This is borderline: one seed, rule (a) (p = 0.096) and TemplateFlow thresholds 0.25 and 0.1 meet it. |
| fig3b-j-nontumor-no-difference | reproduced | p = 0.399. |
| region-strength-size-correlation | reproduced | r = 0.800 for voxels, pooled. Five of six readings are within tolerance. |
| tumor-regions-larger | reproduced | p ≤ 5.2e-5 in all six readings, and p < 0.006 under all 12 tumor definitions. |
| tumor-regions-similar-connections | reproduced, fragile | The deciding reading (O3 a) gives p = 0.053. Readings (b) and (c) give 0.042 and 0.010. |
| fig3c-corrected-j-tumor-lower | reproduced | p = 0.001 (voxels) and 0.004 (area), with both medians lower. It vanishes with an intercept (p = 0.20 and 0.25) and with the neuroparc atlas. |
| fig3c-corrected-j-tumor-more-variable | reproduced | Levene p = 0.011 and 0.014, and both SDs are larger. |
| fig3d-corrected-j-nontumor-higher | reproduced | p = 0.007 and 0.014, with both medians higher. It vanishes with an intercept (p = 0.97 and 0.99). |
| fig3e-g-no-difference | reproduced | p = 0.441, but it says little because G is at its ceiling (B1). |
| fig4a-cognition-no-difference | reproduced | F = 0.128, 0.352, 0.173 and 0.375, which match the paper's values. |
| fig4b-participation-coefficient-higher-glioma | reproduced | ANOVA p is 0.026–0.042 and Tukey p 0.023–0.033 in all six readings. All five partition seeds agree. |
| fig4b-efficiency-modularity-no-difference | reproduced | All p ≥ 0.244. |
| fig5-g-global-efficiency | **partially_reproduced** | The preset seed meets the criterion (t = −4.36, r = −0.633). The other four seeds give r of −0.42 to −0.59, outside tolerance, though the coefficient stays significant. Rule (a) gives t = −0.63, r = −0.10. |
| fig5-j-nontumor-global-efficiency | not_reproduced | p ≥ 0.120 in all 12 readings. No seed and neither tuning rule gives p < 0.05. |
| j-tumor-not-related-to-efficiency | reproduced | p ≥ 0.709. |
| no-modularity-participation-association | reproduced | All six p values are ≥ 0.05 in every reading; the smallest is 0.132. |
| fig6-reaction-time-j-tumor | reproduced | t = −5.20 and −4.45. It holds without PAT31, for all seeds and for rule (a). |
| fig6-sustained-attention-j-tumor | reproduced, fragile | p = 0.049 (voxels) and 0.009 (area). It holds for all seeds and rule (a), but in only 1 of 12 tumor definitions (voxels). |
| fig6-j-nontumor-no-cognition | reproduced | p ≥ 0.111. Rule (a) with voxel size gives p = 0.022 for reaction time. |
| no-working-memory-association | reproduced | The smallest p is 0.074. |
| tr-simulated-fc-similar | reproduced | 0.972 and 0.956, against 0.97 ± 0.025. |
| modular-decomposition-stable | reproduced | Reading (b) gives 95.8%, inside 90.25 ± 7.47. Readings (a) and (c) fail, but the criterion needs only one. |

No claim is treated as blocked. The archive listing (1,173 files) confirms that the matrices, series and masks are present. No parcellation volumes, tumor-region lists or diffusion scaling factors are listed.

**B. Problems**

1. **[affects a conclusion]** G is pinned at its upper limit (cells 34–35).
   - By my count from the per-subject table, 23 of 36 subjects have G = 2.995 exactly. The notebook reports 32 of 36 above 2.7.
   - All 36 non-tumor J values are at or above the top of the authors' plot axis (1.26–1.55). In my synthetic test, a median J near 1.5 corresponds to G near 1.5.
   - At G = 1.495 the mean fit is only 0.191, which would fail `model-fit-mean`.
   - The G claims (`fig5-g`, `fig3e`) therefore rest on a censored variable. The notebook discloses the ceiling but does not test its effect.

2. **[affects a conclusion]** Rule (a) of O1 is not validly run (`tune`, `_deco`; companion cell 6).
   - It stops at 60 windows per G. At G = 2.41, 33 of 68 regions are off target on average, and rates reach 29 Hz.
   - The mean optimal G is 2.55, so many optima lie where tuning failed. The claims file allows a cut only if every region reaches about 3 Hz.
   - The disagreements on `fig5-g`, `fig3a-j-tumor-mean-trend` and `fig6-j-nontumor-no-cognition` cannot be put down to the reading itself.

3. **[affects a conclusion]** Seed sensitivity is not carried into the main notebook's outcomes (main cell 71; companion cell 4).
   - `fig5-g` and `model-fit-tracks-sc-fc` pass at the preset seed and fail their numeric limits at the other four.
   - The seed runs use a coarser G grid (0.12 against 0.015), so grid and seed effects are partly mixed. At the preset seed, the coarse grid gives the same outcomes.

4. **[does not affect a conclusion]** The step-size check does not cover the range used (cell 33).
   - It stops at G = 1.5 with untuned J, while the optima are near 2.9. Even there, simulated FC for PAT29 is 0.097 at 1 ms against 0.054 at 0.1 ms.
   - In my tuned synthetic test at G = 2.9, mean simulated FC was 0.157 at 1 ms and 0.223 at 0.1 ms. The FC pattern's correlation with SC was nearly unchanged (0.466 and 0.461).
   - An effect on optimal G is possible but not shown.

5. **[does not affect a conclusion]** `judge.figure2` never pairs "A: J per region" with "B: J per region".
   - Taken from separate rows, these give D−A = 0.060 and D−B = 0.066. The authors' script prints 0.063 and 0.066.
   - This near match suggests region-wise J may have been used. A comment in `PSE.m` says median J for B, so the criterion's outcome stands, but the lead should be reported.

6. **[does not affect a conclusion]** The adopted size measure is chosen partly by its match to the paper (`judge.ADOPTED`). "Voxels" is preferred because its pooled r equals the paper's 0.80, which is circular. Under rule (b), no size-dependent outcome changes between voxels and area.

7. **[does not affect a conclusion]** The glioma parcellation is a spline through 68 region centers (`individual_parcellation`).
   - Its accuracy is not measured. Cell 19 tests an affine fit, not the spline, and one patient is off by 14.8 mm with no comment. By position in the list this is PAT23, a meningioma patient, for whom the spline is not used.
   - The variant with the MNI mask changes only `fig6-sustained-attention-j-tumor`, which is already marked fragile.

8. **[does not affect a conclusion]** The 0.5 mask threshold is an author's choice, stated and reasonable because it matches the Table 1 volumes. The sensitivity grid (cell 70) prints only yes or no, and only for voxel size.

9. **[does not affect a conclusion]** The surface areas are not checked. Totals of 195,000–303,000 mm² look high for FreeSurfer cortical area. Conclusions agree with voxel size.

10. **[does not affect a conclusion]** The diffusion scaling factor is a proxy built from raw white matter signal. It is stated as an assumption, and three versions agree.

11. **[does not affect a conclusion]** Text slip in cell 35: the lowest non-tumor J is given as 1.54, while the output shows 1.55.

Checks that passed:
- `global_efficiency` and `participation` match the Brain Connectivity Toolbox port (bctpy) on synthetic networks. `modules` finds an equal or higher Q.
- `ols` matches statsmodels for t, p and type 3 eta squared.
- The no-intercept size regression, the last 180 volumes, the skipped first G and the regression formulas match the authors' public scripts.
- The linked C code has no noise term, as the notebook says.
- Taking masks by file name is well supported by the exact grid match.
- There is no train/test split, so leakage does not arise. The paper states no chance level.
- I found no misreading of the paper in the claims file that changes an outcome.

**C. What I could not check**

1. Whether `fig5-g` survives the ceiling on G. A rank correlation, a censored regression, or a run with G beyond 3 would show it. So would a printout of corrected global efficiency per subject.
2. Whether 0.1 ms steps move the optimal G. A full sweep with retuned J at 0.1 ms for a few subjects would show it.
3. What a converged rule (a) gives. This needs more windows per G, plus the number of off-target regions at each subject's own optimum.
4. The Tukey test for "A: J per region" with "B: J per region". The 36 × 9 table of fits (`run["extra"]`) would allow it.
5. Accuracy of the rebuilt glioma parcellation. Leave-one-out errors of the region centers would show it.
6. How close the changed outcomes in cell 70 are to 0.05. The p values, for both size measures, would show it.
7. The authors' own tumor regions (Table 1-1) and simulator binary, which are in neither the archive nor my materials.

I did not re-run the notebooks or download the imaging data. I read the README, CHANGES and parcellation text files, and the authors' public scripts at the commits the claims file names.
