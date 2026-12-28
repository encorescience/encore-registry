I've finished the round-1 revision. The entry re-ran cleanly (`python tools/entry.py all`: 0 errors, notebook passes in 45 min), and the final outputs match the conclusions, summary, README and record.

**Outcome changes**
- **beh-world-change-cost: reproduced → partially_reproduced, marked as resting on an assumption.** This came from the verifier's problem 7. The SI includes correlated random effects "when convergence was achievable", and the correlated models converge here. With them the interaction is −0.0450, p = 0.054 in the stay model and −0.0449, p = 0.062 in the option model: negative and in tolerance, but not significant. The uncorrelated fits still give p = 0.020, and their standard error (0.0203) matches the one implied by the paper's interval (0.0205), so the paper may have used them. Both fits are shown, and I added a question for the authors on this (finding 10).
- **No other outcome changed.**
  - **beh-model-based-stable** stays partial. Scaling trial number within each participant, as the SI's "adjusted to account for the difference in total trials" favours, gives same start p = 0.057 and different start p = 0.68. The per-half reward effects the verifier asked for match the SI closely: 0.466 and 0.526 against the paper's 0.467 and 0.515.
  - **beh-option-regression** stays partial. With the corrected priors and correlated random effects, r = 0.468 against the tolerance band 0.597 to 0.729, and r = 0.459 against the authors' own OSF w.

**Added or corrected**
- **bayesglm priors (problem 2):** `wimmer.bayesglm_logit` now follows arm's `bayesglm.fit` as the verifier described it: inputs not centred, prior scale 2.5 divided by the range (or by twice the SD). The old fits are kept beside the new ones for comparison.
- **Sign of the model-based index (problem 3):** I kept the start-state-change coding and added the reasoning for it. Both signs are printed.
- **TOST (problem 4):** the second reading of the option-interaction TOST is now printed (p = 0.048; the first reading gives 0.033).
- **History columns (problem 5):** a new cell shows that 79 of the 81 trials where the deposited columns differ follow a missed trial in the same world, where the deposited reward is 0. The other 2 follow a gap in sub-208's trial numbers. The stay models are also refit on the deposited columns. This is recorded as a new finding (9), about the paper, since the table is the authors' OSF deposit and not ds004398.
- **RL fits (problem 6):** every fit was repeated from 8 more random start points (seed 0), and none of the 72 improved. Why the summed likelihoods are 6 to 8% below the paper's is still unexplained, and the record says so.
- **Write-ups:** I updated the notebook's conclusions and summary, the README, `runtime_minutes` (now 45), the notes and deviations, and finding 7's r. Round 1 is recorded under `verifications`, with the verifier's reasons for all 34 claims and my response to each.

**Not done**
- I couldn't run arm itself: neither R nor rpy2 is available. The prior scaling follows the verifier's description of `bayesglm.fit`, which I couldn't confirm against the code, and the record says this.
- I added no reader question, since the verifier found no misreading in the claims file.
- Problem 8 (how the decay equation is read) was already stated as an assumption, so I left it unchanged.
- Nothing is committed.
