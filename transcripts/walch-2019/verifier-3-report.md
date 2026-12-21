**Verifier report, round 3: Walch et al. 2019 (doi:10.1093/sleep/zsz180) on PhysioNet sleep-accel 1.0.0**

The claims file has 19 claims and the attempt record has 19 outcomes: 9 reproduced, 4 partially reproduced, 1 not reproduced and 5 blocked. Only one claim has a `proposed` change: `bland-altman-wake-error`, from blocked (too_large) to reproduced.

| Claim | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| bland-altman-wake-error | reproduced (assumed) | Yes | — | Both parts of the criterion hold in the printed outputs. The record's and the conclusion cells' numbers do not match those outputs (see below), but the outcome is the same on the printed values. |

**Detail for bland-altman-wake-error**

The method follows the criterion as written:
- 31 leave-one-out three-class neural nets for each of the four feature sets, 124 fits in total (bland_altman.ipynb cell 5 and bland_altman_hr.ipynb cell 5, each "62 fits").
- An epoch is wake when p(wake) is at least 0.3, otherwise REM when p(REM) is above 0.35 (cell 7, `stages`). This matches the criterion's "exceeds". The helper `three_class_labels` uses ≥, but a tie at exactly 0.35 has no practical effect.
- Metrics come from `walch.sleep_metrics` on the valid epochs, as in table1-psg-summary.
- The statistic is the Spearman correlation of the PSG value with the absolute error (predicted minus PSG).

No choice looks made to reach the result:
- The thresholds are the paper's (Results, Algorithm comparisons, and the Figure 5 legend).
- The seeds come from a CRC of the claim id, fixed before the run.
- The 0.37 threshold is shown as the variant, as the criterion says.

The printed values support reproduced:
- Part 1, all features at threshold 0.3 (bland_altman.ipynb cell 7): WASO rho is +0.417 (p 0.019) and SE rho is −0.143 (p 0.444). The criterion asks only for the signs, so part 1 holds.
- Part 2, mean absolute error of REM minutes: motion alone 89.4 against all features 34.2 (cell 7), HR alone 30.5 and motion with HR 29.1 (bland_altman_hr.ipynb cell 7). Motion alone is larger than each set with heart rate, so part 2 holds.
- Motion alone scores no REM epoch as REM: median and range of REM correct are 0.000 (bland_altman.ipynb cell 8).
- The "assumed" flag is right, because the all-features set depends on the assumed 23:00 PSG start.

The SE correlation is weak, and its sign rests on one run of a classifier that is not deterministic. That makes part 1 fragile in the way the README already describes for outcomes near a threshold. If its sign flipped, the outcome would drop to partially reproduced. The record should say this.

**Numbers in the text that the outputs do not support.** This is the same problem as in round 2: the prose and the record come from another run.

| Where | Text / record says | Printed output |
|---|---|---|
| Record `proposed.reason`; bland_altman.ipynb cell 11 | all-features WASO rho +0.432 (p 0.015) | +0.417 (p 0.019) (cell 7) |
| Same | SE rho −0.147 (p 0.431) | −0.143 (p 0.444) (cell 7) |
| Same | all-features REM error 32.4 | 34.2 (cell 7) |
| Same; bland_altman_hr.ipynb cell 11 | HR 29.2, motion and HR 30.5 | HR 30.5, motion and HR 29.1 (hr cell 7); the values are close to swapped |
| Record; bland_altman.ipynb cell 11 | at threshold 0.37, +0.493 and −0.444 | +0.525 and −0.385 (bland_altman.ipynb cell 9) |
| bland_altman_hr.ipynb cell 11 | WASO rho +0.706 and +0.342 | +0.771 and +0.354 (hr cell 7) |
| Same | SE rho −0.824 and −0.629 | −0.797 and −0.666 (hr cell 7) |
| Same | median REM correct for HR 0.298 | 0.291 (hr cell 8) |
| Record `notes` | run times 27.1 and 35.1 min | 24.9 and 32.6 min (cell 5 of each notebook) |

None of these changes the outcome, but the record's reason and the two conclusion cells should be regenerated from the delivered outputs.

**Claims file against the paper.** The criterion's thresholds match the paper: wake 0.3 and REM 0.35 (Results paragraph 1 and the Figure 5 legend). The REM reading matches "the motion-only classifier struggles with distinguishing REM and NREM". The trend measure (Spearman correlation of absolute error) is the claims file's own reading and is labelled as such. I found no misreading.
