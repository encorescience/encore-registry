The round-1 revision of `braboszcz-2017-01` is finished. Three outcomes changed, and each of the verifier's points has a fix or an explanation in the record. The full run passes in about 13 minutes and the entry's check reports 0 errors. Nothing is committed or pushed.

## Outcomes that changed
The totals are now 30 reproduced, 10 partially reproduced, 2 not reproduced and 2 blocked.

- **`fig4d-gamma-correlates-with-experience`: not reproduced → partially reproduced.** The verifier was right that my outlier rule differed from the toolbox the paper cites. With the toolbox's rule, r is 0.14 (CI -0.20 to 0.44). In 9 of 26 readings HYT7 and ISY6 are removed as outliers and the claim is reproduced.
- **`fig5d-muscle-components-no-difference`: not reproduced → blocked (`methods_underspecified`).** The paper does not say which muscle components it used. Twenty selections fit its counts equally well, and the best two differ in two components and give opposite answers.
- **`muscle-components-no-gamma-correlation`: reproduced → blocked**, because it needs the same components. The CI excludes 0 in 11 of the 20 selections.

The verifier had agreed with the earlier outcomes of both muscle claims, so round 2 should look at those two blocks.

## What I corrected
- **Missing subject:** I had wrongly said the paper's correlation rests on HYT26, the subject missing from the dataset. This is fixed in the notebook, README and finding 4, which I lowered from major to minor.
- **Rank-sum tests** now correct for ties.
- **Electrode counts** on the "0.025 per tail" lines now use that level.

## What I added
- **Meditation against mind wandering:** still not reproduced, but now stated as depending on the reading. At least one of its eight tests would pass by chance 55% of the time.
- **2 mV rule:** the main gamma and alpha results hold without it when the log is averaged over epochs.
- **Other checks:**
  - five seeds for the stricter readings
  - two more electrode sets for the power ratio
  - the reason for pooling questionnaire items
  - three new plots
- **New finding 20:** the authors' files remove 0 to 8 components per subject, while the paper says one to five.

## Not done
- **Paired ratio test (15 degrees of freedom):** the matched pairs are not published. I show 2,000 random pairings instead, which agree with the unpaired test.
- **Lifetime hours:** these can only be checked against the authors' own table, because the dataset does not include them.
- **Questions for a reader:** none added, since the verifier reported no misreading in the claims file.
