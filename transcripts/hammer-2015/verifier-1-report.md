# Verification report, round 1: Hammer et al. (2015) on ds002424 v1.2.0

I judged on the notebook's main analysis: the strict sample (19 ADHD, 20 NC), reading (a) of each open detail, and corrected p-values. Where another reading changes the outcome, I say so. The claims file has 55 claims. My outcomes are 19 reproduced, 9 partially reproduced, 27 not reproduced and 0 blocked.

## A. Outcomes

Cell numbers are 0-based indices. "px4" is the Bonferroni-corrected p.

| Claim | Outcome | Reason |
|---|---|---|
| table1-adhd-symptoms | partially_reproduced | Both tests hold (p ≤ 1e-13). The ADHD K-SADS mean is 15.42, outside 14.4 ± 0.49 (cell 21). |
| table1-iq-lower-in-adhd | partially_reproduced | p = 0.032 with ADHD lower. The ADHD mean is 108.4, outside 103.0 ± 3.7 (cell 23). |
| table1-age-matched | partially_reproduced | p = 0.37. The NC mean is 10.63, outside 10.9 ± 0.22 (cell 25). |
| table1-no-head-movement-difference | reproduced | 0 of 12 tests are significant under (a) and (b) (cell 27). In the wide sample, reading (b) gives one. |
| head-displacement-below-voxel | reproduced | Group means are at most 0.43, 0.52 and 1.58 mm (cell 29). Reading (b) fails: 12 of 156 scans reach a voxel's size. |
| fixation-near-ceiling | reproduced | 0.959 and 0.990 over all trials; 0.903 and 0.981 on colour changes (cell 32). |
| table2-aprime-means | not_reproduced | 2 of 8 means are within tolerance (cell 34). The matched `table1` set reaches 4 of 8, but it is not an O1 reading. |
| aprime-three-way-interaction | not_reproduced | p = 0.36; no sample or O2 reading falls below 0.10 (cell 37). |
| aprime-group-by-feedback | not_reproduced | F = 0.00, p = 0.999; the lowest p in any variant is 0.43 (cell 39). |
| aprime-reward-main-effect | reproduced | p = 0.023, large reward higher (cell 41). It depends on the sample: wide gives 0.073, `table1` 0.076. |
| aprime-group-main-effect | reproduced | p = 0.004, NC higher; holds in every variant (cell 43). |
| fig2a-adhd-best-with-large-reward-feedback | not_reproduced | LR-FB has the highest mean, but no test is significant even uncorrected (lowest p 0.072, cell 46). |
| fig2a-adhd-single-factor-no-gain | reproduced | Uncorrected p = 0.57 and 0.47 (cell 48). |
| fig2a-nc-best-with-large-reward-no-feedback | not_reproduced | LR-noFB has the highest mean, but p = 0.70, 0.48 and 0.16 (cell 50). |
| fig2a-nc-above-adhd-three-conditions | partially_reproduced | Only SR-FB passes (px4 = 0.016). The others are 0.086 and 0.090 (cell 52). |
| fig2a-large-reward-feedback-near-significant | reproduced | px4 = 0.152, not below 0.10 (cell 54). It is 0.013 in the `table1` set. |
| table2-hit-rate-means | not_reproduced | 2 of 8 are within tolerance (cell 56); the `table1` set reaches 6. |
| hit-rate-three-way-interaction | not_reproduced | p = 0.155 (cell 58). The wide sample gives p = 0.043 in the right direction, which would be reproduced. |
| hit-rate-group-by-feedback | not_reproduced | p = 0.42; the lowest in any variant is 0.30 (cell 60). |
| hit-rate-group-main-effect | reproduced | p = 0.005, NC higher (cell 62). |
| fig2b-group-differences-except-large-reward-feedback | partially_reproduced | LR-FB is not significant (0.45). LR-noFB (0.005) and SR-FB (0.035) pass; SR-noFB (0.089) does not (cell 64). |
| fig2b-adhd-highest-with-large-reward-feedback | partially_reproduced | LR-FB has the highest mean (0.542) with no significant test. The criterion counts this as partial (cell 66). |
| fig2b-nc-no-condition-differences | reproduced | No corrected p is below 0.37; the lowest uncorrected is 0.092 (cell 68). |
| hit-rate-nc-above-chance | reproduced | All px4 ≤ 0.021 (cell 70). Only LR-noFB is below 0.001. Chance is 0.5, as in the paper. |
| hit-rate-adhd-above-chance-only-large-reward-feedback | not_reproduced | LR-FB: mean 0.542, t = 0.71, px4 = 1 (cell 72). |
| table3-symptoms-predict-accuracy | not_reproduced | All r are negative, but only SR-FB of the three is significant (0.016; the others 0.117 and 0.119). Partial needs two (cell 74). |
| table3-iq-does-not-predict-accuracy | reproduced | Lowest px4 = 0.063 (cell 76). Wide with O2b gives 0.039. |
| reaction-time-no-differences | reproduced | No effect is below 0.05 on means, but not all exceed 0.20 (lowest 0.122). The hits-median variant has Reward p = 0.047 (cell 78). |
| table4-activated-network-nc | partially_reproduced | 5 of 9 found (cell 84). O8b finds 8, which would be reproduced; the wide sample finds 4. |
| table4-deactivated-network-nc | partially_reproduced | 5 of 9 found (cell 86). Movement regressors (O6b) leave 1. |
| fig3ab-nc-broader-task-response | reproduced | 15 against 4 clusters, and 10 against 2 regions; holds in every variant (cell 88). |
| fig3b-adhd-greater-posterior-deactivation | not_reproduced | No region holds in any variant; NC has more voxels wherever either group has any (cell 90). |
| table5-mfg-group-by-feedback | not_reproduced | G×F p = 0.16 and 0.33; none significant in any variant (cell 94). |
| table5-meofc-group-reward-feedback | not_reproduced | p = 0.86 and 0.31 (cell 96). |
| table5-right-insula-three-way | not_reproduced | p = 0.23 (cell 98). A Feedback main effect appears instead (p = 0.006). |
| table5-other-frontal-no-effects | not_reproduced | l-AntI has a Reward effect, p = 0.017 (cell 100). |
| fig3c-mfg-group-difference-without-feedback | reproduced | Both no-feedback differences are larger in both fROIs (cell 102). Only r-MFG LR-noFB is significant. |
| fig3c-meofc-group-difference-small-reward-feedback | not_reproduced | SR-FB px4 = 0.56, and NC's largest deactivation is in SR-noFB (cell 104). |
| fig3c-right-insula-group-difference-large-reward-no-feedback | not_reproduced | px4 = 1.0 in LR-noFB (cell 106). |
| fig3c-six-frontal-group-differences | not_reproduced | 2 of 6 (MeFG, r-MFG); partial needs 3 (cell 108). O4b, O8b and grown regions reach 3 or 4. |
| rena-three-way-interaction | not_reproduced | p = 0.40 (cell 112). Only O4b combined with O11b falls below 0.10 (0.060). |
| rena-group-by-feedback | not_reproduced | p = 0.46; the lowest in any variant is 0.105 (cell 114). |
| rena-group-by-reward | not_reproduced | p = 0.94 (cell 116). |
| rena-group-main-effect | reproduced | p = 0.0004, ADHD lower; holds in every variant (cell 118). |
| fig4a-adhd-highest-with-large-reward-feedback | not_reproduced | LR-FB is highest by 0.004. The one uncorrected result (p = 0.034) becomes 0.14 corrected (cell 120). Reading O3b would make it partial. |
| fig4a-nc-no-condition-differences | reproduced | The lowest uncorrected p is 0.134 (cell 122). |
| fig4a-group-differences-except-large-reward-feedback | partially_reproduced | LR-FB 0.32 and LR-noFB 0.002, but SR-noFB 0.091 and SR-FB 0.077 (cell 124). Several variants pass all three. |
| fig4b-no-within-group-correlation | reproduced | Lowest px4 = 0.87 (cell 126). |
| all-trials-qualitatively-similar | reproduced | 6 of 6 kept (cell 128). Five of the six were non-significant to begin with, so this is weak evidence. |
| fig5a-right-spl-group-difference | not_reproduced | No significant cluster includes r-SPL in any variant (cell 132). |
| fig5c-left-temporal-group-difference | not_reproduced | No significant cluster (cell 134). O9b gives one of the expected sign with 44 STG and 50 MTG voxels, p = 0.022, which would be reproduced. |
| fig5-no-group-difference-large-reward-feedback | reproduced | 0 clusters, lowest p 0.38 (cell 136). Weak evidence, because no condition has a cluster. |
| fig5-group-differences-other-conditions | not_reproduced | 0 of 3 conditions (cell 138). O4b, O9b and "1-back not modelled" give 2, which would be partial. |
| fig5-prefrontal-differences-restricted | not_reproduced | None of the five detected (cell 140). O4b detects 3, which would be partial. |
| fig5e-parietal-temporal-patterns | not_reproduced | r-AntI is largest in SR-FB and MeOFC in SR-noFB, so neither pair holds (cell 142). |

