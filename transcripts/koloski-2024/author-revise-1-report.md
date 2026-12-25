The round 1 revision is done, and the entry re-ran cleanly in 566 s with 0 check errors. The paper's 33 claims now stand at 17 reproduced, 7 partially reproduced, 5 not reproduced and 4 blocked. Every outcome matches the one the verifier would give. Nothing is committed.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig2b-trial-type-effect` | not reproduced | reproduced (assumption) | Uses the Results' gamma bands (p = 0.024) |
| `fig2b-gamma-generic-increase` | reproduced (assumption) | partially reproduced (assumption) | Same bands; high gamma is -0.10 for large rewards |
| `fig5b-every-subject-positive` | reproduced (assumption) | partially reproduced (assumption) | With a common slope the claim holds by construction; with a slope per rat, 9 of 11 are positive |

The notebook now states the rule for open details: follow the passage that reports the tested numbers, then the Methods, then the code. I set this rule after seeing the results; it moved one claim up and one down.

Four outcomes are unchanged but now marked as resting on an assumption: `fig2c-delay-by-trial-type`, `exponential-model-best`, `fig4a-parameter-recovery` and `fig4b-posterior-predictive`.

## Main results of the added analyses

- **Discounting models:** the result depends on a bound on the discount rate that the paper does not state.
  - With the linear rate at or below 1/20, the paper's order appears. All three AIC values are within tolerance for the sessions with LFP.
  - With no bound, or with every rate at or below 1, the linear model is best. With the linear value floored at 0, linear and exponential are level.
  - I kept "not reproduced" because the bound that restores the paper's order was found only after the result was known. Round 2 should look at this choice.
- **Parameter recovery:** with the rate at or below 1 and the rats' own values, the claim would be partially reproduced.
- **Trial numbers:** the paper's power measure grows with the number of trials averaged.
  - With equal numbers for both choices, the beta difference at 0.5 s falls from 2.11 to 0.23 (p = 0.60). The slope on value falls to about a third.
  - The interaction between delay and reward size across the 12 electrodes remains.
  - The outcomes follow the paper's method, so they do not change. I recorded this as a finding about the paper.

## Also added
- Results under the export script's choice rule, and large and small choice counts per rat and delay.
- Runs without R222 and R223, and runs with only the recordings whose clock was tracked.
- Trial reading (b) for wPLI, and the mixed model without a session effect.
- A clock check for all 142 recordings used. Activity after port entries clearly supports the clock in 95, including 8 of the 17 with no tracked clock. For the other 47 this measure does not show it.
- Two new findings at the end of the list, the second a question to the authors about forced trials and the session effect.

## Not done
- **No question for a reader:** the verifier found no misreading of the paper. The narrower `fig3a` criterion is covered in that claim's notes.
- **Session selection, figures and supplement:** the paper does not say which sessions it used, and its figures and supplement are not available here, so these stay unchecked.
