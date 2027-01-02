**Verifier report, round 1: Direito et al. (2021), ds004142 v1.0.1**

The claims file has 20 claims, 17 tested and 3 treated as blocked. My outcomes are 11 reproduced, 4 partially reproduced, 2 not reproduced and 3 blocked. Where readings disagree, I used the notebook's primary reading (cell 0), or the claims file's first-listed reading if cell 0 names none.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig2-target-identified | reproduced | All 10 participants have t > 5 on both sides in every smoothed reading, for both outlines (cell 16). One unsmoothed reading gives 9 of 10, and the fewest voxels inside the atlas outline is 1. |
| text-target-volume | blocked (data_missing) | The authors' hand-drawn masks are not deposited. A rebuilt mask cannot test the number, as the claims file says. |
| text-threshold-tau | not_reproduced | 0 of 16 readings match all three values (cell 18). The first reading gives mean 0.41 (in range), lowest 0.15 (needs 0.306 to 0.374) and highest 0.64 (needs at least 0.666). The criterion has no partial condition. |
| table1-condition-clusters | reproduced (borderline) | The primary map finds 12 of 15 by rule (a) and 13 by rule (b); the cut-off is 12 (cell 32). Two of five seeds give 11, and maps without AR give 9 or 10 by rule (a) at 10 voxels. About 7 of 15 random positions would also match. |
| fig3-reward-salience-clusters | reproduced | Rule (a) finds 5 of 5 in all maps and seeds (cells 34, 52). Rule (b) misses the left striatum in 6 of 8 rows, which would be partial. |
| text-target-no-condition-difference | reproduced | Primary F(2,18) = 0.462, p = 0.637. The lowest p over all 20 readings is 0.175 (cell 20). |
| fig4-success-declines | partially_reproduced | Means are 1.22, 0.88, -0.18 and 0.14, so transfer is above NF2. Transfer is below training in 16 of 16 readings, and the means fall at every step in 0 of 16 (cell 22). |
| text-four-of-ten-modulate | reproduced | The one-GLM count is 4 (01, 07, 09, 10) in the primary reading and all seeds (cells 24, 52). Smoothed data without AR never give 4 (8 of 32 method rows). |
| fig5-response-shape | partially_reproduced | The shape holds for 4OMI in 32 of 32 readings and for 2OMI in 0 of 32. 2OMI peaks at 20 or 22 s, at or after the block's last volume (cell 26). |
| fig5-peak-4omi-higher | reproduced (fragile) | The primary difference is +0.0052%, and 24 of 32 readings agree. It falls to +0.0006% under three seeds, and only 2 of 4 participants show the order (cells 28, 52). |
| fig6-threshold-unrelated-to-success | not_reproduced (borderline) | Primary NF2 r = -0.633, p = 0.049, and the criterion fails if either run is significant (cell 30). 123 of 128 combinations and three of five seeds are not significant. |
| fig7ab-putamen-active | reproduced | Both putamina are above zero for 2OMI and 4OMI in 8 of 8 readings (cell 38). The 2OMI block mean alone does not differ from zero (p about 0.43). |
| fig7ab-putamen-4omi-greater | reproduced | 4OMI is greater in both putamina in 8 of 8 readings, including spheres not selected by the ANOVA (cell 40). |
| fig7cd-insula-4omi-greater | partially_reproduced | Both sides are active and 4OMI exceeds 2OMI. On the block mean the insula difference is not smaller than the putamen's (+0.0529 against +0.0516; cell 42). The two measures together give 9 partial and 7 reproduced. |
| fig7ef-dmn-deactivation | reproduced | Both regions are below zero in 8 of 8 readings (cell 44). The left middle temporal region is always the 8 mm sphere, as no cluster was found there. |
| fig8-positive-stronger | reproduced | Positive exceeds negative in 4 of 4 regions in 16 of 16 readings (cell 46). See problem 4. |
| fig9-valence-betas | partially_reproduced | With motion-imagery cues, positive is higher in 6 of 6 regions and significant in 3 (paired) or 4 (fixed effects) (cell 48). With all cues the result is "not" in every reading. |
| text-ventral-striatum-valence | reproduced (fragile) | In the cluster with motion cues, the curves agree and the betas are +0.14 and -0.39, paired p = 0.040 (cell 50). Fixed effects give p = 0.093, paired tests without AR are significant in 0 of 8, and no all-cues reading shown is significant. |
| text-worse-than-previous-study | blocked (data_missing) | It needs the t-values of Sousa et al. (2016), which are not in the paper or this dataset. |
| text-debriefing-distracting | blocked (data_missing) | No debriefing or phenotype file is deposited. |

**Blocked claims, checked on OpenNeuro.** Version 1.0.1 has 189 files. Outside the subject folders there are only the README, `CHANGES`, the description, participant, scans and task files, and `.gitattributes`.
- **Target volume:** no part can be tested.
- **Previous study:** my keyword searches showed no dataset matching Sousa et al. Only the success rates can be set side by side (40% against 85% and 75%), and the claims file says these do not settle the claim.
- **Debriefing:** the README repeats the abstract and contains no reports, so no part can be tested.

