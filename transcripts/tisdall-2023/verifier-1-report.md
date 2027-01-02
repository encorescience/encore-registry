**Verifier report, round 1: doi:10.3758/s13415-022-01060-6 on ds004711 v1.0.0**

The claims file has 39 claims, and the notebook tests all of them. My outcomes are 26 reproduced, 11 partially reproduced, 2 not reproduced and 0 blocked. They match the outcomes the notebook's cells print. Several imaging outcomes are fragile (section B).

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| osf-participant-link | reproduced | 175 of 175 rows match exactly one participant, with no duplicates (cell 7). This relies on a scoring variant (B9). |
| tableb1-risk-taking-no-difference | reproduced | p = 0.62, 0.77 and 0.14. All six means are within tolerance (cell 15). |
| tableb1-earnings | reproduced | Recorded earnings are 7.003 and 5.899, difference 1.104, t(174) = 4.43. The equations reading fails, but one reading is enough. |
| figb1-earnings-by-age-group | reproduced | 6.40, 6.45 and 6.50 CHF under recorded earnings. |
| figb2-bart-index-correlations | reproduced | 0.836, 0.698, 0.430 and -0.730. The reaction time r is -0.09 or -0.10. |
| fig4a-immediacy-choice | reproduced | 0.545 against 0.465 under E3b. E3a also passes. |
| fig4c-reward-difference-choice | reproduced | The order, the crossing at 15% and all eight values hold under both readings. |
| fig4def-reaction-times-flat | reproduced | All five values are within tolerance (2.06, 2.02, 2.09, 2.16, 1.95 s). |
| figb4-dd-index-correlations | reproduced | 1.00 and 0.91. Reaction time correlations are at most 0.093. |
| figb5-bart-average-map | partially_reproduced | Insula, ACC and the vmPFC decrease are found. Accumbens reaches t = 4.20 against a threshold of 5.18, and fails under every reading. |
| figb5-bart-parametric-map | partially_reproduced | Insula and ACC increase and vmPFC decreases. Accumbens shows no increase (max t 0.78) and a significant decrease (min t -6.42). |
| figb5-linear-exponential-no-difference | not_reproduced | 4 voxels exceed the threshold (t = 5.44 against 5.20). At least 1 voxel does under every reading. |
| figb5-immediacy-map | reproduced | All four regions are found under all readings and both masks. |
| figb5-delay-no-difference | not_reproduced | 4 voxels under the deciding C1c/C2b (t = 5.41 against 5.19), 3 of them labelled right and 1 left white matter. C1a gives none. |
| fig5-behaviour-converges-within-task | reproduced | 0.907, 0.929 and 0.699. Correlations across tasks are at most 0.053. |
| fig5-average-and-parametric-similar | partially_reproduced | 0.32, 0.47, 0.27 and 0.34 are all positive, above 0.15 and above the lex pairs, but outside tolerance. No reading reproduces. |
| fig5-dd-contrasts-separate | reproduced | All 12 within-contrast pairs are at least 0.20. Exactly 12 of 16 across pairs are below 0.15, which is the minimum. |
| fig5-pumps-sporadic-dd-choice-uncorrelated | reproduced | 16 of 36 BART pairs and 1 of 8 delay discounting pairs. All 72 combinations agree. |
| fig5-age-bart-activation | reproduced | -0.164, 0.167, -0.232 and 0.184. B2b with mask 0.2 gives partial. |
| fig5-age-no-association | reproduced | The largest absolute r is 0.127. |
| fig5-age-covariates | reproduced | Under n = 168: -0.227, -0.447 and 0.555. Pairwise alone would be partial. |
| table1-mostly-null | reproduced | 641 null against 624 ± 62.4, and 631 to 650 over all readings. |
| table1-significant-effects | partially_reproduced | No combination meets both counts. 60 of 96 combinations with mask 0.2 meet one. The deciding readings (26 and 101) meet neither (B5). |
| table1-permutation | reproduced | 127 significant, p = 0.042, and 0.030 to 0.044 over five seeds. This is close to 0.05 (B4). |
| fig6-age-insula-average | partially_reproduced | 11 of 32, all negative. The paper has 8. |
| fig6-age-insula-parametric | partially_reproduced | 32 of 32 negative, R² 0.048. The paper has 24 and 0.07. |
| fig6-age-mpfc-average | partially_reproduced | 6 of 32 positive. The paper has 22. |
| fig6-age-mpfc-parametric | partially_reproduced | 16 of 32 positive, R² 0.022. The paper has 32 and 0.12. |
| fig6-age-nacc-average | partially_reproduced | 29 of 32 negative. The paper has 6. |
| fig6-age-mpfc-linear-exponential | partially_reproduced | 6 of 32 negative. The paper has 16. |
| fig6-age-mpfc-delay | partially_reproduced | 3 of 32 negative, smallest p 0.047. The paper has 32. Six of 12 reading and mask combinations give 0. |
| fig6-age-exponential-pumps | reproduced | 4 of 32, all positive. |
| fig6-no-age-effect-bart-pumps | reproduced | 0 of 64. |
| fig6-no-age-effect-immediate-choice | reproduced | 0 of 32. |
| fig6-no-age-effect-immediacy | reproduced | 0 of 128 under all readings. |
| fig6-no-age-effect-nacc-dd | reproduced | 0 of 64 under all readings. |
| fig6-no-age-effect-nacc-parametric | reproduced | 0 of 32 under all readings. |
| fig6-no-age-effect-thalamus | reproduced | 0 of 160 under the deciding readings, but the smallest p is 0.052 (B1 to B3). |
| fig6-outcome-matters-more-than-covariates | reproduced | SD 0.112 against 0.008, and 0.296 against 0.072. It holds in every row. |

