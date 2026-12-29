The one proposed change is applied, and no proposals remain in the record. `python tools/entry.py all entries/jernigan-2026` passes with 0 errors. The two full runs in this session gave the same results. Nothing is committed.

## Outcome changed
**`fig4d-scramble-si-declines` went from partially reproduced to reproduced.** This was the only claim the verifier reviewed, and it agreed. It noted that its agreement is not independent, because the change was its own round-2 suggestion.

The 45 outcomes are now 12 reproduced, 9 partially reproduced, 9 not reproduced and 15 blocked.

## Now stated with the new outcome
The notebook result and the notes now cover the points the verifier asked for; the summary and README row give the first two in short:
- **Later reversal:** the unbroken drop below silhouettes lasts only from about 100 to 540 ms. From 580 ms on, the scramble index is above the silhouette index in 12 of 13 bins of the fit, and in 9 of 13 of the observed means.
- **Single cells differ from the paper:** only 4 of 33 cells show the pattern on their own, while the paper's Methods say it holds for individual units too.
- **Reading of the criterion:** "falls below both after its first peak bin" is read as a drop that follows the peak. Read as below both in every later bin, the claim would be partially reproduced.
- **Substituted model:** the penalised spline is now called "similar to mgcv's default", with the difference in basis named.

## Added to the notebook
- **Dropped values by category:** the 374 undefined values are 132 for scrambles, 109 for front wasps and 133 for silhouettes, out of 891 each.
- **Repeat without the gaps:** I also repeated the test on the 734 cell-bins where all three categories are defined. The scramble index is still lower than both, by 0.38 and 0.22 (p < 1e-9).

Round 3 is recorded under `verifications` with the verifier's reason and my response.

## Left as is
The verifier noted that the claim leaves out the paper's statement about individual cells. It called this a gap and not a misreading, so I did not change the claims file or add a question for a reader.
