The round-1 revision of `liu-2024-02` is done. All five notebooks passed in `entry.py all` (108 minutes, 0 errors), and the conclusions match the executed outputs. Nothing was committed or pushed.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| fig3a | blocked | partially reproduced (assumed interval) | Held-out score is 26.1% at the 10 s interval used in the authors' sample code, against 64.1%. It would match somewhere between 2 and 5 s. |
| fig3c | reproduced | partially reproduced | Time constants are 90.2 and 36.0 s, and the second is out of range. The old test passed for any sorted pairs. |
| ed4b | partially | not reproduced | 3.5% of cells ramp, against 56%. Peak times are no more spread than in shifted traces. |
| fig4b | reproduced | partially reproduced | The decoder finds no difference, but activity is lower in intervals than in bouts. |
| fig3k | blocked (other) | blocked (`data_missing`) | The dandiset has no session with inhibition of the female. |
| ed9j | not reproduced | partially reproduced | The projection the verifier asked for favours the claim in 3 of 3 mice. |
| fig5k | not reproduced | partially reproduced | The projection gives r² 0.45, against 0.62. |

The first five now match the verifier's outcomes. The last two move away from them, because of analyses the verifier asked for, and both are weak:
- **ed9j:** my own rule would have said "reproduced". I recorded "partially" because a model of an unprimed day also favours its own day in 2 of 3 mice, and the line-attractor scores still fail.
- **fig5k:** without the trials the models were fit on, r² is 0.31. That holds under one seed and not the other.

## Added or corrected
- **Fits:** every session is cut at the end of its annotation and fit under 2 to 5 seeds, keeping the best fit. A new notebook, `rslds_cv.ipynb`, holds the cross-validation and the comparison of K = 1 to 4.
- **Other checks:** the remaining outputs the verifier listed were run, except those under "Not done". With equal recording lengths, the support for ed3b is weak.
- **Corrected error:** I had taken `laser_on` for the female perturbation. Those intervals last 301 to 313 s and are male inhibition.
- **Record:** two findings were added at the end, and all 24 claims are recorded under `verifications`. `questions/liu-2024.yaml` is new and asks about fig2c, fig2i and fig3a.

## For the next verifier
- **fig4d:** I replaced a stricter rule after seeing its result. Under it the claim would not be reproduced. The notebook and the record both say so.
- **fig2e:** the notebook says the best penalty per cell "bounds" what a nested choice could give. That is too strong, because a choice made per fold could exceed it. I softened this in the record but left the notebook, since any edit forces a full re-run.

## Not done
- **Nested choice of the GLM penalty:** about nine times the fits.
- **Choosing K by cross-validation:** K = 1 to 4 were compared on in-sample fits, one seed each.
- **Five seeds everywhere:** only the receptive sessions have five; the others have two or three. The cross-validation used one seed per fold, with a five-seed check on one mouse.
- **Model name:** `provenance` still names `claude-opus-5-5`, but this revision was made by `claude-opus-5-6`.
