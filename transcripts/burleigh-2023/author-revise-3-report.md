The verifier agreed with all four proposed changes in round 3. I applied them, so no proposals remain open.

| Claim | Before | Now |
|---|---|---|
| scr-visual-acquisition | partially reproduced | reproduced |
| scr-no-imagery-to-view-generalization | not reproduced | reproduced |
| scr-other-pairs-not-different | partially reproduced | reproduced |
| scr-bayes-generalization | not reproduced | partially reproduced |

All four stay marked as assumed. The record now has 40 claims reproduced, 4 partially reproduced, 8 not reproduced and 3 blocked. No other outcome changed.

**What changed in the analysis**
- **Main reading:** running the skin conductance filter forwards only is now the main reading for all 13 SCR claims. The two-way filter is shown as a variant. Notes, measured values, result text, plots, the summary and the README match this.
- **Verifier's limits:** the entry now says that the forwards filter scores more noise as responses (50% of quiet windows against 32%). It also says that only the filter direction comes from Bush et al. (2018). The nine other pairs are now printed under every reading.

**Weak points now stated in the notes**
- **scr-no-imagery-to-view-generalization** is weak evidence of absence (p = 0.078). The two-way filter and the five other filters all find a difference.
- **scr-bayes-generalization** passes its bound by only 0.07. It falls below the bound with an upper cut-off of 2 Hz or lower.
- **scr-imagery-acquisition** stays reproduced, but its test no longer holds when measured from the cue (p = 0.061).

**Run:** the first full run failed after 25 minutes on a dropped network connection. I added retries to the download requests that lacked them, which did not change the SCR numbers. The second run passed in 29 minutes, and the entry check gives 0 errors.

Round 3 is recorded under `verifications` with one result for each of the four claims. Nothing was committed or pushed.
