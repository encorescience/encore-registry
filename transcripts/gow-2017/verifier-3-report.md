## Round 3 verification: gow-2017-01

The attempt record proposes one change of outcome, for rct-model3-age-gender (`proposed:` at line 366 of `gow-2017-01.yaml`). No other claim has a proposal. Its analysis is in notebook cell 64 (tag `claim:rct-model3-age-gender`), with the author's reasoning in cell 65.

| Claim id | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| rct-model3-age-gender | partially_reproduced | yes | — | See below. |

**What the outputs show (cell 64).** The proposal's numbers come from the 64 model fits printed in cell 64, and each one checks out:

- **Base criterion:** 52 of 64 readings meet it (Tai Chi slope higher, p ≥ 0.05, both slopes within tolerance). The Tai Chi slope is higher in 56 readings, and both slopes are within tolerance in 59.
- **Full match:** the difference and the effect size are both within tolerance in exactly 2 readings. Both are window_signed_log, time per visit, age in strata, one with LS-means and one with sample means. They give a difference of 0.0120, an effect size of 0.0587 and p = 0.556.
- **Age continuous (D6 a):** of these 32 readings, none puts the difference within tolerance. The nearest is global_signed_log with time per half year, at 0.0098, just outside 0.011 ± 0.0011.
- **Range of the difference:** −0.0038 to 0.0568. The tolerance window of 0.0022 covers 0.0022 / 0.0606 = 3.6% of that range, as stated.
- **Degrees of freedom:** in `taichi.py:414` (`rct_fit`), age in strata adds two indicator variables plus their time interactions. That is why the test of Model 3 against Model 2 has 6 degrees of freedom here, against the 4 in Table 3.

**Is the choice made to reach the result?** All eight readings and all eight model variants are run in full, and none was dropped. The full match was found by scanning that whole grid, and the proposal says so openly. All five options in the matching reading are named in the claims file, but the claims file's own note on D6 says Table 3's 4 degrees of freedom imply age continuous (reading a).

**Is the criterion applied as written?** Read literally, the criterion is met: reproduced needs the base conditions under one reading, and a full reproduction needs the difference and effect size in tolerance. The matching reading satisfies all of that. I still agree with partially reproduced, for three reasons:

1. **The matching reading contradicts the paper's own Model 3 statistics.** At that reading the test against Model 2 has 6 degrees of freedom and p = 0.348, against the paper's 4 and p = 0.025. No reading gets that p-value close: the lowest is 0.153. The main test's p is 0.556 against the paper's 0.348. So the match is not the paper's Model 3 under an open reading.
2. **The 2 matching readings are really 1 model fit.** LS-means and sample means change the slopes but not the difference or its p-value, so the two rows share one difference (0.0120). That is 1 match among 32 distinct fits, which is about what a 3.6% window would catch by chance.
3. **What holds broadly is the base criterion.** Tai Chi slope higher, not significant, slopes in tolerance holds in 52 of 64 readings. That fits partially reproduced.

This is the same conclusion I reached in round 2 (`round-2-report.md`, line 25).

**A problem in the claims file (reported, not corrected).** The criterion for rct-model3-age-gender accepts a full reproduction "under one reading". With 64 readings and a ±0.0011 window, a chance match is likely. The claims file also does not tie the reading to the paper's Delta DF, even though its own D6 note says Table 3's 4 degrees of freedom imply reading (a). This is a weakness in how the criterion was designed, not a misreading of the paper's statement or numbers.