## B. Problems

1. **[affects a conclusion] Rule added after results were seen** (cell 34, `coregister`).
   - The 3% rejection rule was added after a first full run. It changes one participant, sub-013.
   - In that first run the thalamus claim had one significant specification (p = 0.050), so it would have been not reproduced. It now passes at p = 0.052.
   - The change is disclosed and has an anatomical reason. Even so, the thalamus outcome rests on it, and the counts without the rule are not computed.

2. **[affects a conclusion] Analysis mask at 0.2 of the global mean** (`MASK_THRESHOLD`, cells 31 and 37).
   - This is the author's own assumption, in place of SPM12's default of 0.8. It is stated, and 0.8 is run as a variant.
   - The reason given is sensible: 0.8 keeps only 28% of accumbens voxels.
   - With 0.8 under the deciding readings, thalamus becomes not reproduced (4 of 160) and fig5-average-and-parametric-similar becomes not reproduced.
   - These two outcomes should be described as conditional on the mask.

3. **[affects a conclusion] One registration seed, with outcomes at the threshold** (`normalize`).
   - SyN uses random sampling with a single seed, and no second seed was tried.
   - Four outcomes could flip with small numerical changes: thalamus (p = 0.052), the two voxelwise absence claims (4 voxels each), and fig5-dd-contrasts-separate (exactly 12 of 16).
   - Replacing SPM12's unified segmentation with ANTs is a stated and reasonable assumption. Its effect on these margins is unknown.

4. **[affects a conclusion] Permutation test run only under the deciding readings** (cell 75).
   - Over the other readings the number of significant specifications goes down to 118 (768 - 650, cell 71).
   - The 95th percentile of the shuffled sets is 111 to 121 in the draws with replacement. Under some readings p could therefore pass 0.05.

5. **[affects a conclusion] Different rules for choosing the reading** (cell 73 against `effect`).
   - Cell 73 takes the best outcome over the mask 0.2 combinations, while the deciding readings print "not_reproduced".
   - The criterion's wording ("under one combination of readings") supports this, so I accept partial. The conclusion should say that the deciding readings meet neither count.

