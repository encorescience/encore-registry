The round 1 revision of `direito-2021-01` is finished, and no outcome changed: 10 reproduced, 5 partially reproduced, 2 not reproduced, 3 blocked. The clean run passed in 23 minutes, `entry.py check` gives 0 errors, and nothing is committed.

## The one disagreement
The verifier would call `table1-condition-clusters` reproduced, because the run it read found 12 of 15 clusters, which is the cut-off. I kept it as partially reproduced and recorded the disagreement.

- **Why the counts differ:** the same code and seed give 11 here. The brain alignment amplifies tiny rounding differences between processors, which is the most likely cause. The notebook now fixes the numerical kernels, but I could not test that on a second machine.
- **How close it is:** two of the five seeds give 12, and so do leaving out sub-06 and the main map with ten 1 mm voxels.

## What the added checks show
- **Positive against negative feedback** (`fig8-positive-stronger`): the difference is already there before the cue. With that level taken away, positive no longer exceeds negative in all four regions in any of 16 readings. The criterion is met, but this does not show a response to valence.
- **Ventral striatum** (`text-ventral-striatum-valence`): the result depends on sub-04, who moves most. Without sub-04, p is 0.066 or 0.100, depending on whether the map is remade.
- **Threshold against modulation** (`fig6-threshold-unrelated-to-success`): now stated as fragile. It is significant in only 3 of 10 leave-one-out samples.
- **Table 1 matching by named region:** about 13.7 of 15 matches are expected by chance, so that rule tells us almost nothing.
- **Participants left out:** six outcomes would change without sub-04, sub-06 or both. The recorded outcomes keep all ten, as the paper does.

## Other corrections
- Every primary reading is now declared in the notebook's first table.
- The 1 mm voxel reading is now run on 1 mm voxels, using first-level estimates interpolated from the 3 mm grid.
- Other target-box sizes and other ways of naming the successful participants were added.
- Alignment and motion checks were added, with plots for sub-04.
- Figure 9's bars were removed from the beta plot, because the paper does not give their scale.
- `questions/direito-2021.yaml` asks a reader whether `fig4-success-declines` should require a fall at every step.

## Not done
- **Seeds:** the other readings were repeated under all five seeds only for Table 1, `fig3-reward-salience-clusters`, `fig5-peak-4omi-higher` and `fig6-threshold-unrelated-to-success`. The remaining claims were repeated in their primary reading only.
- **Blocked claims:** the three are unchanged, as the verifier agreed that their data are not available.
