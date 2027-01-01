**Round 1 verification: doi:10.1016/j.neuroimage.2021.118565, ds003764 v1.0.5**

The claims file has 39 claims, and all 39 have a section in the notebook. My outcomes are 18 reproduced, 11 partially reproduced, 10 not reproduced and 0 blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1c-accuracy-increases | reproduced | With no response counted as wrong, the means are 0.314→0.460 (II) and 0.282→0.450 (RB). t(29) = 5.38 and 6.60, both p < 0.001 (cell 24). |
| accuracy-main-effect-block | reproduced | F(5,348) = 26.64, p = 8e-23. It is significant under every reading of O1 and O2 (cell 26). |
| accuracy-no-group-difference | reproduced | Group F = 1.434, p = 0.232; interaction F = 0.716, p = 0.612. Neither is significant under any reading (cell 28). |
| rt-increases-over-blocks | not_reproduced | RT falls under both O3 readings (1278→1238 and 1267→1214 ms). The paper's 1146→1201 ms appears only when non-responses are averaged in as RT 0, which is not a reading in the claims file (cell 30). |
| rt-rb-slower | reproduced | All answered trials: RB 1293 ms, II 1206 ms, both within tolerance, p = 0.007. Correct trials only also hold (cell 32). |
| rt-no-interaction | reproduced | p = 0.155, 0.42, 0.753 and 0.773, all above 0.1 (cell 34). |
| brsa-increases-over-blocks | reproduced | Block p < 1e-15 under all readings. The means rise in both groups, 0.087→0.249 and 0.067→0.193 (cell 37). |
| brsa-no-group-difference | reproduced | Log RDM: group p ≈ 0.12, interaction p ≥ 0.55. No reading is significant (cell 39). |
| rdm-ii-rb-correlation | reproduced | Log RDM r = 0.9965, within tolerance. The raw-frequency RDM gives 0.965, which matches the printed 0.97 (cell 41). |
| fig3a-ii-learners-use-ii-strategies | partially_reproduced | In normalized space II is most frequent (86 or 93 of 180, p < 0.001), but chi-square is 20.9 or 29.1, outside 25.73 ± 2.57. In log space RB is most frequent (cell 45). |
| fig3a-rb-learners-use-rb-strategies | partially_reproduced | RB is most frequent under all four readings (p ≤ 0.0037). Chi-square is 11.2 to 42.7, against 70.5 (cell 47). |
| fig3a-strategy-group-difference | partially_reproduced | The first two coefficients are positive with p < 0.05 and the third is not significant. The sizes are far off, 0.79–0.96 against 2.72 and 0.70–1.01 against 2.24 (cell 49). |
| outlier-scans | partially_reproduced | No combination gives the three means (0.90, 0.41, 12.6 and 12.2% against 1.75%). The groups do not differ, p ≥ 0.49 (cell 52). |
| figs4a-feedback-activation | reproduced | 7/7 regions in both groups at p 0.005; at least 6/7 under every other reading (cell 56). |
| feedback-no-group-difference | reproduced | No cluster survives under any reading; smallest cluster p = 0.647 (cell 58). |
| figs4b-feedback-valence-striatum | reproduced | 4/4 regions in both groups under all readings (cell 60). |
| feedback-valence-no-group-difference | reproduced | No cluster survives; smallest p = 0.192 (cell 62). |
| fig3b-feedback-group-by-block | partially_reproduced | The omnibus F(5) finds at most 4/9 regions. A linear F(1) with a subject factor finds 9/9 at p 0.005. The deposited map is a 1-df test, but its weights are unknown (cell 64). |
| fig3c-roi-main-effect-block | partially_reproduced | Only STG passes (q = 0.005, falling). IPL q = 0.075 and PreCG q = 0.092 (cell 68). |
| fig3c-roi-interaction | partially_reproduced | Mixed model: IPL and PreCG have q < 0.05 and putamen has p = 0.047; caudate fails. The cells-only ANOVA would give not_reproduced (cell 70, problem 1). |
| fig3c-roi-no-group-effect | reproduced | Mixed model: smallest p = 0.109. It fails under one reading, cells-only with a no-response regressor, where PreCG has q = 0.047 (cell 72). |
| fig3c-direction-of-change | reproduced | The RB change is above zero in all four ROIs by both measures. No II ROI rises significantly (cell 74). |
| figs5a-sound-activation-ii | reproduced | 15/15 regions under every reading (cell 76). |
| figs5b-sound-activation-decreases-ii | reproduced | With a subject factor, F(5) finds STG and SMG/IPL/PreCG, both falling. Without one, F(5) finds nothing (cell 79). |
| figs5cd-sound-activation-rb | partially_reproduced | The network part holds, 15/15. The decrease finds 0/3 regions with the main F(5) at p 0.005, and clusters lie outside the named regions (cell 81). |
| sound-activation-no-group-difference | not_reproduced | The criterion's ANOVA gives surviving group clusters under all readings (9 with a subject factor, 3 without, at p 0.005). There is no interaction. The between-participant t-test finds nothing (cell 83, problem 3). |
| fig4a-rsa-main-effect-block | not_reproduced | Log RDM F(4): 0/9. Linear F(1): 4/9, below half (cell 87). |
| fig4a-rsa-main-effect-group | reproduced | L.PreCG and L.IPL are found with II higher under every reading (cell 89). |
| fig4a-rsa-interaction | not_reproduced | 0/2 at cluster FWER 0.05 under every reading. Only the uncorrected deposited extent of 80 voxels gives L.STG (cell 91). |
| fig4b-rsa-profiles | partially_reproduced | One RDM per region gives the expected signs in both regions. The mean over spheres gives them only in L.STG, because the RB slope in L.IFGtri is zero or positive (cell 94). |
| rsa-slope-ii-faster | not_reproduced | No cluster survives. The largest has 98 voxels and about 301 are needed (cell 96). |
| fig4c-ii-brain-behaviour | partially_reproduced | Mean over spheres, log RDM, Pearson, same blocks: L.STG blocks 5-6 r = 0.47, L.IFGtri r = 0.38 and 0.41, all p < 0.05. L.STG blocks 3-4 is never significant (cell 99). |
| fig4c-ii-correlation-grows | partially_reproduced | r grows in L.STG in nearly all readings. In L.IFGtri it grows in most mean-over-spheres readings but few single-RDM ones (cell 101). |
| fig4c-rb-no-brain-behaviour | not_reproduced | In the reading that supports the II claim, RB L.IFGtri blocks 3-4 has r = 0.429, p = 0.018. The single-RDM log reading has no significant value (cell 103). |
| fig5a-ii-increasing | not_reproduced | 0/7 in the main model, largest t 3.43. The single best variant reaches 5/7 (cell 107). |
| fig5a-ii-no-other-pattern | reproduced | No cluster survives for either pattern (cell 109). This is weak evidence, since the increasing pattern was not detected either. |
| fig6a-rb-decreasing | not_reproduced | 0/3 at FWER 0.05 under all readings (cell 111). |
| fig6b-rb-inverted-u | not_reproduced | At most 1/5 (R.PreCGv) at FWER 0.05 (cell 113). |
| fig6c-rb-increasing | not_reproduced | 0/3 at FWER 0.05 under all readings (cell 115). |

