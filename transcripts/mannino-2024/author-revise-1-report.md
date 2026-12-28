Round 1 of the verification is answered and recorded. The clean re-run passed in 21 minutes and `tools/entry.py all` ends with 0 errors. The record now has 11 claims reproduced, 10 partially reproduced, 9 not reproduced and 2 blocked.

## Outcomes
- **Changed:** `fig5-bout-effect-sizes` goes from partially reproduced to not reproduced. The REM-like effect size is undefined in every reading, and I had wrongly counted it as larger than the others.
- **Kept against the verifier:** `fig7b-equal-mixed-sex-model` stays reproduced; the verifier would give partial. The criterion has no partial class, and both of its readings are met at the claim's seed. Over all 5000 simulated datasets the effect is missed in 48.9%, just under half, and the notebook and record say so.
- **Now marked `seed_sensitive`:** `fig8b-unequal-mixed-sex-model` and `simulation-bias`.

## Corrected
- **Days in cohorts 1 to 3:** the critical finding wrongly said some hours matched neither day. The two sets of columns share 30 of 48 hours in cohort 1 and 24 in cohorts 2 and 3.
- **`simulation-bias`:** the notes said the outcome held at every seed; it fails at one.
- **Assumptions:** using the deposited decimal columns and rounding the daily minutes are now stated as assumptions.
- **Conclusions:** they now say the failures on hourly patterns, REM-like sleep and bout lengths mainly reflect the cohort term and the zero-length bouts, not different data.

## Added
- **Likely explanation of the paper's numbers:** writing the nesting the wrong way round gives the same p-values as the animal-only model that matches Table 1. It does not explain the paper's cohort figures.
- **Spline selection:** repeating the paper's AICc selection favours six or seven interior knots for most outcomes, not three and five. This is a new finding about the paper.
- **Sensitivity to cohorts 1 to 3:** without them, Figure 1A falls from 14 to 5 significant tests of 28. With their days put right it is 15.
- **Other outputs:**
  - every sex-difference claim judged under each model
  - the dark-period test under all readings
  - power results by seed
  - quotes from the dataset's README
- **Questions for a reader** (`questions/mannino-2024.yaml`):
  - whether zero-length bouts should be kept
  - whether "d ≤" values are upper bounds
  - whether Table 1 should test days within each sex

## Not done
- I did not search other archives for the EEG/EMG recordings. The paper names no deposit, so those two claims stay blocked.
- I asked no question about the knot search, because the paper itself states three and five knots.
- The entry gives a runtime of 25 minutes; I left it, since any edit forces another full run.

The untracked `.bashrc`, `.vscode`, `scripts` and similar names in `git status` are sandbox placeholders and should not be committed.