## B. Problems

1. **[affects a conclusion] The main sample is narrower than the claims file's O1(b)** (`select`, cells 3 and 18).
   - O1(b) lists the K-SADS cut-offs, combined type, right-handedness and four tasks. That corresponds to the `wide` sample.
   - `strict` also requires a prior diagnosis, no anxiety or depression, and a reviewed file. The paper's text supports most of this, but the notebook does not flag it as a departure from O1(b).
   - Using `wide` would move aprime-reward-main-effect to not reproduced and hit-rate-three-way-interaction to reproduced.

2. **[affects a conclusion] Two ADHD boys are dropped from the behavioural claims because of movement** (cell 18).
   - sub-12 (10 images over 4 mm) and sub-57 (10 and 12) barely exceed the paper's "up to 9", counted with the notebook's own realignment.
   - The paper gives no movement exclusion for behaviour.
   - Without them, ADHD sets of 17 that fit Table 1 fall from 5058 (cell 9) to 82 (cell 80). The paper's sample may well have included at least one of them.
   - No variant keeps them. Several behavioural results are borderline (px4 of 0.086 to 0.090), so outcomes could shift. The head-movement claims are also tested after removing the worst movers.

3. **[affects a conclusion] The 1-back block is a modelling choice not stated as an assumption** (`design`, `MAIN`).
   - Each scan holds a 1-back block that the paper never mentions. The main model gives it a regressor, which is reasonable, and a variant omits it.
   - The variant matters: fig5-no-group-difference-large-reward-feedback flips to not reproduced (a 560-voxel cluster, p < 0.0001). fig5-group-differences-other-conditions rises to partial.