## B. Problems

1. **[affects a conclusion] ROI model, cells 65-72.** The notebook makes the mixed model the main reading. The claims file (O6b) says F(5,348) of the ROI ANOVAs implies group and block only.
   - The interaction drops from partially to not reproduced under cells-only.
   - The block effect drops to not reproduced under cells-only with a no-response regressor.
   - The group-effect absence fails under that same reading.
   - The paper does not name the ROI model. Both were run, so the choice must be stated as decisive.
2. **[affects a conclusion] Linear contrasts, cells 64 and 87, `Factorial.line`.** The linear weights are the author's assumption. The deposited headers (F(1,290), F(1,232)) support a 1-df test but not these weights. fig3b goes from at most 4/9 to 9/9 on this choice.
3. **[affects a conclusion] Error term for the group effect, `Factorial.group`, cells 83 and 89.**
   - It tests a between-participant effect against within-participant error. The docstring says so.
   - In my null simulation with a participant effect, it gave false clusters in 49 of 53 datasets; the two-sample test gave 0 of 53.
   - The sound group clusters are therefore probably an artefact of the paper's model, though the criterion asks for that model.
   - For fig4a-rsa-main-effect-group, the t-test still finds one left cluster (420 voxels, p = 0.023, peak in PostCG).
4. **[affects a conclusion] Regions for Figures 4B and 4C, cell 92.** No interaction cluster survived, so regions come from the authors' deposited clusters or from spheres on their peaks. Both were selected for this interaction in the same participants, so the profile signs in cell 94 are biased toward the claim.
5. **[affects a conclusion] Strategy models, `behaviour.py`.**
   - The model forms are assumed because Figure S3 was unavailable. Only 69-73% of winning classes agree with the deposited fits.
   - The deposited table has no six-parameter MDC; its "Grid/SPC" has five. The notebook's MDC wins 42 of 180 RB blocks, where the paper has only 14 II strategies in total.
   - The MDC's fixed unit also depends on the learner's group.
   - On synthetic data the code recovered CC, LC and random responders well, and UC less well at high noise.
