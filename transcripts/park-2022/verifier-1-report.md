**Verifier report, round 1: Park et al. (2022), ds004228 v1.0.1**

The claims file has 34 claims, 33 tested and 1 blocked. My outcomes are 27 reproduced, 1 partially reproduced, 5 not reproduced and 1 blocked. No attempt record was among my materials.

## A. Outcomes

"+1 s" is the notebook's added reading, with the event regressor read 1 s after each volume starts. "Base" is the set of (a) readings. "Deposited" means the authors' own per-child columns in the phenotype table.

| Claim id | Outcome | Reason |
|---|---|---|
| sample-demographics | reproduced | All eight values are within tolerance, and the ranges and race counts also match (cell 7). |
| ses-stress-descriptives | reproduced | All six values are within tolerance (cell 9). The dataset gives $200K for the open bracket, which settles O5. |
| parenting-composites | reproduced | All eight values are within tolerance (cell 11). |
| interrater-reliability | blocked (data_missing) | The snapshot has no per-pair ratings (checked in the archive, see below). |
| parenting-unrelated-to-demographics | reproduced | The smallest p is .111 under both race merges (cell 13). The printed F values match five unmerged groups, F(4, 25), so the paper's df appears to be wrong. |
| fig2-positive-negative-parenting | reproduced | r_s = −0.491, p = .0058 (cell 17). |
| fig2-ses-parenting | reproduced | Both correlations are within tolerance with p < .01 under every SES reading (cell 19). |
| fig2-stress-parenting | reproduced | r_s = −0.130, p = .493, and r_s = 0.336, p = .069 (cell 21). |
| motion-summary | reproduced | Deposited columns meet every part (0.204 mm, 3.10%, W 0.80 and 0.73, maximum 20.0%). Computed from the raw images, reading (a) gives 2.64% outliers (SD 3.61), which would be only partial (cell 37). |
| motion-age-ses | reproduced | Deposited: −0.234, p = .051, and −0.208, p = .085. With outliers computed here, age gives p = .28, which would be partial (cell 39). |
| fig3-event-regressors | not_reproduced | Interaction events sum to 90 s against 91 s with tolerance 0 (cell 23). The criterion allows "partially" only when all three durations match. The other eight values match, so this is a 1 s discrepancy. |
| fig4a-positive-affect-average | reproduced | 7 of 7 regions are present in every reading except O4b, which gives 5 (cell 45). |
| fig4b-negative-affect-average | reproduced | 5 of 5 regions, except O4b with 4 (cell 47). |
| fig4c-interaction-average | reproduced | 6 of 6 regions, except O4b with 5 (cell 49). |
| no-age-gender-stress-effects | reproduced, fragile | 0 of 18 maps at base. At +1 s there is a gender cluster of 166 voxels (cell 51); see B1. |
| fig5-ses-medial-ofc | not_reproduced | No significant cluster there or elsewhere in the region under any reading. The best z within 6 mm at base is 3.28, with 2 voxels above 3.1 where 154 are needed (cell 54). |
| ses-no-other-effects | reproduced, fragile | 0 of 5 maps at base. Seven of the ten readings and variants show a cluster for SES, negative affect, positive direction (cell 56); see B1 and B2. |
| fig6a-negative-parenting-vta | not_reproduced | No cluster in any reading. The best \|z\| is 2.76 at base and 2.87 at +1 s, against 5.32 (cell 58). |
| fig6b-negative-parenting-cerebellum | not_reproduced | No cluster at base (74 voxels, 147 needed) or at +1 s (7 voxels). O3b does give one at the printed place, 189 voxels, z 3.98 (cell 60); see B3. |
| whole-brain-cluster-values | not_reproduced | No cluster at base or +1 s. Under O3b both cerebellum values are in tolerance, which would be partial (cells 60 and 62). |
| negative-parenting-no-other-events | reproduced | 0 of 4 maps in every reading (cell 64). |
| positive-parenting-no-effects | reproduced | 0 of 6 maps in every reading (cell 66). |
| vta-cerebellum-robust-to-outliers | partially_reproduced | The cerebellum holds at base (p = .041). The VTA does not at base, O1b, O2b or O3b (p = .21 to .26), and passes only at the later timings (+1 s: p = .042). Deposited columns give the printed t values exactly (cell 68); see B1. |
| fig7a-amygdala-above-baseline-positive | reproduced | Deposited: t = 3.39, one-sided p = .0006. Computed: p = .051 to .088 at base, p < .005 at +1 s (cell 72). |
| fig7a-amygdala-below-baseline | reproduced | Deposited: t = −2.00 and −2.30, one-sided p = .025 and .012. Computed at base, only the interaction half holds (cell 74). |
| fig7a-amygdala-positive-greater | reproduced | Deposited: p ≤ .0013 in every O10 reading. The printed 3.73 and 4.01 equal an unpaired t-test with df 138, not a within-child test with df 68 (cell 76). |
| amygdala-positive-ses-null | reproduced | Deposited: t(64) = −0.49, p = .628. All readings agree (cell 78). |
| amygdala-positive-stress-marginal | reproduced | Deposited: t(62) = −1.80, p = .076. Computed mean Z agrees, but parameter estimates give p = .22 to .28 (cell 80). |
| fig7b-amygdala-negative-parenting | reproduced | Deposited: t(25) = −2.85, p = .009. Computed: p = .053 to .107 at base, .016 to .020 at +1 s (cell 82). |
| amygdala-negative-events-null | reproduced | Deposited: all p ≥ .34. All computed readings are also null (cell 84). |
| amygdala-interaction-stress | reproduced, from deposited values only | Deposited: t(62) = 2.09, p = .041. None of the 12 computed readings is significant (p = .094 to .50) (cell 86); see B4. |
| amygdala-interaction-ses-parenting-null | reproduced | Deposited: p = .34, .45 and .26 (cell 88). |
| amygdala-interaction-stress-not-robust | reproduced | Three outliers found. Deposited: t(59) = 1.34, p = .184. Three of the 12 computed readings give p < .05 (cell 90). |
| amygdala-negative-parenting-not-robust | reproduced | Three outliers found. Deposited: t(22) = −1.47, p = .154. All readings agree (cell 92). |

