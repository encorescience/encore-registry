No outcome changed in this revision: all 21 claims stay `reproduced`. The verifier agreed with 20 and would call `reliability-5min-age` not reproduced; I kept that outcome and recorded the disagreement. The entry passes its check with 0 errors and ran clean in 178 s. Round 1 is recorded under `verifications`, and nothing is committed.

## The disagreement: `reliability-5min-age`
- **Why I kept it:** the protocol takes the outcome under the claim's own seed, and the per-pair reading meets the criterion there (P = 0.045). It stays marked as an assumption and seed sensitive, and is now also described as at the threshold.
- **What decides it:** the pooled reading turns on one pair of intervals from patient 13. Exactly 2.523% of channel orders beat that pair's product, against a limit of 2.5%, so it passes or fails by chance.
- **Over 60 more seeds:** the pair passes in 30, and the pooled reading then meets the criterion with the paper's own values. In the other 30 it is not significant.
- **With unlimited permutations:** the pooled reading gives P = 0.080, as the verifier found. The per-pair reading gives P = 0.0499, which only just meets the criterion.

## Added or corrected
- **Matching sets of runs:** across all 1,152 combinations of equally good sets, no outcome changes. For patient 22, 29 sets fit the HFO count alone, and four claims would fail with some of them (`snr-rba-medians` and Figures 3D, 3E and 3F).
- **Channel for patients 14 and 25:** this matters. With their busiest channel, `hfo-characteristics-medians` would be partially reproduced and `fig3f-snr-rba` not reproduced. I kept Table 1's channel as a stated assumption.
- **Wrong cause corrected:** the record blamed the choice of runs for three results that depend on the channel used with them (the HFO medians, Figures 3A and 3D).
- **`fig3e-rba-age`:** now marked as resting on an assumption, which makes 13 such outcomes.
- **Now stated openly:** the frequency measure was chosen after seeing that it matches Table 1, and using two selections of runs is my inference, not the paper's.
- **Other output the verifier asked for or raised:** the montage length (52), events without a trough (210 of 2,367) and a patient group based on the deposited runs.
- **Findings:** two new ones about the paper, on the channel choice and on patient 13. The finding on the extra runs has corrected counts.

## Not done
- **100,000-product rerun:** I used 50,000 products per pair and computed the pairs near the limit exactly, which settles them better than more random draws.
- **Contradiction in the claims file:** its `checks` entry still says Table 1 rules out dropping the odd interval. I can't edit that file, and this isn't a misreading of the paper, so I added no question. A reader should correct it.
- **SPSS manual quotation:** not rechecked. Trimming makes no difference to the adopted result.