6. **[does not affect a conclusion] Mask coverage, cell 5.** The complete mask keeps 30,116 of 68,870 voxels, with putamen at 0.34-0.39 and right PCC at 0.30. Only 3,401 of the 6,095 deposited group-effect voxels lie inside it. The 54+ variant does not change the main RSA outcomes, but it fills missing data with group means, which understates variance.
7. **[does not affect a conclusion] Cluster extents, `cluster_p`.**
   - The formula follows SPM, but it was conservative in 205 null simulations: FWER was 0.020 (F) and 0.005 (t).
   - The empirical 5% extents were about 20-30% smaller than the ones used. No target region would pass with that correction in the main readings.
   - The deposited extents of 60 and 80 voxels gave a cluster in 25-46% of null maps, so they are not FWER 0.05 at this smoothness.
8. **[does not affect a conclusion] Readings not run.** O7b (80 × 80 RDM) and O6d (single blocks) were not run, and O8b is not mentioned. The authors' script settles averaging and radius 3, the deposited df settle five windows, and the mean sphere size is 90.6. The numeric-block mixed model is also missing.
9. **[does not affect a conclusion] Perceptual RDM.** The main RDM uses log frequencies, as the Methods say. The authors' script, the deposited RDMs and r = 0.97 all point to raw frequencies. Both were run.
10. **[does not affect a conclusion] Units, cell 74.** The axis label "% signal" is wrong. The unit-event regressor peaks at 0.030, so the betas are about 34 times percent signal change.
11. **[does not affect a conclusion] Substituted preprocessing.** Normalization is a custom registration, not SPM12. T1-to-template correlation is 0.78-0.84, and the clock check in cell 6 is good. It could still contribute to the failed searchlight claims.
12. **[does not affect a conclusion] Region rule, `Atlas.hits`.** One overlapping voxel counts as found. In figs5b no listed peak lies in STG or SMG, so the STG hit may be spill-over from middle temporal clusters.

**Claims file.** I found no misreading that changes an outcome. Its O3 readings omit the "RT 0 for no response" treatment that yields the paper's RT numbers (F = 3.406 and 4.578).

**Checks that passed.** `rdm_fit`, `lss`, `lme` and `roi_anova` matched SciPy, direct least squares or statsmodels on synthetic data. Searchlight fits use no training or test split, so leakage does not apply. The paper states no chance level for a selection.

**Archive.** No claim is treated as blocked. The API does list this snapshot wrongly, as the notebook says: only 169 of its 1,461 paths match the 1,192 in the git tag. The tag holds 360 BOLD, 60 T1 and 360 events files. I also read the authors' small script `stRSA_sl_LSS.m`, from the unversioned S3 key; no imaging data were downloaded.

## C. What I could not check

- **Registration quality.** Overlays of EPI, T1 and template for several participants, or Dice values, would have allowed it.
- **Coverage of the paper's effects.** The share of each deposited cluster (Figures 4A, 5A, 6A-C) inside the complete and 54+ masks, and the statistic at each Table 1 peak, would show whether failures come from coverage or from weak effects.
- **Strength of region hits.** The number of overlapping voxels per region in `Atlas.line` would show which hits rest on a few voxels.
- **Source of the outlier mismatch.** Separate counts for intensity and movement per participant would help.
- **Strategy differences.** A cross-table of winning models against the deposited ones, and a five-parameter MDC variant, would locate the disagreement.
- **The two-sample RSA cluster.** A region-rule row for the t-test in cell 89 would show whether it reaches L.PreCG and L.IPL.
- **The paper's supplement.** Figures S1 to S6 were not supplied, so the exact model diagrams and the S4 and S5 maps remain unchecked.
