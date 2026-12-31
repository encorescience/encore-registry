## A. Outcomes

My outcomes use the claims file's deciding reading (D1): voxel p < 0.001, normalisation (a), age plus the other hormone as covariates, and O4 (a). "n = 44" is the notebook's deciding sample.

| Claim | My outcome | Reason |
|---|---|---|
| demographics-age-no-difference | reproduced | Cell 15: t(47) = -1.052, p = 0.298. Group sizes, means and d match. |
| fig1-prog-higher-in-lp | reproduced | Cell 17: means 68.172 and 135.125, p = 0.048. It is borderline, with Welch p = 0.050. |
| fig1-e2-similar | reproduced | Cell 18: p = 0.233, and the means match. |
| tab3-e2-prog-correlated | reproduced | Cell 20: r = 0.336, p = 0.018. The correlation comes from the FP group (r = 0.737); in LP it is 0.059. |
| panas-no-difference | blocked (data_missing) | No PANAS data in the archive (see below). |
| tab2-bisbas-no-group-difference | reproduced | Cell 22: p = 0.648, 0.675, 0.700 and 0.744. |
| tab3-subscale-intercorrelations | reproduced | Cell 24: all six r values match the printed ones, with the same significance pattern. |
| tab3-prog-bas-drive-trend | reproduced | Cell 26: partial r = -0.267 (p = 0.067) and zero-order r = -0.269 (p = 0.061). Both are within tolerance and neither is below 0.05. |
| tab3-no-other-hormone-correlations | reproduced | Cell 27: the smallest partial p is 0.229, and all seven r values match. |
| fig2-prog-moderates-e2-bis | reproduced | Cell 29: F(1,45) = 4.494, p = 0.0396, E2 coefficient -0.245. Fragile: p reaches 0.05 or more when any one of six women is left out, one of them sub-223. |
| fig2-conditional-e2-bis-tendencies | reproduced | Cell 31: 0.348 (p = 0.070) and -0.232 (p = 0.170). Both are within tolerance. |
| no-other-bisbas-moderation | reproduced | Cell 33: p = 0.538, 0.806 and 0.390. |
| rsfc-no-group-difference | reproduced, resting on an assumption | Cell 37: no cluster in the deciding reading (smallest corrected p = 0.916). Four of 60 readings have one, all for the left SN at p < 0.005 under normalisation (b) or (c). |
| tab4-prog-rsn-parietal-positive | not_reproduced, resting on an assumption | Cell 39: no significant cluster, T = 1.06 and 0.94 at the peaks. Four of 60 readings reproduce it, all under normalisation (c). |
| tab4-e2-vta-ifg-negative | reproduced, resting on an assumption | Cell 41: k = 127, corrected p < 0.001, T = -5.20 at (51, 12, 15). 52 of 60 readings reproduce it and 8 are partial, all under (c). The effect is not specific to the IFG (B3). |
| tab4-e2-rsn-negative | partially_reproduced, resting on the sample choice | Cell 43: the deciding settings find the left occipital cluster with all 49 files and with 47. They find nothing with n = 44, where the outcome would be not_reproduced (B1). |
| tab4-opposite-hormone-parietal | not_reproduced, resting on an assumption | Cell 45: T = 0.94 and -2.90, with no cluster for either hormone. No reading reproduces it; 9 of 60 are partial. |
| tab5-bas-drive-vta-reward | not_reproduced | Cell 47: 0 of 30 readings. T at the peaks runs from -1.92 to 2.61. |
| tab5-bas-reward-rsn-negative | not_reproduced | Cell 49: 0 of 30 readings. |
| tab5-bis-rsn-dlpfc-positive | not_reproduced | Cell 51: 0 of 30 readings. T = 0.15 and 0.09 at the peaks. |
| tab5-bis-rsn-thalamus-putamen | not_reproduced | Cell 53: 0 of 30 readings. T is negative at both peaks. |
| bas-vta-bis-sn-dissociation | not_reproduced | Cell 55: both claims it depends on fail. BIS also has a cluster for the VTA, the reverse of the claimed pattern. |
| fig3-prog-vta-ofc-negative | not_reproduced, resting on an assumption | Cell 61: partial r = 0.000, zero-order r = -0.069 (p = 0.655). One non-deciding reading of 30 reproduces it (47 women, (c), O4 (b)). The interval, -0.359 to 0.232, still includes the printed r. |
| fig4-prog-moderates-e2-sn-dlpfc | not_reproduced | Cell 63: F = 0.071, p = 0.79. No reading reaches p < 0.05; the smallest p is 0.089. See B2 on how little n = 44 can show. |
| fig4-conditional-e2-sn-dlpfc | not_reproduced, resting on an assumption | Cell 65: -0.0139 (p = 0.508) and 0.0014 (p = 0.972). Four readings are partial, all under (c). |

**Blocked claim, checked in the archive.** The snapshot has 155 files:
- 49 T1 images, 49 BOLD images and 49 BOLD sidecars.
- Eight top-level files. The only table is `participants.tsv`.

The table's header has no affect column, and `participants.json`, the README and `dataset_description.json` do not mention PANAS. No part of the claim can be tested.

## B. Problems

