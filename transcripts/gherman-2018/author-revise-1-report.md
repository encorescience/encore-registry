The round 1 revision is finished: three outcomes changed, and the totals are now 29 reproduced, 5 partially reproduced and 12 not reproduced. The full `tools/entry.py all` run passed in 40 and 45 minutes, and the entry check gives 0 errors. Nothing is committed.

## Outcomes that changed
The verifier had agreed with all 46 of my earlier outcomes. These three moved because I corrected the EEG decoder:

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig2a-topography` | partially reproduced | reproduced | 3 centroparietal sites, which meets the criterion. About 6 are expected by chance, so the evidence is weak. |
| `component-autocorrelation` | reproduced | not reproduced | R² is 0.0248 and the tolerance starts at 0.025, a miss of 0.0002. |
| `fig2g-repeat-same-direction` | partially reproduced | not reproduced | The ANOVA now has p = 0.063 (it was 0.002). |

## What I corrected
- **Invalid decoder readings (verifier's point B1):** every fold of the averaged-window decoders is now properly refitted. The main decoder matches a full refit to within 0.0002 in Az.
- **An error the report did not name:** the EEG channels are linearly dependent, and this added noise that moved some subjects' peaks. I fixed it, so all decoder-based EEG numbers changed, and I added it as a finding about the data.
- **Registration:** the seed was being ignored by the library. It is now fixed.

## What I added
- **Ratings claims:** the outcome of the four reported-confidence claims under all 12 model readings.
- **Peak window:** two group-level readings of the rule. Neither gives the paper's 708 ms.
- **Missed trials:** models with missed trials in their own regressors. At the authors' windows the VMPFC effect is strong (Z 3.9) only when missed trials count as lowest confidence, and otherwise near the threshold (Z 2.7).
- **`vmpfc-not-in-ratings`:** unrounded Z (2.538 against a threshold of 2.57). The outcome stays reproduced, but the text says it is not evidence of an absence.
- **Other checks:** registration overlays, brain coverage, results without subjects 6 and 11, and a 24-subject version of the rating model.
- **Records:** the verification round for all 46 claims, and a question for a reader about the peak-window rule in `questions/gherman-2018.yaml`.

## Not done
- **Executed copies slightly behind:** after the final run I corrected two sentences in `fmri.ipynb`, the runtimes, and the README's stated times. The code cells are identical to those executed, but the local copies in `executed/` still show the old sentences. Another full run would have passed the 22:10 limit, so the entry needs a fresh run before the round 2 handover.
- **Other registration seeds:** not run, because of time. Results at the edge of a threshold (`vmpfc-not-in-ratings`, `fig6-ppi`) could differ under another seed.
- **When the main fMRI reading was chosen:** no output can show this, so I deleted the statement about it.
