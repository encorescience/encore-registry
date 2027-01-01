The round-1 revision is finished. The full `entry.py all` run passed in 46 minutes with 0 check errors, and every printed result matches the numbers the conclusions use. Nothing is committed or pushed.

**Outcomes:** 33 reproduced, 1 partial, 4 not reproduced, 3 blocked. Three changed:

| Claim | Was | Now | Why |
|---|---|---|---|
| `cpt-mouse-theta-no-difficulty` | blocked | reproduced | The verifier was right that the test needs only hits. Nine mice qualify, and none of the 12 readings is significant. |
| `cpt-theta-no-sex-effect` | blocked | reproduced, humans only | The human half is fully tested. The mouse half can't be tested under the paper's 30-epoch rule. |
| `prbt-human-regression-breakpoint-not-time` | partially reproduced | reproduced, barely | See below. |

**The regression result is not firm, and it goes against the verifier's "partially reproduced".** Its p sat so close to 0.05 that the ICA's stopping point decided it. I tightened the tolerance before seeing the new values, which gave p = 0.0499 and 0.048. Counting time by the 1 s markers, which match the authors' own column, still gives a partial result (p = 0.058 and 0.057). The authors' own values, once realigned, don't support the claim.

**Corrected**
- **Human learning task:** it now uses the deposited code's own trial rule. That gives the paper's 18 people for reward (t = 2.38; paper 2.44). The delta effect holds only at the 20-epoch minimum and at none of the seven others tried.
- **Mouse theta baseline:** the first version described the code's baseline wrongly. The code uses one condition's baseline for all four.
- **ICA:** I replaced the solver with a faster form of the same algorithm to stay under the 60-minute limit.

**Added**
- The lines of the authors' code that the notebook relies on.
- Blink-removal checks for the doubtful recordings, and a check of mouse reward order.
- Results without mouse group LEC2, and more trial-selection variants.
- The paper's 11 mice, identified; only one meets its own 30-epoch rule.
- Five new findings at the end of the list.
- The verifier's view and my response for all 41 claims.

**Not done**
- The blink-removal maps and traces are printed as numbers, because the environment has no plotting library.
- No trial rule I tried gives the paper's 32 people for punishment; the code's rule gives 35.
- I couldn't find why the paper chose those three female mice, so that is recorded as a question for the authors.
- I added nothing to `questions/`, since the verifier found no misreading of the paper.
