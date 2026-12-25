The round-1 revision is done and recorded. Three outcomes changed, and the re-run of the entry passed with 0 errors in 18.6 minutes. Of 54 claims, 15 are now reproduced, 13 partially reproduced, 12 not reproduced and 14 blocked. All results are for monkey M1 only.

## Outcomes
The verifier disagreed on five claims.

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig6hi-raw-peak-declines` | not reproduced | partial | The sign and size match. It is significant with the raw peak recomputed as the paper defines it (p = 0.021), but not with the deposited heights (p = 0.22). |
| `fig6lm-cs-weak-decline` | not reproduced | partial | The paper supports both log and untransformed strength. Only the untransformed one declines significantly. |
| `table1-od-non-significant` | partial | reproduced | Section 3.5.4 says ocular dominance was non-significant "upon cross-validation", so that is the test now judged. |
| `firing-rates` | reproduced | kept | One of the criterion's three readings matches, which the protocol counts as reproduced. |
| `fig8-od-pair-types` | partial | kept | One of the criterion's two parts holds. |

The three changed outcomes are marked as resting on an assumption. The two I kept have the disagreement recorded.

## What the added checks show
- **The paper's main claim is less secure than its outcome suggests.** With the deposited correlations, distance adds nothing beyond the tunings. With correlations recomputed from the deposited spikes, distance adds about 2 to 3 points of explained variance for correlation strength. The paper's own test detects this in 15 to 30 of 100 redraws, against 1 of 100 with the deposited values. The outcome stays reproduced on the deposited values, and the conclusion, summary and README all say this.
- **New data finding (major):** 31 pairs are marked significant although their strengths are below that of a typical non-significant pair. At most 2 of them are significant when recomputed. They cause the negative explained variance for strength.
- **Other outcomes that depend on the deposited values:** several more would change with recomputed correlations. The notebook has a table of them.
- **Low explained variance stands:** no variant reaches the paper's values for the five-factor model.

## Also added
- A check of all eight possible unit placements on the probe; only the one used matches the spike files.
- A comparison with Figure 1D that supports the assumed ocular dominance sign. I read the figure's values by eye.
- The M1 side of `table3-consistent-across-monkeys`.
- A reader question on the wording of `fig8-od-pair-types`, in `questions/chu-2014.yaml`.

## Not done
- **Six model claims not repeated on recomputed correlations:** they are listed in the notebook. The verifier had not asked for them.
- **Site-build tests unfinished:** `tests/test_build_site.py` hit my time limit with no failure shown up to then. The other ten test files passed.
- **Nothing committed:** `git status` also lists `scripts` and some dotfiles, such as `.bashrc`. I did not create them; they look like sandbox placeholders and should not be committed.
