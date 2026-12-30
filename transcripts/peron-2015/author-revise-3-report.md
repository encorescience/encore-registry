**Round 3 for `peron-2015-02` is recorded, with one outcome changed and no proposals left standing.** `python tools/entry.py all` was not run as one command, because it no longer fits the 2-hour limit on a single command here.

## Outcome changed
- **`fig6h-days-different`: not reproduced → reproduced**, still marked as resting on an assumption. The verifier agreed, with weak support.
- **Measured values:** with all imaged frames fitted, the share of later days that differ falls from 61% to 10% for touch and from 50% to 20% for whisking. All four values are within tolerance under all five seeds.
- **Why it is weak:** the result depends on which frames are fitted.
    - Fitting only the frames with whisker video gives 41% for touch from day 1, below the 51% needed.
    - Neurons with a red nucleus alone give 46%.
    - The readings were compared only after the main one had failed.

The totals are now 10 reproduced, 3 partially reproduced, 4 not reproduced and 34 blocked.

## Text and output changes
- The learning and detector notebooks, the README, the notes in `peron.py` and the attempt record now match the new outcome.
- I corrected a sentence that said red-nucleus neurons lead to the same outcome for `fig6d-neurometric-flat`. They meet its tolerance, while all neurons miss it by 0.02 points. That outcome is unchanged.
- The detector notebook now prints the split-half correlations the verifier found missing. They suggest the change comes mostly from lower correlation between days.

## Re-run
- **How it ran:** I ran all six notebooks with `entry.py run` in five parts, each from a clean environment. All passed, and their printed results match the previous run apart from the added lines and run times. `entry.py check` gives 0 errors.
- **No clean-run stamp:** the next `all` will execute everything again, about 3 h 10 min at today's speed.
- **Close to the time limit:** the learning notebook took 58 minutes against the 60-minute limit, and the seeds notebook took 56. On a slower runner they could fail it.

Three checks the verifier's points raise would need a new analysis and were not run:
- the first 6 s of a trial without requiring video
- the session as deposited, with all frames
- other fold seeds for the full-day fits

Nothing was committed or pushed.
