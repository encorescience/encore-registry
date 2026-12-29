The round 1 revision of `brezovec-2022-02` is finished. The full re-run passes (`entry.py all`, 27 minutes), `check` gives 0 errors, and every conclusion matches the final run's output. Nothing is committed.

The 54 claims now stand at 33 reproduced, 15 partially reproduced and 6 not reproduced.

## Outcomes
| Claim | Verifier | Now | Why |
|---|---|---|---|
| `fig2c-lobula-bands` | not reproduced | **changed** from partially to not reproduced | The criterion needs a trough below half the lower peak in both profiles and defines no partial outcome. |
| `fig6d-network-sizes` | not reproduced | **changed** from not to partially reproduced | In the runs the verifier asked for, one listed walking variable recovers 59% and 63% of the two Table S1 lists. This is fragile, and the result says so. |
| `figs3c-width-grows-with-lag` | partially reproduced | **kept** as reproduced, disagreement recorded | With the notch filter at the right frequency, R is 0.496 (paper 0.49). Only one of the 12 values in the main analysis matches. |

## Corrected
- **Notch filter:** it now sits at the files' own volume rate, 1.88 Hz; the printed 1.8 Hz is shown as a variant.
- **Turn direction:** the assumption is now only that the low-x side of the brain goes with positive `dRotLabZ`, as in the paper. The registered movie is a mirror image of the raw stack in all nine flies. The files can't settle left and right, so this stays a major finding and a question for the authors.
- **Smaller fixes:** edge bins no longer count as peaks. The Table S1 network results now say they test the paper's list, not the dataset.

## Added
- Results with the opposite turn pairing for every claim that depends on it.
- The Figure 5C regions and the networks under all three walking variables and three accuracies.
- Unique walking contribution counted only inside the brain.
- Tests that shift the synapses and region labels by 4 µm.
- How the Figure S7 contours were read, with 30 settings around them.

## Not done
- **Nonlinear registration step:** I left it out because it takes about 9 minutes to load, its inverse does not converge, and the labels fit slightly worse with it. The 4 µm shifts estimate its effect instead.
- **Questions file:** none was needed, because the verifier found no misreading of the paper in the claims file.
- **Exact repeatability of Figure S6:** the clustering varies by about 1% between runs. The notebook says so, and it changes no outcome.
