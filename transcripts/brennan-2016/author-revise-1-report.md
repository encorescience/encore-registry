I've answered round 1 of the verifier's report for `brennan-2016-01`, and seven of the 25 outcomes changed. The full run, `python tools/entry.py all entries/brennan-2016`, passes with 0 errors in 807 s. The notebook, README and record agree on every outcome, and nothing is committed or pushed.

## What changed in the outcomes
The totals are now **7 reproduced, 8 partially reproduced and 10 not reproduced**; before they were 6, 9 and 10.

All seven changes come from one decision. I adopted the verifier's reading of the control predictors, with word frequency and breaks both made orthogonal to Word Rate.

| Claim | Before | Now |
|---|---|---|
| `fig4-mg-node-counts-four-rois` | partially | reproduced (fragile) |
| `table1-latl-markov` | not | reproduced |
| `table1-latl-mg` | reproduced | not reproduced |
| `table1-lifg-markov` | partially | not reproduced |
| `table1-lptl-cfg` | not | partially reproduced |
| `table1-mg-absent-outside-left-temporal` | reproduced | not reproduced |
| `fig5-word-rate-localizer` | not | reproduced |

- **Why I switched:** the paper reports a correlation of -0.54. The new reading gives -0.52 and the old one gives -0.08. This check uses no brain data.
- **Caveat:** I knew the outcomes under both readings when I switched, and the claim's criterion says the paper's wording favours the old one. The entry says both, and shows both readings for every claim.

## What I added or corrected
- **New finding 11 (critical):** sub-38's raw functional images are stored front to back relative to their header, in all five dataset snapshots.
- **sub-38:** I preprocessed this participant here and ran the result as a variant. Only `table1-lifg-markov` would differ, becoming partially reproduced.
- **Extra variants:** I ran clitics, AR(1) errors and leaving out sub-53 under both readings. AR(1) would change eight of the fifteen region outcomes.
- **Other output:** I added scaled node counts, collinearity figures, a table for the cluster labelling rule, and checks of scan timing and SPM8 defaults.
- **Wording:** shares of readings are now described as counts, not weights of evidence.
- **Record:** I updated findings 3, 7, 8 and 10, and recorded the round claim by claim under `verifications`.
- **Dependencies:** adding `antspyx` moved numpy from 2.6.0 to 2.3.5 and scipy from 1.18.1 to 1.15.3 in the lock file.

## What I did not do, and why
- **sub-38 is not in the main analysis.** My preprocessing used different software and only an affine fit, so it isn't equivalent to the authors'.
- **The precentral label stays not reproduced.** None of the 218 voxels in that cluster passes the 25% labelling threshold. Counting any probability above 0% would make it partially reproduced, and the threshold is now stated as an assumption.
- **The preference for non-contiguous clusters is not implemented.** It is recorded as a deviation.
- **Head movement is still unexplained.** 14 of 23 participants exceed 1 mm, and I found no reason for it.
- **I cannot show that the original main reading was fixed before outcomes were seen.** There is no dated record, and the notebook header now says so.
- **The authors' Supplementary Tables were not available,** so nothing was checked against them.
- **I added no question about the claims file,** because the verifier reported no misreading of the paper.
