# Verifier report, round 1: doi:10.1371/journal.pone.0295142 on ds004469 v1.2.0

"Cog" is `cognition_and_resting_state.ipynb` and "Task" is `task_fmri.ipynb`. Numbers in brackets are cell indices.

Where a criterion leaves a detail open, I took the best outcome under any reading it allows, and I say where the outcome depends on that reading.

## A. Outcomes

The claims file has 37 claims. My outcomes are 8 reproduced, 5 partially reproduced, 16 not reproduced and 8 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| fig2-scores-lower-in-tle | partially_reproduced | All 9 means are lower in TLE and all 9 have uncorrected p < 0.05. After Bonferroni, 6/8 survive with t and Welch (PS and VCI fail) and 7/8 with U (VMI fails). VWMI fails, as stated. Cog [12] |
| fig2-controls-at-norm | reproduced | 18 of 18 means are within tolerance; the largest difference is 1.08 points. Cog [14] |
| fig2-memory-indexes-lowest | reproduced | The four lowest TLE means are IMI, DMI, AMI and VMI. Cog [16] |
| s2-subsamples-same-differences | partially_reproduced | At n = 46, 8/8 survive under every test. At n = 49, 5/8 survive with t and Welch and 6/8 with U. Cog [18] |
| fig3-nbs-dmn-decrease | reproduced (depends on reading) | The DMN block run gives 6/6 nodes, p 0.004 by extent and 0.002 by intensity. On the whole matrix, intensity passes (p = 0.034) but the component also joins I.POS, which is only partial. With Power FD it has 5 of the 6 nodes, DMN only, p = 0.034. Whole-matrix extent never passes. Cog [27] |
| fig3-nbs-tpn-decrease | not_reproduced | The PCG/I.INS/C.INS component has p ≥ 0.55 on the whole matrix and ≥ 0.27 in the TPN block. Cog [28] |
| fig3-nbs-dmn-tpn-anticorrelation-lost | not_reproduced | Only single-edge components appear, with p ≥ 0.27. Group means go the stated way (−0.084 and −0.009), but no component is significant. Cog [29] |
| fig3-edges-fdr | not_reproduced | Both edges are lower in TLE (p = 0.0009 and 0.028), but FDR p is 0.09 and 0.54. Only C.MTG-I.MTG passes. Cog [31] |
| s3-covariates | not_reproduced | 1 to 6 edges pass all seven models, against 9 ± 0.9. One edge passes FDR in the MTS model under every reading, and NBS intensity passes in several models (for example 0.027), so both parts fail. Cog [33] |
| fig4a-glm-associations | not_reproduced | G1 gives 43 to 46 pairs (the range is 47.7 to 58.3), and only 11 to 15 of the 53 are the paper's (27 needed). Cog [35] |
| fig4a-sign-within-between | reproduced | Main pipeline, G1: 23/25 within-network pairs are positive (92%) and 21/21 DMN-TPN pairs negative. Under Power FD the within share is 88% (G1) or 75% (G2), which is partial. Cog [37] |
| fig4a-example-correlations | partially_reproduced | r = 0.375 (p = 0.010) and −0.39 (p = 0.007). The signs are right; both are out of tolerance. Cog [40] |
| inter-hippocampal-fc-delayed-memory | reproduced | G1 p = 0.0005, positive slope, r = 0.468 against 0.45 ± 0.045. It fails under G2 (p = 0.049), and r is out of tolerance under Power FD. Cog [41] |
| ihipp-iprg-fc-negative | partially_reproduced | G1 passes for WMI (0.0024) and VCI (0.0027) and fails for AMI (0.045) and IMI (0.054). Cog [42] |
| fig4a-edges-also-differ-between-groups | not_reproduced | The share is at most 0.18 under (a), (b) and (c). Cog [44] |
| fig4b-ancova-interactions | not_reproduced | 6 to 11 pairs are found, but only 1 or 2 of the paper's eight (4 needed). About 10 are expected by chance. Cog [46] |
| fig4b-correlated-in-tle-only | not_reproduced | 3 or 4 of 8 pairs are significant in TLE (5 needed). C.HIPP-I.FP with VWMI has r = 0.37 against 0.74. Cog [48] |
| pcc-cpos-fc-negative-in-tle | partially_reproduced (low confidence) | Under Power FD both TLE correlations are negative with p < 0.05 (0.029 and 0.021). Under the notebook's main pipeline PS has p = 0.054, which is not_reproduced. No interaction passes 0.0055. Cog [50] |
| ps-negative-fc-pairs-in-tle | not_reproduced | I.PPL-I.SMG holds (r = −0.56, interaction p = 0.0047). I.PrG-I.FP is null (r = −0.05, p = 0.84). Cog [52] |
| accuracy-no-group-difference, accuracy-wmi-correlation, accuracy-load-effect, accuracy-controls-2-vs-4, accuracy-no-interaction (5 claims) | blocked: data_missing | The archive has no responses or digit loads (see below). |
| rt-group-effect, rt-load-effect-controls, rt-no-interaction (3 claims) | blocked: data_missing | The archive has no reaction times, correctness or loads (see below). |
| fig5b-retention-activation | reproduced | 10/10 regions under D2 in the pooled map and in both groups apart. D1 gives 8/10 pooled and 0/10 in both groups, but D1 is mis-scaled (problem 1). Task [6] |
| fig5c-iprg-iins-lower-in-tle | reproduced | Both regions pass FDR at the T2 and T3 coordinates in all four judged models, by t and by U. At T1, 0 or 1 passes. Task [10] |
| contralateral-frontal-operculum-greater | not_reproduced | No TLE > controls cluster. The sphere is lower in TLE (p about 0.01), the opposite direction. Task [12] |
| fig5c-controls-greater-everywhere | reproduced (fragile) | 9/9 regions only for D2 with T3, at both smoothings. The other 10 of the 12 judged readings give 7 or 8, which is partial. C.MFG differs by only 0.013%. Task [14] |
| fig6a-bold-score-correlation | not_reproduced | The VWMI clusters are frontal (main one at −36, 36, 32), with no parietal voxels. r at the paper's coordinate is 0.12 to 0.17, and the cluster mean gives 0.60, also out of tolerance. Task [17] |
| fig6b-bold-score-group-interaction | not_reproduced | No AMI or DMI cluster in the active regions, which the legend and criterion require. The whole-brain search finds a contralateral DMI cluster (56, −42, 40), which would be partial. Task [19] |
| fig6b-positive-in-tle-only | not_reproduced | At the coordinate, TLE r is 0.23 to 0.33 with p ≥ 0.096. The r of about 0.52 comes from a whole-brain cluster selected for this same interaction, so it is circular. Task [21] |
| fig6c-insula-seeds | not_reproduced | 5000 permutations: smallest controls > TLE p is 0.058 (I.INS) and 0.243 (C.INS). Cog [56] |
| fig6c-ismg-ifp-seeds | not_reproduced | Smallest p is 0.814 and 0.207. Cog [58] |
| fig6c-hippocampal-seeds | not_reproduced | Neither direction passes for either seed. Controls > TLE is 0.112 for both, although t is about 3 at the other hippocampus. Cog [60] |