## B. Problems

1. **[affects a conclusion] Primary readings are not fully declared (cell 0).** The table names no primary for cue set, other GLM predictors, paired or fixed-effects test, cluster or sphere, clustering rule, or insula measure. These decide fig7cd, fig9, the ventral striatum claim and partly fig3. `outcomes()` fixes them silently (cluster, motion cues, events only, paired t, block mean).
2. **[affects a conclusion] fig6 rests on a threshold that does not reproduce.** Its tau matches the paper in 0 of 16 readings. Recomputing from the rounded printed values gives r = -0.62, p = 0.055. Dropping sub-10 gives p = 0.31, and dropping sub-08 gives p = 0.17. The result should be stated as fragile, not as evidence of a relation.
3. **[affects a conclusion] table1 depends on the seed and has a high chance level.**
   - Outcomes split 3 to 2 across seeds.
   - The left precentral and left IFG/insula entries are matched by the same 18,846 mm3 cluster.
   - Both middle frontal positions have no covered voxels, so rule (a) could hardly find them.
   - Rule (b) accepts any surviving voxel anywhere in a large region, and no chance level is given for it.
4. **[affects a conclusion] Valence differences exist before the cue (cells 46, 50).**
   - Before the cue, positive and negative differ by 0.210 against 0.009 in the left insula and 0.110 against 0.007 in the left putamen.
   - Cues were chosen from ongoing activity, so this is partly circular. The paper shares the flaw.
   - The outcomes stand by the criteria, but they do not show a response to valence.
5. **[affects a conclusion] No test without sub-04.** This participant moves up to 18 mm, with framewise displacement up to 13.4 mm. In the ventral striatum the negative curve dips to -0.57% at -2 s with a very wide SEM, which suggests one outlying participant. The cue curves have no spike correction. Only sub-06 is ever left out (fig4, table1).
6. **[affects a conclusion] sub-06 is truncated but stays in most analyses.** All five runs are cut short, and it has no recorded positive cue. Valence tests therefore use 9 participants for positive and 10 for negative curves. There is no variant without it for fig6, fig7 or fig8.
7. **[does not affect a conclusion] The t > 5 box size is the author's choice (`region`).** It averages 4,085 mm3 (1,776 to 6,672), above the paper's 3,030. The box is varied only for tau, and no variant matches all three values. The 3,024 mm3 reading covers the other target claims.
8. **[does not affect a conclusion] The 1 mm reading of the 10-voxel rule was not run as written (cell 32).** The notebook uses at least one 3 mm voxel (27 mm3) instead of ten 1 mm voxels (10 mm3).
9. **[does not affect a conclusion] fig5 uses only the one-GLM, one-sided set of successful participants.** The two-sided set is identical in the primary reading. The other run combinations were not tried.
10. **[does not affect a conclusion] Brief-event betas are scaled to unit area (`regressor`).** An event with beta 1 peaks at 0.19, so sizes should not be compared with Figure 9's bars as cell 48's plot does.
11. **[does not affect a conclusion] Claims file, fig4.** The paper says only "a trend for a slight decrease". Requiring a fall at every step is stricter than the text and comes from Figure 4's line.

**Checks that passed**
- **Synthetic tests:** slice timing, motion recovery up to 10 mm, the response function (peak 5 s), GLM betas, ANOVA, FDR and block indexing all behave correctly.
- **Serial correlation:** on autocorrelated noise, the one-sided false-positive rate is 7% with AR(2) and 17% without. This supports the AR(2) choice, and BrainVoyager's guide confirms it as the default.
- **Condition labels:** mapping `two_directions` and `CrossMoving` to 4OMI is well argued from the localizer.
- **Leakage:** the target region comes only from the localizer. The fig7 clusters come from the same data, but the spheres give the same direction.
- **Hard-coding:** I found no hard-coded results. Paper values are used only for comparison.

## C. What I could not check

- **`docs/protocol.md` and `docs/archives/`** are not in my directory, so I followed your instructions and the claims file's summary of the rules.
- **Values read from Figures 4, 5, 7 and 9.** I had only the paper's text.
- **Registration and real-data motion correction.** I did not run ANTs. The overlay (cell 5) looks acceptable but shows one slice. Per-participant overlap scores and sub-04's realigned volumes would help.
- **Who drives the ventral striatum and fig8 results.** Per-participant cue curves and betas, with versions without sub-04 and sub-06, would settle this.
- **fig6 robustness.** Unrounded tau and t values, with leave-one-out correlations, would settle this.
- **Chance level of matching rule (b)**, and a count of distinct clusters matched in table1.
- **Seed effects on the non-primary readings.** Cell 52 re-judges only the primary ones.