**Blocked claim, checked in the archive.** The API lists 289 files: 70 children's T1w and BOLD images with sidecars, the events file and its description, one phenotype table with its dictionary, and administrative files. The dictionary describes only average PARCHISY scores. No part of the claim can be tested.

## B. Problems

1. **[affects a conclusion] Effects and absences are judged on different timings (cells 0, 33, 51, 56, 68).**
   - Effects are decided on +1 s and absences on base. Timing is not one of O1 to O11, so the claims file does not settle which value counts as its (a) reading.
   - Using +1 s throughout makes `no-age-gender-stress-effects` and `ses-no-other-effects` not reproduced. Using base throughout makes `vta-cerebellum-robust-to-outliers` partial.
   - The split therefore favours agreement with the paper in all three cases.
   - +1 s is a plausible reading, since it is mid-volume as in FEAT. However, its agreement with the deposited values (mean r 0.790) barely exceeds +2 s (0.772), and no uncertainty is given.

2. **[affects a conclusion] Results near threshold are not stable, and the text contradicts the output (cell 26).**
   - Cell 26 says two earlier runs differed from "this one" because their SES map for negative affect had no cluster at volume times. This run has none there either (cell 56), so the text describes another execution.
   - Either the fixed seed does not make the run deterministic, or the text is stale.
   - The same cell says the VTA without outliers was not significant in those runs. This leaves `ses-no-other-effects` and `vta-cerebellum-robust-to-outliers` resting on one run.
   - The seed check covers one child's effect maps only, not any group outcome.

