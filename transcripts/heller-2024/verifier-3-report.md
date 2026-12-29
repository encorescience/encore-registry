## Scope

The attempt record holds one outcome with a `proposed` entry, `fig3c-a1-distractor-smaller-than-target`. The record and the claims file both hold 31 claims. Recorded outcomes are 18 reproduced, 3 partially reproduced, 9 not reproduced and 1 blocked. If the proposal is accepted, these become 18, 2, 10 and 1.

`docs/protocol.md` is not in my materials. I took the rule for conflicting readings from the record's quotation of author step 1.6: use the outcome all readings give or, when they differ, the one under the adopted assumption. Cell indices count from 0.

## Result

| Claim | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| `fig3c-a1-distractor-smaller-than-target` | not_reproduced | **Agree** | – | The direction matches the paper, but the adopted z-scored reading gives p = 0.0539, so the p < 0.05 part of the criterion fails (cell 44). The criterion has no partial outcome. |

## Checks

**The numbers derive from the data.**
- Cell 44 decodes the pupil-corrected single-trial responses (`R['all']`, built in cell 1) with `tin.decode`. It averages pairs within each site and runs a paired Wilcoxon test over 18 A1 sites. This follows D1 and D4 to D8 of the claims file.
- No result is hard-coded, and the paper's p-value does not enter the calculation.
- The same code, run with the authors' settings, correlates at 0.995 or more with their cached d-primes (cell 13).

| Reading | Gain, D vs. D | Gain, T vs. T | p, claim's seed | p, five seeds | Median p | Seeds below 0.05 |
|---|---|---|---|---|---|---|
| z-scored (adopted) | 0.068 | 0.134 | 0.0539 | 0.0539, 0.0599, 0.0987, 0.0066, 0.0737 | 0.0599 | 1 of 5 |
| Spike counts | 0.055 | 0.134 | 0.0342 | 0.0342, 0.0432, 0.0814, 0.0304, 0.0737 | 0.0432 | 3 of 5 |

**The choice was not made to reach the result.**
- Z-scoring is reading (a) of D3 in the claims file and follows the wording of the Methods. It is the adopted reading for all the Figure 3 claims, whichever way they come out.
- The seed is derived from the claim's name (`tin.seeds`).
- Correcting the catch for pupil is also the claims file's stated main analysis.

**The criterion is applied as written.**
- It asks for a smaller mean change for D vs. D with p < 0.05, "under the readings of D3", and defines no partial outcome.
- The z-scored reading fails by the claim's seed and by the median over seeds, so the record's deviation from the median does not matter here.
- Requiring both readings to pass also gives not reproduced. Only accepting any one passing reading would give reproduced, and the quoted rule excludes that. I used that looser approach in round 1, so this replaces my round-1 outcome.
- The comparison with `fig3s2-dpeg-selective-without-pupil-correction` is fair. There, too, spike counts pass and z-scored responses fail (cell 53).

**Claims file.** I found no misreading of the paper for this claim. The quote, p = 0.048 and n = 18 match the legend of Figure 3C.

## Points to report with the change

None of these changes the outcome.

1. **A variant that supports the claim is not mentioned.**
   - With hit and correct reject trials only, p is 0.0013 z-scored and 0.0093 with spike counts, both under the claim's seed only (cell 44).
   - The paper's Results say "we focused only on correct trials in our decoding analysis". The claims file (D2) makes hit, correct reject and miss the main result, so this stays a variant.
   - Neither the conclusion in cell 45 nor the record's notes for this claim give these values. Cell 42 does report the same variant for `fig3c-a1-not-selective`. It should be added here, because the failure depends on the choice of trials as well as on z-scoring.

2. **The failure is very narrow and should be read as inconclusive, not as evidence against the paper.**
   - In the exact test with 18 sites, 0.0539 is the next possible p-value above 0.0483, which rounds to the paper's 0.048.
   - Keep `assumed: true` and `seed_sensitive: true`.

3. **The catch-correction result needs its seeds in cell 45.**
   - The conclusion gives z-scored p = 0.0483 with the catch uncorrected, under the claim's seed.
   - Only two of five seeds pass there, and the median is 0.0814 (cell 44). The record lists the five values, but the conclusion does not.

4. **The authors' own settings do not pass reliably either.**
   - Spike counts with the catch uncorrected give p = 0.0432 under the claim's seed, but a median of 0.0539, with two of five seeds passing (cell 44).
   - The authors' cached results give p = 0.0665 (cell 13). The record states this but cell 45 does not, and it is useful context for the reader.

5. **Text to update if the change is accepted.**
   - The outcome in the record, the README table, the result line in cell 45, and the table and totals in cell 129.
   - The record's deviation explaining why "partial" was used should then be removed or reworded.