**Blocked claims, checked on the archive.**
- I queried the file list of all seven snapshots, 1.0.0 to 1.2.0. None has a behavioural file or an events sidecar.
- The events headers I opened in 1.0.0, 1.1.0 and 1.1.4 (a sample), and the one 1.2.0 file I read, hold only `onset`, `duration` and `trial_type`. Cog [6] shows the same for all 63 files in 1.2.0.
- The task BOLD JSON has only acquisition fields.
- `participants.tsv` has no task performance column in 1.0.0, 1.1.0, 1.1.4 or 1.2.0.
- Only WMI is available for `accuracy-wmi-correlation`. No part of the eight claims can be tested.

## B. Problems

1. **[affects a conclusion] The D1 contrast is wrong (`tle_task.CONS`, `tle_task.design`).**
   - The weights (−1/6, 5/6, −1/6) hold for unscaled regressors, but `design` scales each stage regressor to a maximum of 1. The raw maxima are about 0.54, 0.93 and 0.54.
   - The correct weights are about (−0.29, 0.83, −0.29). A synthetic pseudo-inverse check gave 1.24 where the notebook's contrast gave 1.42.
   - Every D1 row in Task [6] to [21] is therefore not the stated reading. D2 carries the fig5b and fig5c outcomes. The D1 parts of fig6a, fig6b and fig5c-controls-greater-everywhere are unsupported.

2. **[affects a conclusion] The stated reason for the main resting pipeline is not supported (`tle_fmri.PIPES`/`MAIN`).**
   - The docstring says "jenkinson" is closest to the authors' matrices. Cog [23] shows that only for the group mean (0.973 against 0.971).
   - "power" is better on subjects matched (46 against 45) and on median r (0.651 against 0.648).
   - The choice decides pcc-cpos, and it changes the level for fig4a-sign, inter-hippocampal and the whole-matrix DMN component.

