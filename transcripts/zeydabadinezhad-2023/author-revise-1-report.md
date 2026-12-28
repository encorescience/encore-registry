The author-revise-1 step for `zeydabadinezhad-2023-01` is finished, except that **the final code has not passed one complete `entry.py all` run**. Nothing is committed or pushed.

## Run status
- **What failed:** in the one full run, the two new notebooks passed. The main notebook stopped after 9 minutes on a bug of mine in a table.
- **What I did:** I fixed the bug and ran the main notebook alone, with the tool's own command in the same environment. It finished without errors in about 36 minutes. A second full run (about 110 minutes) would have passed the 07:20 stop.
- **What this leaves:** there is no `.clean-run.json` stamp, and `result.json` still shows the failed run. `python tools/entry.py all entries/zeydabadinezhad-2023` still has to be run.
- **What holds:** all three executed notebooks have the same source as the entry. I compared the main notebook's conclusions with its new output and they match. `entry.py check` gives 0 errors, and I rebuilt the handover package.

## Outcomes
No outcome changed. The verifier agrees with 20 of 22.

The other two are `fig5-auc-selected-30hz` and `fig5-selection-improves-30hz`. The verifier would call them partially reproduced, because three of five seeds miss the tolerance. I kept them as reproduced and seed-sensitive, because the protocol takes the outcome from the claim's own seed. The record gives both views and says the result is fragile.

Five more claims are now marked as resting on an assumption: `sample-counts`, `fig2-top-features-10hz`, `fig2-selected-set-10hz`, `fig4-selected-set-30hz` and `figs8-figs9-random-forest-best`.

## Added
- **Selection and scores notebook:** it covers cross-validated selection as in Table 2, permuted labels, selection inside the training folds, ten 80 % training splits, sampling with replacement and a tuned forest.
    - Selection gains are as large with permuted labels as with true ones.
    - The gains disappear when features are selected inside the training folds.
- **Signal processing notebook:** it covers the Methods as written, removal of the stimulation line, sessions with and without visible pulses, and other feature definitions.
- **Main notebook:** it has the outputs the verifier asked for, and a table of what most claims would be under the Methods as written. Several would be worse.
- **Record:** it has the round 1 verification and a new finding that the deposited code does not cross-validate all the methods Table 2 says it does.

## Corrected
The 80 % training-set check had used one split for selection and another for scoring. The reversed order it showed at 30 Hz came from that mistake. With matching splits, ten together meet the criteria at both frequencies. Single splits vary, and the one in the main notebook reverses the 10 Hz order.

## Not done
- Approximate and sample entropy were not recomputed at 2 kHz; they stay at 1 kHz.
- The tuned forest uses random search over a range I assumed, not Optuna.
- Figs 1 to 5 and Table 2 were not checked as images.
- There is no questions file, because the verifier found no misreading that changes a criterion.
