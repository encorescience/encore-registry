Cell numbers count from 0. "Fine" is `fine_step.ipynb`, "main" is `reproduce_aerts_2018.ipynb`, "seeds" is `seeds.ipynb` and "range" is `tuning_and_range.ipynb`. I did not re-run any notebook or download the dataset.

# Round 3 report

The claims file and the attempt record each hold 31 claims. The record gives 27 reproduced, 1 partially reproduced and 3 not reproduced. Three outcomes carry a `proposed` change.

**I agree with all three proposed outcomes.** Several numbers quoted in the reasons do not match the re-executed notebooks and need correcting. None of the corrections changes an outcome.

| Claim | Proposed (recorded) | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| `fig5-g-global-efficiency` | not_reproduced (partially_reproduced) | Yes | – | At 0.1 ms the coefficient has p = 0.157 and r = -0.235 (fine 6). "Partially reproduced" needs the coefficient to hold, and it does not. This is the best supported of the three. |
| `fig3a-j-tumor-mean-trend` | reproduced (not_reproduced) | Yes, as a threshold result | – | At 0.1 ms p = 0.0654, and both patient means are above the controls (fine 6). The criterion calls that reproduced. |
| `model-fit-tracks-sc-fc` | not_reproduced (reproduced) | Yes | – | At 0.1 ms r = 0.845, above the limit of 0.82 (fine 6). The criterion has no partial level. The association itself holds and is stronger than the paper's. |

## The choice all three rest on: a step of 0.1 ms

**It was not made to reach a result.**
- My round 1 (B4, C2) and round 2 reports asked for this test.
- Fine 6 judges 19 claims with the same code, seed, G values and criteria at both steps. All three that differ are proposed for change.
- One change moves toward the paper and two move away from it.
- However, the rule to prefer 0.1 ms was written after the results were known. The record should say so.

**The numbers derive from the data.** I recomputed what the printed per-subject tables allow (main 44, fine 6):

| Correlation | Main run, 1 ms | Coarse grid, 1 ms | Coarse grid, 0.1 ms |
|---|---|---|---|
| Fit with SC-FC | 0.797 | 0.818 | 0.845 |
| G with global efficiency | -0.629 | -0.605 | -0.235 |

All six match the notebooks. I could not recompute the regression p or the ANOVA p, because their inputs at 0.1 ms are not printed.

**The 0.1 ms run is not better in every respect:**
- **Tuning.** At the subjects' own optimal G, 77% of regions are within 0.3 Hz of the target, against 98% at 1 ms. The lowest subject mean is 2.44 Hz (fine 3). The claims file (M2) asks for about 3 Hz in each region.
- **Cause of the missed rate.** Fine 4 supports the explanation of a jump to a high-rate state for CON03 and CON08. In PAT10, 3 Hz is reached. Only three subjects were tested, and only with a common shift of all J values. The record's flat "because" is therefore too strong.
- **Grid and seed.** The run has one seed and G in steps of 0.12, where M2 has 0.015. Its highest G is 2.89, not 2.995.
- **"The authors' step".** Neither the paper nor the claims file gives a step. It comes from the linked C code, which is not the program the authors ran. The record's reasons word this correctly; the README and the notebooks do not.

## Each claim

**`fig5-g-global-efficiency`**
- Measures less affected by the ceiling agree at 0.1 ms: rank correlation -0.219 (p = 0.199) and censored regression p = 0.237 (fine 7).
- The coefficient is also not significant with G up to 4.45 or 6 (p = 0.756 and 0.779, range 4), or under the other tuning rule (p = 0.309, range 8).
- Against the change, the coefficient is significant under all five seeds at 1 ms (seeds 4).
- Much of the change between steps comes from CON08, whose optimal G goes from 1.69 to 2.89. Without CON08, r is about -0.36 at both steps. At 0.1 ms and G = 2.89, CON08 is also one of the badly tuned subjects (2.45 Hz, fine 4). A tuning effect cannot be excluded, so `assumed` should stay.

**`fig3a-j-tumor-mean-trend`**
- p is also above 0.05 under the other tuning rule (0.0918, range 8), with G up to 4.45 and 6 (0.069 and 0.244, range 4), and under one of five seeds (0.0561, seeds 4).
- Four seeds at 1 ms give 0.0385 to 0.0461, and the full-grid run gives 0.041 (main 69).
- The change is from just below 0.05 to just above it. `assumed` and `seed_sensitive` should stay.

**`model-fit-tracks-sc-fc`**
- Four of five seeds at 1 ms also exceed the limit (0.821 to 0.836, seeds 4).
- At 0.1 ms, r stays above 0.82 when any one subject is left out, except in one case (0.818, my calculation).
- Against the change, r is 0.733 under the other tuning rule and 0.726 and 0.711 with a wider G (range 8 and 4), all inside the interval.
- The notes and the README should say that the finding holds in direction and strength, and fails only for being stronger than the paper's interval.

## Corrections needed

1. **Numbers in the reasons and notes that differ from the re-executed outputs.** The text appears to come from another run.

| Quantity | Record | Output |
|---|---|---|
| `fig5-g`, 0.1 ms | p = 0.14, r = -0.26 | p = 0.157, r = -0.235 (fine 6) |
| `fig5-g`, other tuning rule | p = 0.14, r = -0.37 | p = 0.309, r = -0.244 (range 8) |
| `fig5-g`, other tuning rule, rank correlation | -0.45, p = 0.006 | -0.303, p = 0.072 (range 8) |
| `fig3a` trend, 0.1 ms | p = 0.071 | p = 0.0654 (fine 6) |
| `fig3a` trend, other tuning rule | p = 0.121 | p = 0.0918 (range 8) |
| `model-fit-tracks-sc-fc`, main run | r = 0.815 | r = 0.797 (main 51) |
| `fig5-g`, main run | r = -0.635 | r = -0.629 (main 82) |
| Subjects at the G limit | 23 | 24 (main 44) |

2. **A caveat that these outputs do not support.** The `fig5-g` reason says a rank correlation is significant under the other tuning rule. Here it is not (p = 0.072).
3. **Range 9 contradicts range 8.** The text says three outcomes differ under the other tuning rule and that `fig6-j-nontumor-no-cognition` is not reproduced (p = 0.015). The output shows two differences and p = 0.112, which is reproduced.
4. **Source of the outcomes.** If the changes are accepted, `notebook`, `output` and `measured` for these claims should point to `fine_step.ipynb`. The main notebook still prints the 1 ms outcomes.
5. **Mixed basis.** The record should state that 0.1 ms decides the 19 claims tested. The three Figure 2 claims and `tr-simulated-fc-similar` still rest on 1 ms and are untested at 0.1 ms.

## The claims file

I found no place where it misreads the paper on these three claims. The quoted statistics and the interval of 0.45 to 0.82 are used as written. The criteria for `fig3a-j-tumor-mean-trend` and `model-fit-tracks-sc-fc` are strict at their limits, and `judge.py` applies all three as written.
