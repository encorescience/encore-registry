# Verifier report, round 2: doi:10.1371/journal.pone.0295142 on ds004469 v1.2.0

"Cog" is `cognition_and_resting_state.ipynb` and "Task" is `task_fmri.ipynb`. Cell indices are in brackets.

## 1. Outcomes and assumptions

The attempt record covers all 37 claims: 4 reproduced, 10 partially reproduced, 15 not reproduced, 8 blocked. **I agree with all 37 under the readings the record states.** For three of them another named reading gives a higher outcome.

| Claim | Agree | Comment |
|---|---|---|
| fig2-scores-lower-in-tle, s2-subsamples-same-differences | yes, partial | Cog [12], [21] |
| fig2-controls-at-norm, fig2-memory-indexes-lowest | yes, reproduced | Cog [15], [18] |
| fig3-nbs-dmn-decrease | yes, not reproduced, under the assumption | The whole matrix never passes: p is 0.053 to 0.074 by intensity for the two regress-then-filter pipelines. The DMN block passes by both sizes (0.024, 0.0034), which would be reproduced. The criterion calls the whole matrix the plain reading, so I no longer contest this. Cog [33], [35] |
| fig3-nbs-tpn-decrease, fig3-nbs-dmn-tpn-anticorrelation-lost, fig3-edges-fdr | yes, not reproduced | Cog [35], [37], [40] |
| s3-covariates | yes, not reproduced | Partial under `joint-jenkinson`. The record's notes do not say so. Cog [43], [86] |
| fig4a-glm-associations, fig4a-edges-also-differ-between-groups, fig4b-ancova-interactions, fig4b-correlated-in-tle-only, ps-negative-fc-pairs-in-tle | yes, not reproduced | Cog [46], [60], [63], [66], [72] |
| fig4a-sign-within-between | yes, partial | 14/18 and 46/46. Adjusted for group it is 4/8, which fails. Cog [49] |
| fig4a-example-correlations | yes, partial | Not reproduced under both joint pipelines. Cog [53], [86] |
| inter-hippocampal-fc-delayed-memory | yes, partial | r = 0.53. Reproduced under `joint-jenkinson`. Cog [55], [86] |
| ihipp-iprg-fc-negative | yes, partial, very thin | VCI has p printed as 0.0055 against a threshold of 0.0055. It passes only in unprinted decimals (it is in the G1 list of Cog [46]). Without it the claim is not reproduced in the main pipeline. Power FD gives 0.0040. Cog [57] |
| pcc-cpos-fc-negative-in-tle | yes, partial, thin | PS has p = 0.047. It fails under both joint pipelines. Cog [69] |
| fig6c-insula-seeds, fig6c-ismg-ifp-seeds | yes, not reproduced | Cog [77], [80] |
| fig6c-hippocampal-seeds | yes, partial | 46 voxels, p = 0.032, present under all five generator seeds. Not under the joint pipelines. Cog [83] |
| eight accuracy and reaction-time claims | yes, blocked | Cog [6] |
| fig5b-retention-activation | yes, reproduced, under D2 | Task [14] |
| fig5c-iprg-iins-lower-in-tle | yes, partial, under D2 and Table 1 coordinates | At the authors' maxima (T2, a named reading) both regions pass, which would be reproduced. Task [19] |
| contralateral-frontal-operculum-greater | yes, not reproduced | Task [22] |
| fig5c-controls-greater-everywhere | yes, reproduced, fragile | Task [25] |
| fig6a-bold-score-correlation | yes, partial, under D2 and BOLD first | Adding the reading I asked for changes my round-1 outcome. Task [29] |
| fig6b-bold-score-group-interaction | yes, not reproduced, under the voxelwise assumption | The region-mean reading gives partial under D2. It gives **both sides** in one reading the record does not mention (see 3). Task [32] |
| fig6b-positive-in-tle-only | yes, not reproduced | TLE r = 0.39, p = 0.052. Task [35] |

**Assumptions flagged `assumed: true` (9 claims).** All are stated and reasonable:
- **Whole-matrix NBS:** the criterion calls it the plain reading.
- **Connectivity or BOLD entered first:** returns the 53 pairs from the authors' matrices.
- **D2:** chosen because D1 does not give the paper's map. That is outcome-driven, but it is disclosed.
- **Table 1 coordinates:** cited in the Methods and used by the repository's seed masks.
- **Voxelwise test for fig6b:** Figure 6 and S5 Fig show voxel maps.

**Missing flag.** Cog [23] calls the main pipeline "an assumption", and Cog [86] lists claims it decides.
- `fig4a-example-correlations`, `pcc-cpos-fc-negative-in-tle` and `s3-covariates` are on that list but are not marked `assumed: true`.
- `fig6c-hippocampal-seeds` also depends on the pipeline (Cog [83]) and is not marked.
- The README and the Cog [87] summary have the same omission.

## 2. Sentences the outputs do not support

