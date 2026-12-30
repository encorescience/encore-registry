Round 1 is answered for `anjum-2024-01`, and no outcome changed. The verifier's outcomes match the record on all 38 claims: 17 reproduced, 9 partially reproduced, 3 not reproduced and 9 blocked. `entry.py all` passes with 0 errors, and a second full run gave the same results. Nothing is committed.

## Main result
The combined LEAPD index is no better than chance once its parameter search is counted. I repeated the full search on 60 shuffles of the scores:

| Measure | True scores | Shuffled scores | p |
|---|---|---|---|
| Correlation with MoCA (leave-one-out) | 0.656 | 0.60 to 0.75 | 0.61 |
| AUC | 0.845 | 0.80 to 0.91 | 0.49 |

- **Search kept inside the training folds:** the correlation is 0.20 to 0.23 over three splits.
- **Advantage over beta power:** it was larger in all 60 shuffles than with the true scores.
- **Single electrodes:** these do beat every shuffle (p = 0.016), so a weaker real relation may exist.
- **Where it is stated:** the conclusions, README and record now say that a reproduced LEAPD claim matches the paper's number but is not evidence that the index measures cognition.

## Added or corrected, by problem number
- **Spectral reading (2):** the text now says the paper probably divided each spectrum by its total power. With that step, the beta and theta claims would be reproduced. The preset reading still decides, as the verifier advised.
- **Fragile outcomes (3, 4):** the conclusions now give the results by seed and by search reading.
- **The 0.671 correlation (5):** it is 60 Hz line noise shared by sub-121 and sub-133. There is no sign of a duplicated recording.
- **Filter (6):** the group's 2020 code uses the same filter form as ours. A new notebook, `filter_checks.ipynb`, tries a lower filter order, narrower bands and another LPC estimator. Correlations stay similar, but the chosen bands change.
- **p-values (7):** those of pooled and averaged rounds are no longer printed.
- **sub-087 (8):** leaving it out lowers the combined correlation to 0.638 and changes none of the outcomes rechecked.

## A problem I found myself
A kept copy of the round-1 run disagreed with the record on `table2-detection-all` at one seed. The likely cause is processor-dependent rounding. The code now compiles identically on every x86-64 processor, and all five seeds agree.

## Not done
- **100 shuffles:** I ran 60, because 100 would risk passing the notebook's one-hour limit.
- **Filter and estimator checks:** these cover only the paper's eight electrodes, to keep the run short. The Yule-Walker variant used to cover all 60.
- **Values read by eye from Figures 2 and 3:** not rechecked.
- **Reader questions:** none, as the verifier found no clear misreading of the paper.
- **`critical` findings:** the record has none, so round 2 has none to review.