3. **[affects a conclusion] O3b was never combined with +1 s (`READINGS`, cell 41).**
   - Filtering the regressor (O3b) produces the cerebellum cluster almost as printed: 189 voxels at (−34, −42, −40), against 183 at (−34, −44, −42).
   - The claims file allows readings to be varied one at a time from base. But once +1 s decides for effects, O1b to O3b should be varied around it.
   - The conclusion for fig6b and the cluster values must state this dependence on O3b.

4. **[affects a conclusion] Deposited values decide the amygdala and motion claims (cells 0, 69).**
   - This is stated and reasonable, but it tests the authors' final regressions, not their imaging pipeline. It also bypasses O7 and O8.
   - For `amygdala-interaction-stress`, no computed reading supports the effect. Agreement with the deposited amygdala values is moderate (r = 0.66 to 0.82 at base).
   - The conclusions should say so for each claim.

5. **[does not affect a conclusion] The cluster columns are used inconsistently (cells 54, 68).** The deposited VTA and cerebellum columns are regressed on negative parenting, but `parent_child_ses_zstat1` is never regressed on SES. It would show whether the medial OFC result exists in the authors' own values, though not whether a cluster is significant.

6. **[does not affect a conclusion, but limits the nulls] Many preprocessing substitutes (`run_child`).**
   - Realignment, brain mask, tissue masks, boundary registration and template all differ from the paper's. They are disclosed.
   - The failures for fig5, fig6a and fig6b may come from these substitutes, not from the paper.
   - OpenNeuro's API also lists an fMRIPrep derivative, `ds004228-fmriprep`, which the notebook does not mention. I did not inspect its contents.

7. **[does not affect a conclusion] Undisclosed small departures.** Registration uses a mean functional image where the paper says median. Group models on maps computed here use the deposited outlier counts as covariate, while the subject-level regression used counts computed here (equal in 32 of 70 children).

8. **[does not affect a conclusion] The region rule is lenient (cells 45 to 49).** One voxel is enough, and the significant maps cover about 9 to 15% of the brain (O4b 6 to 14%). The counts are in the hundreds or more, so the outcomes hold, but the test is not very specific. This rule comes from the claims file.

9. **[does not affect a conclusion] Three children have no measurable movie response (cell 30).** sub-39, sub-60 and sub-61 are kept, as in the paper, with no sensitivity check.

10. **[does not affect a conclusion] Sign display in `located` (cells 58, 60).** "Best z" is printed negative, while "z at printed peak" is printed positive for the same direction of effect.

**Helper functions on synthetic data.**
- `flame1` matched an independent REML fit (largest difference in t 0.0015).
- `smoothness` recovered 3.92 voxels for a true 4.0.
- `clusters` gave 1 false positive in 82 null maps.
- `realign` had a mean error of 0.04 mm.
- `hp_matrix` and `design` behaved as intended.

I found no leakage between training and test data, no unit errors and no hard-coded results. I found no place where the claims file misreads the paper.

## C. What I could not check

- **The missing second in the interaction events.** Printing the rows of `task-piper_events.tsv` would show whether one event is a second short.
- **Stability of group results.** Group outcomes from at least one more full run, with the same seed and another seed, would settle B2.
- **+1 s combined with O1b, O2b and O3b.** Cluster tables for these would settle B3.
- **The medial OFC effect in the authors' values.** A regression of `parent_child_ses_zstat1` on SES and the covariates would show it.
- **The comparison of `flame1` and `clusters` with FSL (cell 40).** It is stated but not run. Its printed output would confirm it.
- **Registration, tissue masks and boundary registration.** I did not test these, because ANTs was not installed. Per-child overlays of the amygdala, VTA and medial OFC, with signal dropout, would help judge the three whole-brain failures.
- **The timing choice.** A bootstrap interval on the agreement difference between base, +1 s and +2 s would show whether +1 s is really preferred.