4. **[affects a conclusion] Imaging outcomes depend on the reading**, so each should be reported with its variants.
   - O8b changes table4-activated-network-nc.
   - O9b changes fig5c-left-temporal-group-difference.
   - O4b changes fig5-prefrontal-differences-restricted and fig3c-six-frontal-group-differences.
   - O6b and O10b change fig5-no-group-difference-large-reward-feedback.

5. **[does not affect a conclusion] Three of the seven frontal fROIs are not Table 4 clusters recovered here** (`regions`, `grow`, cell 92).
   - MeFG, l-AntI and r-AntOFC are regions grown to the printed volume. MeFG is grown where the best t is only 2.31.
   - The rule is stated. table5-other-frontal-no-effects also fails with 8 mm spheres (l-AntI Feedback p = 0.020).

6. **[does not affect a conclusion] Winsorising changes far more data than in the paper** (`rena`, cell 110). Values are replaced in 13 boys, against one in the paper. The rule follows the text literally, so the beta distributions differ from the authors'.

7. **[does not affect a conclusion] The reference image may be a different one** (`REF = 23`). The files have 139 volumes because 6 of 145 were discarded. The paper's 24th image could be the file's 18th. This is not stated, and it could move the borderline counts in problem 2.

8. **[does not affect a conclusion] The implicit mask removes much of some Table 4 regions** (cells 84 and 86). Only 14% of the r-IOC neighbourhood, 33% of l-Angular and 58% of r-AntOFC is searched. Finding them all would still give 6 and 7 of 9, which is partial.

9. **[does not affect a conclusion] The onset check is coarse** (cell 14). It uses four scans and 4 s steps. It rules out a 12 s offset but not one of about 2 s.

10. **[does not affect a conclusion] The r-SPL "cluster" in cell 142 is not meaningful.** It has 32 voxels, 1 of them in r-SPL, at p = 0.999. The claim already fails on r-AntI and MeOFC.

11. **[does not affect a conclusion] Reporting gaps.**
    - Cell 10 says both sample variants are "shown throughout". Cells 21 to 29 omit `table1`, and cells 29 and 32 show only the strict sample.
    - Cell 78 drops two boys from the hits analysis without saying why.
    - Cells 120 and 122 print only uncorrected p-values, although the corrected test is the main one.

**Claims file against the paper:** I found no misreading. The quotes, tolerances and Table 4 coordinates I compared agree with the text.

**Checks that passed:**
- On synthetic data, `aprime`, `anova`, `slice_timing`, `params`, `Aligner`, `design` with `glm`, the sign of `two_sample`, and `rena` behaved correctly.
- The random field formulas match SPM's as I know them. In 60 null simulations the cluster test was conservative: 1 had a significant cluster, against about 6 expected.
- The archive's sidecars confirm the task mapping, sex and handedness codes, slice times and symptom threshold.
- There is no training/test split to leak. fROIs come from NC data only, as in the paper, and this favours NC in group comparisons.

**Blocked claims:** the notebook treats none as blocked. The archive listing agrees that the needed files exist: 79 subjects, 59 with all four visuospatial scans.

## C. What I could not check

- **Behaviour with sub-12 and sub-57 included.** Rerunning cells 34 to 78 with them kept would settle problem 2.
- **Registration quality.** Only a correlation per boy is printed (sub-38, a main-sample NC boy, is lowest at 0.77). Overlays of each T1 and mean EPI on the template would show it.
- **Sensitivity of group results to the registration seed.** Cell 16 shows median shifts of up to 1 mm in one boy, but no group map was rerun with another seed.
- **Agreement with SPM8 itself.** One boy's contrast map or realignment parameters from SPM8 would test the reimplementation on real data.
- **The paper's actual 34 boys, and the figure-only p-values.** The dataset does not mark the boys, and the figure images were not supplied.
- **The K-SADS file.** I did not refetch it, so the HTTP 500 and the matching hash rest on cell 5.
