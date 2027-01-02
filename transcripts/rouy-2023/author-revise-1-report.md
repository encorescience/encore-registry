Round 1 of the verification for `rouy-2023-01` is answered and recorded. The entry re-ran in full without errors (1937 s), the final `python tools/entry.py all entries/rouy-2023` reused that run, and the record has 0 errors. Nothing is committed.

## Outcomes
**No outcome changed.** The verifier gave the same outcome for all 29 claims: 17 reproduced, 9 partially reproduced or not, and the rest as below.

| Outcome | Claims |
|---|---|
| Reproduced | 19 |
| Partially reproduced | 7 |
| Not reproduced | 1 |
| Blocked | 2 |

Please use the table: the split in the sentence above it is wrong.

`fig4-late-interaction` stays partially reproduced, but is now called weak and resting on an assumption. Read literally at 914 ms, as the criterion says, it is not reproduced. The paper's direction holds only inside the cluster.

## Added in reply to the report
- **Late interaction:** F, q and both groups' slopes for every sample from 450 to 700 ms, with a new plot.
- **False positives:** with shuffled predictors, the paper's mixed model gives p < 0.05 in 20 to 45% of samples. The 55 ms late run is matched or exceeded in 12% of shuffles. This is a new finding at the end of the record.
- **Model checks:** degrees of freedom and p-values are now tested as well as F.
- **Variants:** each significant run alone, fits without rounding confidence, and narrower priors for the "no difference" claims.
- **Sources and labels:** the cited lines of the authors' code are printed, and all 63 channel labels are compared.
- **Excluded trials:** percentages of trials presented, and bounds on onsets later than 6 s.

## Corrected
- **Late-trial list:** I had misread its numbering. Excluded trials are now 7.09% and 15.62% (were 7.07% and 15.48%); p is still 0.017.
- **Mixed-model optimiser:** it could stop at a zero variance. No significant period changed.
- **"Each run alone gives the same outcome":** this was wrong for `fig3-confidence-no-group-effect`, where the second run alone gives a BF01 of 2.64, under the limit of 3.
- **Rounding confidence:** the exact match in `onset-electrodes` depends on this step of the authors' code. Without it the claim would be partially reproduced.

## Not done
- **All-trials reading (T-a):** the datasets lack behaviour for removed trials.
- **Onsets later than 6 s:** these can only be bounded, because onsets of removed trials are not stored.
- **Comparison with the original brms, JAGS and EEGLAB:** they are not available here.
- **Questions file:** none was needed, as the verifier found no misreading of the paper.
- **Blinding:** the verifier's notebook still contained my summary table, so its outcomes were not blind. I recorded this but did not change the tool that strips conclusions.