**The record and several conclusions quote a different run from the one printed.** No outcome changes, but the numbers should be regenerated. The README says registration "gives identical transforms when repeated"; these differences show that the whole analysis does not repeat exactly. The outputs do not show why.

Conclusions in the notebooks:

| Cell | Text | Printed |
|---|---|---|
| Cog [56] | "r = 0.54"; "(p = 0.0065)" | 0.53; 0.0076 (Cog [55]; its plot also says 0.53) |
| Cog [64] | "Fifteen pairs pass" | 14 on Fisher z, 16 on r (Cog [63]) |
| Task [20] | "narrowly misses FDR (0.057)" | 0.063 (Task [19]) |
| Task [36] | "(r = 0.38)" | 0.39 (Task [35]) |

Attempt record notes:

| Claim | Record | Printed |
|---|---|---|
| fig3-nbs-dmn-decrease | 0.056 to 0.074 over seeds; block extent 0.023 | 0.057 to 0.074; 0.024 |
| fig3-nbs-tpn-decrease | 0.60; seeds 0.602 to 0.618; block 0.31, 0.55 | 0.59; 0.592 to 0.605; 0.30, 0.55 |
| fig3-nbs-dmn-tpn-anticorrelation-lost | "smallest p 0.26, by intensity within the block"; TLE mean 0.003 | 0.246 on the whole matrix, main pipeline; 0.083 under `joint-jenkinson`; 0.002 |
| fig3-edges-fdr | FDR p 0.114 and 0.513 | 0.106 and 0.484 |
| s3-covariates | "one to four over the codings" | 1 to 5 |
| fig4a-glm-associations | 66 pairs, 14 of the 53 | 64 with 14 on z; 66 with 12 on r |
| fig4a-sign-within-between | "48 of 48"; "at most 88% in any pipeline" | 46 of 46; at most 87% |
| fig4a-example-correlations | 0.319, −0.411 | 0.323, −0.407 |
| inter-hippocampal-fc-delayed-memory | 0.536; 0.0065 | 0.531; 0.0076 |
| ihipp-iprg-fc-negative | VCI 0.0051 (0.0057 on r); AMI 0.054; IMI 0.062 | 0.0055 (0.0062); 0.056; 0.065 |
| fig4b-ancova-interactions | 15 | 14 or 16 |
| fig4b-correlated-in-tle-only | 0.28, −0.55 | 0.27, −0.56 |
| pcc-cpos-fc-negative-in-tle | VWMI −0.55; PS interaction 0.10 | −0.56; 0.11 |
| ps-negative-fc-pairs-in-tle | −0.52 (0.016); −0.21 (0.36) | −0.53 (0.014); −0.22 (0.34) |
| fig6c-insula-seeds | I.INS 0.30 | 0.29 |
| fig6c-ismg-ifp-seeds | 0.021 and 0.005; 1994 and 7960 voxels | 0.024 and 0.006; 1634 and 7168 |
| fig6c-hippocampal-seeds | 44 voxels, 26 in C.HIPP, 0.033; 0.105 | 46, 27, 0.032; 0.110 |
| fig5b-retention-activation | 23212 voxels | 23204 |
| fig5c-iprg-iins-lower-in-tle | I.PrG p 0.022, FDR 0.057 and 0.15; I.INS with FD 0.067 | 0.021, 0.063 and 0.16; 0.066 |
| contralateral-frontal-operculum-greater | 0.044 | 0.046 |
| fig6a-bold-score-correlation | 123 voxels, p 0.009, 72 parietal | 118, 0.0105, 69 |
| fig6b-bold-score-group-interaction | 201 voxels | 190 |
| fig6b-positive-in-tle-only | 0.38 (p 0.055) | 0.39 (0.052) |

**Statements wrong or unsupported for other reasons**
- **fig6a note:** "Adjusted for group only VWMI has clusters" holds at 6 mm only. At 5 mm AMI, DMI, VCI and VWMI have them. Task [29].
- **fig6b note and Task [33]:** "for DMI on one side" and "each on one side" are not true of every named reading (see 3).
- **Cog [28]:** "one is closer in the group mean and the other subject by subject." `jenkinson` is marginally closer in both (0.978 against 0.977; 0.670 against 0.667), and the two tie at 45 subjects. Cog [29].
- **Cog [31]:** says the authors' matrices settle Fisher z as well as the order of terms. Cog [30] runs them on z only, so they settle only the order.
- **Record deviations and Cog [87]:** "Both are C-PAC's defaults in versions 1.1.0 and 1.2.0." Cog [23] and the helper docstring support the filter order for 1.1.0 but not for 1.2.0.
- **"The first version had r = 0.44" and "gave 22 of 23":** my round-1 report has 0.468 and 23 of 25. Neither pair is in the current outputs.
- **"1 to 3 mm too low in most runs" (README, responses):** only the median up-down shift (−1.7 and −1.6 mm) and the maximum displacement (2.9 and 4.7 mm) are printed. It is plausible but not shown. Cog [27], Task [5].
- **"mostly in medial occipital cortex" (Cog [81], record):** no occipital count is printed.
- **fig6c-insula note, "in development … the smallest p was 0.26":** not in the notebook. The note says so.
- **README, "Checks made while preparing":** cannot be checked from the outputs. They are labelled as not run.

