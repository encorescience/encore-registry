**A. Outcomes**

| Claim | My outcome | Reason |
|---|---|---|
| stride-series-length | partially_reproduced | The mean count is within tolerance under both D2 readings (554.3 and 552.2 against 527 ± 52.7). The SD (81.9 and 84.8 against 46 ± 4.6) and the minimum (277 and 153 against 425 ± 42.5) are far outside under both readings (cell 14). These misses probably come from the stride extraction (problem 1), so they say little about the paper. |
| table1-experts-vs-naive | reproduced | Age, BMI and activity are within tolerance, men are exactly 13 and 20, and the directions hold (cell 16). Race and MMSE are not in the dataset; I confirmed the columns of TCPCHA_Subjects.csv and EMG_Subset.csv on the archive. |
| table1-randomized-groups | reproduced | Arms of 31 and 29 and men 9 and 11 match exactly; age and BMI are within tolerance (cell 18). |
| retention-6-months | reproduced | The table has 27 Tai Chi and 28 usual care rows at V3 (cell 20). By recordings, usual care is 27: S0611 has table rows but no records, while S0610 has V1–V3 records but no table row. Cell 8 indicates these are the same person. |
| xs-experts-higher-all-models | reproduced | Under all 16 signed-integration combinations, experts are higher in all five models and every mean falls in 0.757–1.018 (cell 34). The means (0.79–0.86) sit near the bottom of the paper's range. |
| xs-model1-unadjusted | partially_reproduced | Experts are higher and p ≥ 0.05 in all 32 combinations. Both means are outside tolerance in all 32 (naive 0.705–0.827 against a floor of 0.835; experts 0.742–0.841 against a floor of 0.854), and effect sizes are mostly lower (cell 24). |
| xs-model2-hallway | partially_reproduced | The likelihood ratio test has p < 0.001 everywhere (with 1 df against the paper's 2, since the dataset has two hallway values). The group effect is p ≥ 0.05 in 28 of 32. Means are outside tolerance everywhere (cell 26). |
| xs-model3-age-gender | not_reproduced | The paper's main result is p < 0.05 with both means in tolerance; that holds under no combination. p < 0.05 appears only under global_abs_all (p 0.039–0.042), and there the means are 0.69/0.76 against 0.849/0.907. The primary reading gives p = 0.204 (cell 28). |
| xs-model4-bmi-activity | not_reproduced | p < 0.05 under none of the 32 combinations (p 0.056–0.32), and means are outside tolerance (cell 30). |
| xs-model5-executive | not_reproduced | p < 0.05 under none of the 32 combinations (p 0.085–0.41). Model 5 gives the largest difference in only 6 of 32 (cell 32). |
| xs-gait-speed-no-difference | reproduced | p is 0.70–0.92 under all combinations. Dropping the visits with no walking time gives exactly the paper's 1.100, 1.103 and p = 0.929 (cell 36). |
| xs-executive-no-difference | reproduced | Under the unadjusted reading (a), experts are higher with p = 0.219. A Welch test on Table 1's summary values gives p ≈ 0.17, which supports (a). Reading (b), adjusted, gives p = 0.017, so the result depends on reading (cell 38). |
| rct-tai-chi-slope-greater-all-models | partially_reproduced | Every p ≥ 0.105 under all 64 combinations, so non-significance holds. The Tai Chi slope is higher in all three models only under global SD with absolute-value integration (16 of 64). Under every signed-integration reading, which is the standard DFA, it is lower in at least one model. |
| rct-model1-unadjusted | partially_reproduced | The criterion is met only under global_abs readings with time per visit (8 of 64). Effect sizes there are 0.063–0.075 against 0.050 ± 0.005 (cell 42). Under the primary reading the Tai Chi slope is lower (−0.006 against 0.002). |
| rct-model2-hallway | partially_reproduced | Met under global_abs only (16 of 64), with the likelihood ratio test at p < 0.001. No effect size is in tolerance (0.067–0.16) (cell 44). Under the primary reading the Tai Chi slope is lower. |
| rct-model3-age-gender | partially_reproduced | The base criterion holds in 18 of 64, under global_abs and global_signed_log. No single combination has both the difference within 0.011 ± 0.0011 and the effect size within tolerance. z is at most 0.72 against t = 0.95 (cell 46). |
| rct-gait-speed-no-difference | reproduced | p = 0.511 (0.801 without the visits lacking a time). Slopes are 0.0001 and 0.0125 against −0.001 and 0.011 (cell 50). |
| rct-executive-no-difference | reproduced | p = 0.846 under all three readings. The sum reading gives slopes of 0.239 and 0.208 against 0.224 and 0.212 (cell 52). |
| rct-dose-response | blocked (data_missing) | I checked the archive: the 1.0.2 file list has TCPCHA_Subjects.csv, EMG_Subset.csv, RECORDS, LICENSE and the WFDB records. Neither CSV header has any exposure, class or practice column, so no part can be tested. |

Taken from the claims file: 19 claims. My counts are 8 reproduced, 7 partially reproduced, 3 not reproduced and 1 blocked.

**B. Problems**

1. **[affects a conclusion]** `taichi.strikes_from_runs` / `heel_strikes`: the code counts a brief return to the heel value inside a stance as a new heel strike, although the docstring says it does not. The function arms on any positive (toe) value and fires on the next heel value, without requiring swing (−32767) in between. A synthetic stance coded heel→toe→heel→toe produced strikes at [33, 43, 58, 81] where the true strikes were [10, 33, 58, 81].
   - Symptoms of this in the outputs:
     - up to 952 raw intervals in a 600 s walk;
     - strides × median interval / duration ranging up to 1.37;
     - 19 walks excluded by the 5% rule, while Table 2 implies none were excluded at baseline;
     - the large SD and low minimum of the stride counts;
     - possibly the uniformly lower alpha.
   - A stride defined as the first contact after swing would avoid this. It bears on stride-series-length and on the levels of alpha and the sample sizes in every alpha claim.
2. **[affects a conclusion]** Cells 42–48: the longitudinal outcomes rest on the absolute-value integration reading (D3b), while xs-experts-higher-all-models relies on signed integration. No single alpha reading satisfies both. The paper's own alpha levels (0.84–0.93) argue against D3b, which gives means of 0.69–0.79. The claims file allows D3b, but choosing a reading claim by claim from 8 alpha readings, when the direction of a near-zero slope difference is close to a coin flip, makes "met under one reading" weak evidence. That is the basis for my partial verdict on rct-tai-chi-slope-greater-all-models.
3. **[does not affect a conclusion]** Cell 4 / `visit_table`: the .dat files of S0618 V1 and V2 are byte-identical (cell 9), and both are kept in the longitudinal models. This adds a fake zero-change pair; at least one of the two should be excluded.
4. **[does not affect a conclusion]** Cells 8 and 20: S0610's records are not joined to S0611's table rows, so one usual care subject (3 walks) is dropped from all alpha analyses. Cell 8 shows they plausibly match, but the notebook never runs that variant.
5. **[does not affect a conclusion]** `rct_fit`: p-values come from a normal z. SAS mixed models use t with finite df, so the paper's statistic is a t (0.95). The z values here are at most 0.72, so no verdict changes.
6. **[does not affect a conclusion]** `visit_table`: a missing walking time is filled with 600 s (12 rows). The variant that drops those rows matches the paper exactly (cell 36), which suggests the paper dropped them; both versions give p ≥ 0.05.
7. **[does not affect a conclusion]** Cell 10: the walk S0599 V1, whose left-foot recording contains only −32767 and 32767, is dropped. A contact-onset definition would have recovered it.
8. **[does not affect a conclusion]** Cell 0 still contains the author's outcome table, despite the instruction that conclusion cells be removed. I did not rely on it.
9. I found no misreading of the paper in the claims file.

**C. What I could not check, and the output that would settle it**

- **Whether problem 1 occurs in the real records.** A per-record count of heel-value runs that follow a toe run with no swing in between would settle it. So would alpha and stride counts recomputed with strike = swing→contact onset, compared with the current values.
- **The excluded walks.** A per-walk list of the excluded walks (arm, visit, raw count, fraction of intervals under 0.7 s) would show whether exclusions cluster in particular footswitch codings.
- **Missing variants.** None of the following were run:
  - S0610 treated as S0611;
  - S0618 V2 dropped;
  - the cross-sectional models using the time-complete rows only.
- **Executive function construction.** Whether ref 41 builds the Z-score the way `ef_score` does is unread. The group p-value does not change under rescaling, but it would if the construction differs.
