# Round 3 report: proposed changes of outcome

The attempt record proposes a change for four of its 40 claims. **I agree with three and disagree with one, `fig3-acc-lapc-connectivity`.**

| Claim | Stated → proposed | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| `fig2a-fifteen-networks` | partially_reproduced → not_reproduced | **Yes** | – | Partial needs ACC and PCC-RSC-IC-Hpc to be found with the two highest peaks. That holds in 2 of 7 runs and fails in 5 (cells 28, 29). In those five, the component labelled PCC-RSC-IC-Hpc peaks at 4.15 to 6.55. |
| `fig3-acc-lapc-connectivity` | partially_reproduced → blocked (other) | **No** | **partially_reproduced**, still marked seed-sensitive | The main run meets the partial criterion, and 4 of 7 runs give partial or better (cells 28, 29, 53). The open question is partial or reproduced, not whether the claim can be tested. |
| `fig3-pcc-rsc-lapc` | reproduced → blocked (other) | **Yes** | – | The criterion is met in the main run only (cells 28, 59). Four of 7 runs lack one of the networks, and the other two give negative means. The variants give partial, partial and not reproduced (cell 45). |
| `fig3-cgcn-mgb-negative` | not_reproduced → blocked (other) | **Yes** | – | MGB-Dien is found in 2 of 7 runs (cell 28). The variants disagree on its sign, so partial and not reproduced both stay possible in the other five (cells 29, 45, 95). |

If my outcomes are adopted, the tally is 1 reproduced, 11 partially reproduced, 6 not reproduced and 22 blocked. The author's figure for accepting all four (1, 10, 6, 23) is counted correctly.

## Checks common to all four

- **Numbers.** They come from the data. Each repeat redoes the nonlinear template step, anchoring, coregistration, resampling and ICA (cell 27). `judge_run` then applies the same code to every run. I read this code but did not run it.
- **Criteria.** `judge_run`, `judge` and `judge_negative` apply these four criteria as the claims file words them. I found no misreading of the paper in the four claims.
- **The majority rule.** It is the attempt's own and is not in the claims file.
  - The proposals say it was "set before any repeat was seen". Cell 26 adds that two earlier executions had been seen by then. It also says a trial repeat was printed after the rule was written. The record's reasons should say this too.
  - I see no sign that it was chosen to reach a result. None of the four changes favours the paper, and the rule was applied to every claim judged on the runs. No other stated outcome conflicts with it.
- **Independence.** The seven runs are not fully independent when a network is missing, because all of them fall back on the same four N1 and N2 variants.
- **The round 2 execution.** Cell 30 is right that adding it as an eighth run leaves the four proposals unchanged under the author's rule.

## Reasons in detail

**`fig2a-fifteen-networks`: agree**
- **The dependence on labels is real, and the author discloses it.** The highest peak is at (2, -36, 40) in all seven runs, and ACC is always second (cell 28). That place is 1.4 mm from the paper's PCC-RSC-IC-Hpc and 1.3 mm from its MidCC-Amy (cell 22).
- **I would not relabel the strong component PCC-RSC-IC-Hpc.**
  - Doing so because it is the strongest would be circular, since peak rank is what the claim tests.
  - Position does not favour it either.
  - Under the notebook's other label rule, even the main run gives this component to MidCC-Amy and does not find PCC-RSC-IC-Hpc (cell 21).
- **The record should state the limits of this outcome.**
  - What fails is the identity of the posterior component, not the presence of two dominant midline components.
  - In repeats 1 and 2 the strong component gets PCC-PPC-RAC or SC-CG-Hpc, neither counted as found. This follows from minimising total distance over all labels.
  - The variants N1 (both forms) and N2 without voxelwise detrending would give partial (cell 32).
- **One gap.** The position of the weaker component in each repeat is not printed, so I could not check how close those assignments were.

**`fig3-acc-lapc-connectivity`: disagree**
- **Every run that finds both networks meets at least the partial criterion.** Z is 0.248, 0.255, 0.239 and 0.261, with P from 0.0036 to 0.0048. One of the four survives FDR (cell 28).
- **All five variants also find both networks and meet it.** P is 0.015 or below in each, and three survive FDR (cell 53).
- **The three "blocked" runs are blocked only because the variants split between partial and reproduced** (cells 29, 45). Not reproduced is not among the possible outcomes in any of them.
- **The author's rule treats partial and reproduced as unrelated outcomes.** They are ordered, and "partial or better" has the majority the rule asks for. Blocking would hide the most consistent correlation in the attempt, as cell 54 itself recognises.
- **Partial is the lower of the two outcomes still possible.** It is also what the main run gives and what I gave in rounds 1 and 2. The note should say that LAPC is found in only 4 of 7 runs and that FDR survival is unsettled.

**`fig3-pcc-rsc-lapc`: agree**
- **The main result does not repeat.** It is Z 0.139, P 0.0403. Repeats 3 and 6 give -0.120 (P 0.086) and -0.146 (P 0.0495).
- **The reason should add that the sign change follows the label.**
  - In repeats 3 and 6, PCC-RSC-IC-Hpc is the weaker component and the strong one is called MidCC-Amy.
  - The strong component's correlation with LAPC is positive in all four runs that find LAPC: 0.139, 0.143, 0.154 and 0.161 (cell 28).
  - The claim is therefore undecided because the posterior component cannot be identified. This supports blocked over either reproduced or not reproduced.
- **My round 2 outcome** of not reproduced applied to that execution alone (Z -0.0097). It does not conflict with blocking over the seven runs.

**`fig3-cgcn-mgb-negative`: agree**
- **Full reproduction is excluded.** CG-CN-LL has a positive mean, under both readings, in every run and variant that finds it (cells 28, 95).
- **Only MGB-Dien is open.**
  - It is positive in the main run (0.144 and 0.051), in repeat 6 (0.146 and 0.050) and in three variants.
  - It is negative in N1 (-0.152 from a single pair, and -0.007 over all 14).
- **The evidence leans towards not reproduced, but does not settle it.** The only negative value comes from N1, which has no normalization, and over all pairs it is close to zero. The note should say so. Blocked matches my round 2 outcome.

## Consequences for claims not under review

- **`fig3-icsc-bghpclac-connectivity`** is blocked with no change proposed. My reasoning on ACC–LAPC bears on it, because 5 of 7 runs give partial or better (cell 29). The difference is that its main run and variants never find both networks. The author should address this explicitly.
- **`fig3-acc-pcc-rsc-connectivity`** stays reproduced in 4 of 7 runs, but these do not all use the same component. The main run and repeat 4 use the strong one, and repeats 1 and 6 the weaker one (cells 28, 51). Its note should link this to the fig2a outcome.
