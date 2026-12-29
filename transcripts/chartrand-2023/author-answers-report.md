The one answered question moves `figs3a-sag-adaptation` from not reproduced to **partially reproduced**. The entry is locked, checked and run in full (28 minutes, no errors), and the handover package is built. I did not verify, commit or push anything.

## The question
**Question:** does "strong inverse relationship with sag" mean less adaptation in cells with more sag, or an adaptation ratio that falls as sag rises?

**Answer:** the ratio falls, so the claims file had the direction backwards. The reader amended the criterion to require a negative slope, with the ratio taken as third spike over first. The expected R2 of 0.74 and p < 1e-13 are unchanged.

| `figs3a-sag-adaptation` | Before | Now |
|---|---|---|
| Outcome | Not reproduced | **Partially reproduced** |
| Direction | Failed | Holds |
| Measured R2 | 0.359 (code's ratio, 4th spike over 1st) | 0.273 (the ratio the criterion now names) |
| p for that ratio | 8e-17 | 3e-10, short of 1e-13 |

- **Code's ratio:** it now passes on p (2e-14) and direction, but still fails on R2.
- **Judgement for the verifier:** the criterion does not define a partial outcome. I used the protocol's meaning, an effect that is present but weaker.
- **My question was wrong on one point:** it said the outcome would not depend on the answer. It does decide between not reproduced and partially reproduced, and the claim's notes now say so.
- **p-values:** they now use the t distribution, as the paper's code does. On the paper's own values this gives 3e-14, matching the authors' saved output.

## An error I found on the re-run
The human against mouse ANOVA on ranks gave p-values that were rounding noise wherever a group had only one cell. For example, the p for human axon width changed from 8e-5 to 0.17 between two runs.

`l1stats.py` now reports those tests as undefined, and the two morphology claims are tested on ranks without PAX6. The conclusions and notes are corrected, and no outcome changed:

| Claim | Outcome, before and now | What changed |
|---|---|---|
| `figs3c-size-similar` | Partially reproduced | The wider human axon now rests on raw values (p = 0.0022) and does not hold without PAX6. |
| `fig3d-morphology-species` | Reproduced | It now rests on raw values and on ranks without PAX6. |
| `fig3d-ephys-species` | Blocked, methods underspecified | The largest p on ranks moves from 1.8e-37 to 1.5e-37. |

I also rounded a few figures in `fig6b-dprime-correlation` and `figs8a-classifier-cv` that differ in the last digit between runs, and updated the stated runtime to 28 minutes.

Across all 41 claims, 17 are reproduced, 17 partially reproduced, 1 not reproduced and 6 blocked.