6. **[affects a conclusion] Alignment is not shown** (cells 32 and 33).
   - Coregistration shifts reach 4.74 mm (BART) and 7.89 mm (delay discounting). Only sub-013 is rejected, and no overlay for any participant is shown.
   - `process_subject` has a `qc` option, but `_init` never sets it, so it is unused.
   - The paper says all volumes were inspected by eye.
   - Accumbens is the region that fails in both BART maps, and its average-contrast values agree least with the paper's (r = 0.46). Misalignment or signal loss there cannot be told apart from a real difference.

7. **[does not affect a conclusion] B1c outcomes are left out** (cell 38).
   - B1c leaves out cash-out displays and the pump that explodes. It matches the paper's parametric values better in all four regions or equally well.
   - The Supplement says every display until a pump or cash-out is modelled, so leaving B1c out of the decision is right. Its age-effect counts should still be shown, as it may explain the gap for `mpfc_par` and `ains_par`.

8. **[does not affect a conclusion] Prose that disagrees with outputs.**
   - Cell 36 says 56 of 534 runs, 48 of them below 0.3. The output of cell 35 says 57, which leaves 49.
   - Cell 39 pairs 0.80 (MPFC, B1c with B2a) with 0.89 (insula, B1c with B2b). These come from different models. B1c with B2a gives 0.80 and 0.88.

9. **[does not affect a conclusion] The link uses an unlisted scoring** (cell 7).
   - Matching uses the mean of the two runs' means, and E3a. Cell 6 says only "adjusted pumps".
   - The claims file's E1 does not list this reading. The paper appears to have used it: its printed t(174) = 0.34 equals the run-means value (0.342), not E1a's (0.490).
   - This is a gap in the claims file. Wherever the variant was run, the outcome is the same.

10. **[does not affect a conclusion] Event timing is only loosely confirmed** (cell 35).
    - Delay discounting peaks on average 1.6 s before the stored times, with r = 0.12 at the stored times. The notebook says this is not proof for every run.

**Checks that passed**
- **Synthetic tests:** I ran slice timing, realignment, the HRF regressor and the high-pass basis. I also ran the one-session BART B1a contrasts and all six delay discounting models. All recovered the known values.
- **Estimability:** both contrasts are estimable in the rank-deficient C1c model.
- **Specification curve:** `spec_curve` equals direct OLS to 1e-15. In the notebook it returns the paper's exact counts from the paper's own table.
- **Group threshold:** `group_test` gave a one-sided false positive rate of 2.8 to 4.2% at a nominal 5%, so it is slightly conservative. Too lenient a threshold does not explain the two not reproduced maps.
- **Use of the paper's table:** its VOI values and task indices are used only for linking and for checks. They decide no outcome of the paper's claims.
- **Claims file against the paper:** I found no misreading in the passages I checked, apart from the E1 gap in B9.
- **Chance level and leakage:** there is no decoding or training step, so neither applies.

**Blocked claims:** the notebook treats none as blocked. The archive's file list (1,666 files) and sidecars agree with the notebook on slice times, units, the 2 s explosion and the two T1w images of sub-112.

## C. What I could not check

1. **Alignment per participant.** Add T1w and functional overlays on the template, at least for sub-013, the largest shifts and the accumbens.
2. **Effect of the sub-013 rule.** Add the thalamus and Table 1 counts with the rule off, and with sub-013 left out.
3. **Effect of the registration seed.** Add VOI values and the four borderline outcomes for a second seed, or for a subset of participants.
4. **Permutation p under other readings.** Add p for each BART and delay discounting reading and both masks.
5. **Age effects under B1c.** Add the significant counts for the parametric outcomes.
6. **Differences from SPM12 itself.** I did not rerun the images, so I cannot say how much of the gap in activation values comes from the replacement pipeline. SPM12 output for a few participants would show it.
7. **The paper's OSF code and docs/protocol.md.** Neither was among my materials, so I relied on the claims file's description of the code and on your instructions.
