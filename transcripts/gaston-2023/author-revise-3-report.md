Round 3 is recorded, but **the required re-run did not complete**. `entry.py check` gives 0 errors, and nothing is committed.

## Outcomes
- **Changed:** `fig3a-surprisal-in-stg` goes from partially reproduced to **reproduced**, still resting on an assumption. The verifier agreed, and its four limits are now stated with the outcome.
- **Proposals still standing:** none.
- **Totals:** 17 reproduced, 5 partially reproduced, 6 not reproduced and 2 blocked.

## The re-run
- **What failed:** I ran `single_words.ipynb` alone with `entry.py run`, because `all` needs over 3 hours and commands here stop at 2. It failed twice with a segmentation fault.
- **Cause:** `arithmetic.py`, added last round, forces an OpenBLAS setting that crashes on this runner's processor (AMD EPYC 9V74). I expect the other three notebooks to fail the same way, but did not run them.
- **What the numbers rest on:** the last complete run, which passed on all four notebooks. No executable code has changed since, only text and a docstring.
- **Check on the changed claim:** without that setting, the notebook runs here up to this claim. The main reading still peaks in right Heschl's gyrus and both parts of the criterion hold. The peak criterion then holds in three of the six readings, not four, so the location remains a near tie.

## Text corrected beyond the proposal
- **`fig3-continuous-surprisal-entropy-equal`:** the last complete run had shifted its numbers slightly, so I updated the conclusion, notes and one deviation. With the 0.6 power scale, p is now 0.0503 (was 0.0493), just above the threshold. The outcome stays not reproduced.
- **Audiobook claims:** I removed the statements that this notebook had not been run again, and updated its run time to 45 minutes.
- **Crash:** it is described in the README, the `arithmetic.py` docstring, the notes and the round-3 response.

## Before the next run
- **Processor:** any run on this type of processor will fail until `arithmetic.py` is changed. Dropping the setting there makes it run, but shifts the numbers slightly, so I left that decision to you.
- **Time limit:** use `--max-minutes 80`, since the region-of-interest notebook took 61 minutes in the last complete run and the default limit is 60.
