The repeat attempt on `chowdhury-2020` is finished: all 19 claims were tested, with 17 reproduced, 1 partially reproduced and 1 not reproduced. The entry passes `entry.py all` with 0 errors and the handover is built. Nothing was committed or verified by me, and I came across no earlier attempt's results.

## 1. Outcomes

"Assumed" means the outcome rests on a limit the paper does not give, such as how close "similar" is.

| Claim | Outcome | Main numbers (paper) |
|---|---|---|
| fig1-receptive-field-maps | reproduced | p = 0.011 (Monkey C), 4.5e-7 (Monkey H), rising towards posterior |
| fig4-whole-arm-fits-better | reproduced | 222 of 288, 0 for hand-only (238, 0) |
| fig5-consistent-across-workspaces | reproduced, assumed | within-workspace model better for 106 and 73 of 288; means 14% and 12% apart |
| fig6-tuning-curves | reproduced, seed sensitive | 125 and 1 (138, 2); one seed of five falls just outside |
| tuned-in-both-workspaces | reproduced | 255 (260) |
| fig7a-pd-shifts | reproduced, assumed | hand-only medians 5 to 13 degrees, actual 17 to 36 |
| fig7-pd-shift | reproduced | 0.738 and 0.570 (0.75, 0.57) |
| fig7b-session-comparisons | **partially reproduced** | 6 of 8 sessions (7) |
| fig8-hand-speed-similar | **not reproduced**, assumed | passive 47% to 103% faster |
| fig8-arm-kinematics-separable | reproduced | 0.891 (0.89) |
| fig8-neurons-separable | reproduced, assumed | 115 of 173 above chance |
| fig9-whole-arm-fits-better | reproduced | no difference for 82%, against 23% in two workspaces |
| fig10-inconsistent-across-conditions | reproduced, assumed | negative pR2 for 53% and 60%, against 10% and 7% |
| fig11-separability-vs-consistency | reproduced | negative per condition; positive when both are pooled |
| app1-fig1-hand-only-beats-egocentric | reproduced | 119 to 25 on pR2, 174 to 5 on tuning curves |
| app1-fig2-whole-arm-beats-biomechanical | reproduced | better on all measures |
| app1-opensim-control | reproduced | 0.739, 0.710, 0.664 (0.75, 0.67, 0.67) |
| app1-fig3-kinematic-force-similar-fit | reproduced, assumed | 59 to 59 on pR2 |
| app1-fig3-kinematic-force-pd-shift | reproduced | 4 of 8 sessions (4) |

- **Figure 7B:** the published code analyses each trial up to the start of the next one, while the Methods stop at the trial end. With the code's window, all five seeds give the paper's 7 of 8 sessions.
- **Figure 8B:** the result depends on how movement onset is found. With the onset times stored in DANDI, the difference in that session falls to 13%.
- **Figure 5:** the two readings disagree. The size-of-difference reading fails; I adopted the paper's own per-neuron test.

## 2. Datasets, assumptions, questions

**Dryad**
- Critical: pairs of "different" sorted units share spikes in 7 of 12 sessions. In the worst pair, 97.6% to 99.6% of the smaller unit's spiking bins are shared in three sessions.
- Minor:
  - There is no description of fields or units.
  - One file holds two recordings.
  - Bump directions mix radians and degrees, and some workspace labels are invalid.
  - Monkey H used eight directions where the paper says four.
  - In C_20170912 nearly every trial has a bump, where the paper says half.

**DANDI**
- Major: the train file joins four pieces of the session, out of recorded order, on one continuous clock.
- Minor: seven sorted units are left out without a note.
- It is the same session as Dryad H_20171207, so it is not counted twice.

**Assumptions:** the limits for "just as much", "generally small", "similar", "many" (two claims) and "comparable".

**Questions for the authors**
- Which analysis window was used for Figure 7?
- Which acceleration peak defines movement onset?
- How were the terms above judged, and how were neurons counted that no model predicts?

**Questions asked of a reader:** none.

## 3. Protocol points

1. The claims file treats the code's window and the Methods' window as the same, but they differ. I followed the Methods and ran the code's window as a variant. It may merit a correction to the claims file.
2. It is unclear whether limits set by the claims file count as assumptions. I marked them `assumed`, as the file's header says.
3. For Figure 5, the rules for "several readings" and for "claims of absence" could both apply. Both favour the reading I adopted.
4. One seed per claim does not say how to seed parallel sessions. I used `default_rng([seed, session])`.
5. The bootstrap needs `circ_ksdensity`, which is not in the code repositories I read. I used a von Mises kernel with concentration 10.
6. The code check looks for local data paths, but Dryad files must be read from a staged folder. I built the path in the helper module.
7. No rule covers a neuron silent in a test fold for Figure 5. I left that fold out and counted the neuron as not significant.
8. Orienting Figure 1 needs the published figure image, not just the text. I looked at it on the publisher's site.
9. Any text edit to the notebook forces a full re-run. I did one full test run before writing the conclusions.

## 4. Runtime and failures

- **Runtime:** the notebook took 42 minutes on 4 cores. That is under the 60-minute limit but well over the 10-minute aim, because of the five seeds and the window variants. I finished at 18:28 UTC.
- **Failures:** the final run had none. Two test runs hit errors in my own test script, which I fixed.
- **Model fits:** all two-workspace fits converged; 172 of 51,900 active/passive fits for Figure 10 did not.