All other "Result" sentences, both summaries and the README table agree with the outputs.

**My round-1 reasons.** All 37 are in my own words. Three have only my bracketed qualifier moved to the front. "See below" and "problem 1" now point to text that is only in the linked report. The response for fig3-nbs says the disagreement stays; given section 1, it can be closed.

**Claims file.** Every quote I matched by program is in the paper's text, and I found no misreading.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. D1 contrast | Resolved. It matches the six-regressor pseudo-inverse (Task [11]). |
| 2. Reason for the main pipeline | Resolved. It now rests on C-PAC defaults, apart from the sentences above. |
| 3. Joint pipelines | Resolved (Cog [86]). |
| 4. Region-mean interaction | Run, but incompletely reported (see below). |
| 5. BOLD entered first | Resolved (Task [29]). |
| 6. Seed maps under other pipelines | Resolved. The r scale has 500 permutations, not 5000. With smallest p at 0.28 this does not matter. |
| 7. Whole-brain search | Resolved. It is labelled a variant and called circular. |
| 8, 9, 12. Load regressors, mixed T3, choices from the authors' matrices | Disclosed and unavoidable. |
| 10. Motion | Resolved (Task [19]). |
| 11. Task mask | Resolved (Task [9]). |
| 13. Dangling reference | Resolved. |
| EPI-to-T1 fit, left and right, event timing | Resolved (Cog [27], Task [5], [7]). Sensorimotor cortex fits best with events moved by −2 s. |

My round-1 check on synthetic data did not catch the TFCE ordering error that the authors found and corrected.

**What remains and bears on a conclusion**
1. **fig6b:** at 5 mm, D1, T1, DMI passes in both supramarginal gyri (FDR p 0.04 each, Task [32]). By the criterion that is reproduced. It is a weak reading, since D1 activates none of these regions, but Task [33] and the record should state it.
2. **Pipeline assumption:** not flagged for the four claims named in section 1.
3. **ihipp-iprg-fc-negative:** the outcome rests on a p-value at the threshold that moved between runs. This should be stated.
4. **fig5c insula result:** it does not survive the motion covariate at the Table 1 coordinates (FDR p 0.066), nor the low-motion subset. This is disclosed, and the README row could say so.
5. **Stale numbers:** those listed in section 2.

## 4. Critical findings

One finding is rated `critical`.

**Finding 2 (`hasMTS` described the wrong way round).**
- **Evidence:** the cell it names, Cog [5], shows everything it states. The sidecar says 0 = yes and 1 = no, and all 35 controls have 0. With code 1, 10 of 16 are more than 10% smaller on the focus side (median −18.2%); with code 0, 0 of 12 (−0.1%). Seventeen imaged patients have code 1.
- **Versions:** it gives no `versions` or `fixed_in`, so there is nothing to check.
- **Rating:** I would rate it **major**, not critical. The files themselves show the error, because every healthy control would have sclerosis. A patients-only comparison that trusts the sidecar would still come out reversed, so it is more than minor.

The `major` finding (number 1, events files) is shown by Cog [6] and rated correctly.

## 5. Plots

I opened all 37 images.

**Disagree with the numbers or mislead**
- **Cog [5] (critical finding):** the bar for code 1 is at about −24%, the mean, while the text prints the median, −18.2%. The bar is not labelled.
- **Cog [49]:** shows all 1890 pairs. The claim and the 78% concern only the significant ones, which are not marked.
- **Cog [66]:** the grey band is the limit for 21 patients but also lies behind the 25 controls. C.POS-C.FP with VMI in controls (p = 0.037) falls inside it and looks non-significant.
- **Cog [86]:** shows fig3-nbs-dmn-decrease as R in the main pipeline, while the stated outcome is not reproduced. The title does not say "best reading", and fig6c-hippocampal-seeds is missing.
- **Task [29], right:** "dashed: forms clusters" suggests that every index passes. Only VWMI has a significant cluster when adjusted for group at 6 mm. The axis is also cut near 3.

**Do not show the result**
- **Cog [77], [80], [83]:** t maps that outline only the authors' significant voxels, not this attempt's. The 46 voxels that decide the hippocampal claim (Cog [83]) and the large TLE > controls areas (Cog [80]) are not marked.
- **Cog [33]:** draws the paper's six edges, not the component found or its p against the null.
- **Task [14]:** shows the pooled D2 map only, not the two groups or D1.
- **Task [32]:** does not outline the whole-brain DMI cluster or show the region-mean result.

**Minor**
- **Cog [7]:** the axis starts at 100.
- **Task [35]:** the legend covers data points.

Every tested claim has a plot, some shared between claims. The events finding has none, and Cog [6] gives a fair reason. The remaining plots agree with the printed numbers and can be read.