1. **[affects a conclusion] The sample decides tab4-e2-rsn-negative** (`group_stats.subsets`, `LEAD`; cells 34 and 43).
   - The claims file specifies all 49 participants. The n = 44 sample is the author's own choice, stated as such.
   - Dropping the duplicated pair is well justified: the images are byte-identical and the sidecars have the same id.
   - Dropping the three cut runs is reasonable for frontal regions. However, cell 34 says they were found after a first look at the results.
   - The cuts are at the front, so they do not remove the left occipital cluster, which is significant at the deciding settings with 47 and with 49.
   - The conclusion must state this dependence and not give a flat "not reproduced".

2. **[affects a conclusion: its strength, not the outcome] The n = 44 sample is nearly uninformative for the fig4 interaction** (cells 63 and 65).
   - sub-223 ranks second on both PROG and E2, so it carries much of the leverage.
   - From b and F, the interaction's standard error is about 0.00017 without this woman and about 0.00006 with her.
   - The paper's conditional effects imply b of about 0.00018, roughly one standard error at n = 44.
   - The conclusion should rest on the 49-file and "pair as 223" rows (b about 0.00009, p = 0.13), not on F = 0.071. Whether that recording belongs to sub-223 is unknown.

3. **[affects a conclusion: its wording] The E2 effect on VTA connectivity is widespread** (cell 41).
   - There are 20 significant negative clusters, including k = 519 and k = 470 in Rolandic and precentral cortex. The figure shows negative T over much of the cortex.
   - The criterion is met, but this could be a global or physiological effect. It should not be described as a specific VTA-IFG finding.
   - Cell 58 uses the E2 results to show the pipeline can find effects. A diffuse effect is weak evidence for that.

4. **[affects a conclusion: robustness counts only] Normalisations (b) and (c) are poorly aligned** (cells 5 and 6).
   - Reading (b) is off by 6 mm or more in z for 11 of 48 recordings, and (c) for 13 of 48. Cell 6 calls this "a few".
   - With 6 mm midbrain seeds, many of those seeds miss their target. "0 of 30" or "55 of 60 readings" therefore overstates the independent support.
   - Reading (b) is also an ANTs stand-in for DARTEL, which the notebook declares.

5. **[does not affect a conclusion] The analysis mask ignores the cut runs in the 47 and 49 samples** (cell 5, `mask`). It is built without them, so voxels where they have no signal enter those regressions with meaningless values. This weakens the frontal results in those rows only.

6. **[does not affect a conclusion] Some ROI rows have the wrong n** (cells 61 and 63). Women without signal in a sphere are dropped, so "47" has 42 df (n = 46) and "49" has 44 df (n = 48) in several fig4 rows. The actual n is not printed.

7. **[does not affect a conclusion] The cluster correction is conservative** (`cluster_table`).
   - On synthetic null data at about 7.8 mm smoothness, one-sided family-wise error was 5 of 362 maps at voxel p < 0.001 and 0 of 118 at p < 0.005. The nominal rate is 5%.
   - The formulas match SPM's random field theory as I know it. The failed Table 5 claims are nowhere near threshold.

8. **[does not affect a conclusion] The 28-voxel seed was not run** (`sphere`). The paper prints 28 voxels and the notebook uses 33. It reports the mismatch but does not test a smaller sphere.

9. **[does not affect a conclusion] One statement has no output behind it** (cell 58). It says two earlier unseeded runs gave the same outcomes for all claims.

10. **[does not affect a conclusion] Region matching is lenient** (`in_regions`). One voxel of overlap counts, so an insula-peaked cluster is listed as IFG in cell 41. No deciding outcome uses this.

11. **[does not affect a conclusion] Claims file, for its author.** It says PROG with BAS drive fits neither O3 form and gives a zero-order p of about 0.064. The data give zero-order p = 0.061, so the paper prints the partial r with the zero-order p. I found no misreading that changes a criterion.

**Checks that passed.** These functions were correct on synthetic inputs:
- slice timing, realignment and rigid parameters
- band-pass filter
- zero-order and partial correlation, and moderation
- resel counts

The sidecar slice times I read (three runs) are in seconds, as the code assumes. I found no hard-coded results. There is no train/test split, so leakage does not arise, and the paper states no chance level.

## C. What I could not check

- **Registration and seed placement per participant.** Only summary statistics are shown. Overlays of the seeds and the T1 outline on each normalised mean image would settle this.
- **Whether the E2 effect is global.** Needed: the E2 regressions repeated with mean grey-matter connectivity or global signal as a covariate, plus the correlation of E2 with motion.
- **Why the left occipital cluster disappears at n = 44.** Needed: its k, T and corrected p for all five samples, and with each cut run left out singly.
- **The effect of keeping sub-224** (2.55 degrees, over the paper's limit). Needed: the deciding readings without her.
- **Fig. 4 leverage.** Needed: standard errors, leave-one-out results, and the behavioural interaction recomputed at n = 44.
- **The two earlier unseeded runs.** Needed: their outcome tables.
- **Equivalence to SPM8 and DPABI.** I did not re-run the imaging pipeline. A comparison on one participant would be needed.
- **The attempt record.** It was not among my materials, so I took the claims from the claims file only.