3. **[affects a conclusion] Two of the four pipelines never reach the claims (Cog [24], `READ`).**
   - "joint" and "joint-jenkinson" are computed and then dropped, and their claim-level results are not shown.
   - The Methods list the band-pass inside the nuisance matrix, so "joint" is arguably the literal reading.

4. **[affects a conclusion] The second reading for the BOLD interaction was not run (Task [19]).**
   - The criterion gives fig6b the same readings as fig6a, including ROI means with FDR. Only the voxelwise test was run.

5. **[affects a conclusion] The voxelwise fig6a model uses only BOLD adjusted for group (`tle_task.score_map`, "glm").**
   - Cog [24] shows that the authors' 53 pairs come from entering FC first, and the Methods say the BOLD models are the same.
   - The BOLD-first reading was run only on ROI means, where it gives many more hits. It could change the count of indexes, though not the r at the VWMI coordinate.

6. **[affects a conclusion] Seed maps were run under one pipeline only (Cog [54], `rest_measures`).**
   - I.INS has p = 0.058, close enough to the threshold that Power FD could make fig6c-insula-seeds partial.
   - The Pearson r scale, a named reading, has only 200 permutations where the criterion asks for 5000.

7. **[does not affect a conclusion] The whole-brain search in Task [16] to [21] is outside the criterion.** It should be labelled a variant, and its cluster must not be used to upgrade fig6b or fig6b-positive.

8. **[does not affect a conclusion] The load and error regressors are missing (Task [0], `tle_task`).** The files make this unavoidable, and it is disclosed. The task maps are therefore a three-stage approximation of the paper's model, even under D2.

9. **[does not affect a conclusion] T3 is a mixed reading (`roi_coordinates`).** JLC and C.MFG come from this notebook's own maxima. This is disclosed, but C.MFG is the region that decides 9/9 against 8/9.

10. **[does not affect a conclusion] The group difference in motion is not followed up (Task [3]).** FD is higher in TLE (0.193 against 0.150 mm, p = 0.037). The fig5c group differences have no motion sensitivity check.

11. **[does not affect a conclusion] The task group mask is small (Task [3]).** It keeps 161,101 of 228,483 brain voxels (71%), and the notebook does not show where the losses are.

12. **[does not affect a conclusion] Group-level choices taken from the authors' matrices (Cog [24], [25]).** G1 and Fisher z were adopted because they return the paper's 53 and 8 pairs. This is disclosed, the alternatives are shown, and the claims file independently favours G1.

13. **[does not affect a conclusion] A dangling reference (Task [0]).** It cites `finding-task-events` in the first notebook, and no such label exists in the version I was given.

**Checks that passed**
- The participant flags match the claims file's exclusion lists for all four samples.
- The `hasMTS` recoding is justified by the volumes and the count of 17.
- On synthetic data, TFCE matches brute force to 0.07%, and its null family-wise error is 0.03.
- NBS null rejection is 0.02 by extent and 0.07 by intensity (60 simulations).
- FLAME with GRF gives a family-wise error of 0.05 (60 simulations).
- Realignment recovers motion to under 0.02 mm, and slice timing is correct.
- I found no hard-coded result. The constants taken from the paper are used as references, and the authors' repository map sets the T2 coordinates.

**Claims file against the paper:** I found no misreading in the passages I checked. The restriction to active regions in fig6a and fig6b matches the Figure 6 legend.

## C. What I could not check

- **Claims under the "joint" pipelines.** Add them to `READ` in Cog [24].
- **D1 results with correct weights.** Rerun with regressors left unscaled, or with the weights rescaled.
- **The ROI-level BOLD by group interaction, and the BOLD-first voxelwise GLM.** Add a table to Task [17] and [19].
- **Seed maps under Power FD, and the r scale at 5000 permutations.** Add them to Cog [54].
- **Registration of EPI to T1 and the right-TLE flip, per subject.** Only T1-to-template r is printed (minimum 0.77). An EPI-to-T1 similarity value or overlay per subject would settle it. The match to the authors' matrices is good indirect evidence for the resting runs only.
- **Event timing against the images.** The comment in Task [3] promises a check with the stage responses, but only retention is printed. Encoding and retrieval responses in visual and motor cortex would do it.
- **Figures 1 to 6 and S1 to S5.** They were not in my materials, so values the claims file read from figures rest on its second reader.
