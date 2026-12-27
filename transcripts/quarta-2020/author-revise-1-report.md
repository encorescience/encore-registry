I've finished the round-1 revision of `quarta-2020-01`. The clean re-run passes (741 s), the entry check gives 0 errors, and every outcome in the record matches the notebook's final table. Nothing is committed or pushed.

## Why the numbers moved
The committed record and the executed copy the verifier read held different numbers from the same code. The likely cause is rounding: going from single to double precision alone sends one mouse's component factorization (NMF) to another solution and flips outcomes. The arithmetic is now fixed, and repeat runs on this machine give the same numbers.

## Outcomes
There are now 11 reproduced, 9 partially reproduced, 11 not reproduced and 3 blocked. Seven changed:

| Claim | Before | Now |
|---|---|---|
| `fig3cd-vigorous-and-modest-areas` | reproduced | partial |
| `fig4b-peak-after-onset` | reproduced | partial |
| `fig4c-anova-window-area` | reproduced | partial |
| `fig4a-motor-highest-peakmax` | partial | not reproduced |
| `fig4c-rest-to-premove-increase` | partial | not reproduced |
| `fig5-four-clusters-in-grasp` | partial | not reproduced |
| `fig5-seed-pixel-agrees` | not reproduced | partial |

The first five now match the verifier. Three outcomes still differ from its table, with the reasons recorded:
- **`fig2ab-late-rostrolateral-increase`:** kept as partial, where the verifier gave reproduced. The left hemisphere now falls (1.58 to 1.50%).
- **`fig5-four-clusters-in-grasp`:** the verifier gave partial. The third merge is now at 3.87, below the cut of 4.
- **`fig5-seed-pixel-agrees`:** the verifier gave not reproduced. It is now scored on its best reading, as the verifier's own problem 1 asked.

## Added or corrected
- **Outcome table:** the notebook now shows every outcome under 20 alternative analyses and without the recording whose clock is in doubt (`gcamp31_0228_4`).
- **Dependence on the random start:** 15 of the 30 outcomes tested on the neural signal change with at least one of four random starts. Four change with all four, so they say little: vigorous areas, threshold crossing, snout anticorrelation and seed networks.
- **Extra outputs:** component maps, bootstrap intervals, detectable differences, chance levels and the undershoot after the movement.
- **Assumptions:** outcomes that rest on a choice the paper leaves open are now marked, including the component rules, filter type, masked pixels and stopping point.
- **Record and README:** every claim has the verifier's reason and my response. Two author questions (findings 8 and 12) are reworded, with order and severities unchanged. The stated run time is now 12 minutes.

## Not done
- **Video scale:** it could not be confirmed, because no file in the dataset gives it.
- **Factorizing the unmasked frame:** this is a variant, not the main analysis, because the Methods refer to "the edge of the mask". I already knew its results when I decided this, and the notebook says so.
- **Files missing from the verifier's directory:** the protocol and archive documents it lacked are a workflow matter, so I left that alone.
- **Claims and questions files:** neither was changed, as the verifier found no misreading of the paper.
