Round 1 of the revision for `herman-2020-01` is finished. The final clean run passes with no errors in about 7.5 minutes, and the conclusions match its numbers.

## Outcomes
No outcome changed, and the verifier agreed with all 25: 10 reproduced, 5 partially reproduced, 2 not reproduced, 8 blocked. `fig4-logistic-opposite-side` is still reproduced, but is now marked as resting on an assumption. The two model readings disagree there, and I chose the one that gives the paper's printed statistics.

## What I added or corrected
- **Behavior labels (point 1):** the missing label reading is now run for all four Figure 1 claims. It reverses only the false-alarm claim, `fig1e`. The 648-trial session counts against it, but the trial totals don't fully fit the reading I assumed either, and the notebook says so.
- **Example neurons (point 2):**
    - Figure 2E–H: the unit is now located in panels G and H, and its significance flags confirm the outcome.
    - Figure 2A–D: the deposited codes can't settle epoch 2, because the files list neurons in different orders.
- **Correlations (points 3 and 6):**
    - The verifier suspected 5 values per pair, which would leave out half the conditions. The order of the values shows 10 per pair, with every condition present.
    - The paper's joint fit now runs and gives the same widths as before, so the claim stays partial.
    - The refits now use maximum likelihood, and every fit converged.
- **Skewness, regressions and classifier (points 4, 5, 7 and 9):** I added the requested histograms, comparisons with the printed statistics, and the two matching classifier sessions. The notebook now says plainly that cue-side errors did not rise significantly more than epoch errors here.

## New findings
- **Finding 11 (data, major):** the Figure 2E–H neuron prefers opposite cue sides in two deposited files. If all opposite-side neurons are mirrored this way, the direction of the paper's opposite-side Figure 4 changes would flip. The files can't show whether they are.
- **Finding 12 (question for the authors):** the Methods call task-epoch categorical, but the printed statistics come from a numeric term.
- **Finding 5 (reworded):** it now describes the order of the correlation values.

## Not done
- The paper's Figure 4 histogram bars could not be compared, because only its text was supplied.
- The four extra seeds for the correlation-width tests use 2,000 refits each instead of 10,000, to save time; the claim's own seed uses the full 10,000.
- I added no reader question, since the verifier reported no misreading of the paper.
- Nothing is committed. The changes under `tools/` were there before this run and I left them alone.
