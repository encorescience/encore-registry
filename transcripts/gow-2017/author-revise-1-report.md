I've revised the entry for all nine points in the round-1 report, re-run it with `python tools/entry.py all entries/gow-2017` (it passes, 0 errors, 29 minutes), and recorded the round under `verifications`. Nothing is committed.

**What changed in the outcomes**
- **rct-tai-chi-slope-greater-all-models**: changed from reproduced to partially reproduced, which is the verifier's own verdict. No model gives p < 0.05 under any of the 64 readings. With signed integration, the Tai Chi slope is higher in all three models only when the box sizes are log-spaced. With every box size from 16 to 58, which includes the primary reading, it is lower in at least one model. In the record I set `agrees: false` for this claim.
- **rct-model3-age-gender**: changed from partially reproduced to reproduced. With the corrected stride rule, two of 64 readings meet the full criterion: difference 0.0120 and effect size 0.0587, against 0.011 and 0.056. The claims file accepts a match under any one reading. The notes say the match is fragile: both readings put age in strata, which gives the model comparison 6 degrees of freedom where Table 3 gives 4. Round 2 should look at this one, since the verifier gave partially reproduced.
- Every other outcome is unchanged, but the numbers behind them moved. The cross-sectional means are now within tolerance under some readings. Models 3 to 5 still show no significant expert advantage, so they stay not reproduced.

**What I fixed**
- **Problem 1 (heel strikes)**: the bug is real. 87 of 196 walks return to the heel within a stance, up to 419 times in one walk. A strike is now the first contact after toe-off and a swing of at least 0.2 s. This follows the Methods passage "the initial and final foot contact times for each stride were determined". It also recovers S0599 V1 (problem 7), and only one walk now fails the 5% rule (19 before). Baseline alpha averages 0.847, close to the paper's 0.841 to 0.925. The notebook compares the old and new rule walk by walk and shows other thresholds: 0.1 and 0.3 s for the swing, and merging very short switch runs at 20, 30 or 50 ms.
- **Stride counts**: the claim stays partially reproduced (mean 530.4, SD 60.0, minimum 143). On complete walks only, all three values are within tolerance (534.3, 45.7, 430). The short series come from records shorter than 600 s and from two walks whose left footswitch goes silent early. I added that as a new minor data finding (number 13) with its own cell.
- **Problem 2 (one reading of the DFA integration)**: where a criterion does not accept a match under any one reading, signed integration is now the stated assumption. It is the standard method in the paper's references and gives alpha levels near the paper's.
- **Problems 3, 4, 6 and 8**:
  - The duplicate S0618 V2 walk is left out.
  - Joining S0610's walks to S0611 is run as a variant.
  - Visits with no walking time are now left out of gait speed, which gives exactly the paper's 1.100, 1.103 m/s and p = 0.929.
  - The notebook header now lists only which claims are tested.

**Output the verifier asked for, now added**
- A per-walk count of returns from toe to heel within a stance.
- A list of the excluded walks with their footswitch coding.
- The three variants: S0610 joined to S0611, S0618 V2 kept, and the cross-sectional models on visits with a walking time. None of them changes an outcome. The S0610 variant does flip the direction of longitudinal Models 2 and 3 under the primary reading, and I noted that as further sign the direction is unstable.

**Also corrected**
- I updated findings 1, 3, 5, 9 and 10 to the new numbers; their order is unchanged.
- The helper now retries a failed or corrupted download, after one occurred during development.
- I rewrote the README, the notebook's conclusions and summary to match the new numbers.

**Not done, and why**
- **Problem 5**: p-values still come from z tests where the paper's SAS models use t tests. A t test would only raise p, and every longitudinal p is at least 0.185, so no outcome can change.
- **Executive function score**: I didn't check how the paper's reference 41 builds the score, because that paper is not in the supplied text.
- **Questions file**: the verifier found no misreading of the paper, so I added no question to `questions/gow-2017.yaml`.
