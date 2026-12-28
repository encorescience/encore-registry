# Round 3 verification report, capurro-2026-01

By my count, the claims file has 57 claims. The attempt record has 57 outcomes: 8 reproduced, 3 partially reproduced, 1 not reproduced and 45 blocked. One outcome has a `proposed` change, ds2-shorter-trains, and I reviewed only that one. Cell numbers are zero-based positions in the notebook.

| Claim | Proposed outcome | Agree? | Your outcome if different | Reason |
|---|---|---|---|---|
| ds2-shorter-trains | partially reproduced (recorded: not reproduced) | **Yes** | none | With C3, and C4 where C3 is noisy, both length 2 means are within tolerance. T2 holds at lengths 2 to 6 and fails at length 7 (cell 44), which is the partial grade in the claims file. The cleaner channel behind "not reproduced" does not fit Table S7 (cell 35). The partial grade depends on the noise cutoff, which the record should say (section 3). |

## 1. Do the numbers derive from the data?

Yes. I refitted T2 for lengths 2 to 11 with my own code, using the train counts per recording printed in cell 39. I did not recompute the version with the longest length present, because the printed counts pool trains of 12 or more SOs.

| Reading | Length 2 means, young / elderly | p, length 2 | p, length 7 | Matches cell 44? |
|---|---|---|---|---|
| C3, and C4 where C3 is noisy | 0.691 / 0.859 | 0.028 | 0.073 | Yes |
| Cleaner channel | 0.707 / 0.866 | 0.52 | 0.32 | Yes |
| C3 for all | 0.668 / 0.859 | 0.034 | 0.042 | Yes |
| C4 for all | 0.693 / 0.834 | 0.67 | 0.18 | Yes |
| Young channels that give Table S7, C3 in the elderly adults | 0.685 / 0.859 | 0.020 | 0.039 | Yes |

- **Table S7:** I extracted it from the supplement PDF. The means, SEMs and coefficients in cell 35 match it, as do the claim's expected values and tolerances. The cleaner channel gives -0.14 at length 2 against 0.576, and about half the paper's value at lengths 3, 5, 6 and 7, as stated.
- **All 65,536 elderly choices (cell 37):** for lengths 2 to 11 I get 22.4% not, 40.9% partial and 36.7% full, equal to the notebook. I did not recompute the 82% and 58% for the longest length.
- **The Table S7 match (cell 36):** I did not repeat the search over 8,388,608 young choices. The output supports the text: one full match, and full matches for 5 of 24 shifted tables.

## 2. Was the choice made to reach the result?

I see no sign of it.

- The rule was chosen after seeing the data, and cell 38 says so.
- It gives a lower grade than two alternatives the author reports, C3 for all and the young channels that give Table S7.
- The author declines to use the Table S7 match because it was found from the values the claim is judged on. That is right.
- Leaving out the recordings with a noisy C3, instead of switching them to C4, also gives a partial result (length 7 p = 0.10 and 0.091, cell 44).

## 3. What the record does not say

**The partial grade depends on one recording.** The cutoff of 60 noisy epochs has no stated basis. The noisy C3 counts are 78 (sub-5), 144, 173, 180 and 348 (cell 12). With any cutoff from 78 to 143, sub-5 stays on C3 and the claim meets the full criterion.

| Cutoff (lengths 2 to 11, my computation) | p, length 2 | p, length 7 | Grade, C3 in the elderly | Elderly choices: not / partial / full |
|---|---|---|---|---|
| 60 (author) | 0.028 | 0.073 | partial | 22% / 41% / 37% |
| 78 to 143 | 0.005 | 0.042 | reproduced | 4% / 12% / 84% |

Raising the cutoff further also gives the full claim at each step, up to C3 for all. This does not overturn the proposal, since the only full match to Table S7 takes C4 for sub-5. It does show that the evidence separates "partial" from "reproduced" weakly, while "not reproduced" is the least supported on any C3-based choice.

**The 78% and 82% are conditional.** They vary only the elderly channels, with the young channels fixed by the rule. The reason text says "for the elderly adults", but it should add that the young channels are fixed. When I also drew the channels of the 18 other young recordings at random (1,500 draws), about 84% failed. The outcome therefore rests on the C3-based assumption for the young adults, and `assumed: true` must stay.

## 4. Is the criterion applied as written?

- **Within the chosen reading, yes.** The criterion asks for the means within tolerance and T2 p < 0.05 at each of lengths 2 to 7 for the full grade, and for lengths 2 and 3 to hold for the partial grade. Direction is read from the means, as the claims file says.
- **Across readings, no, and the record says so.** The claims file grades a claim as reproduced when it holds under one reading. C3 for all is a named reading (O12) and meets every condition, so by the letter the outcome is reproduced.
- **I still support partial.** The Methods say the channel was chosen for each subject by quality. C3 for all keeps sub-3, which has 348 noisy epochs and 61 of the 72 C3 trains of over 11 SOs (cell 44). This was also my round 2 grade.

I found no misreading of the paper in this claim.

## 5. Changes to make with the new outcome

1. Set the outcome to partially reproduced and `measured` to 0.691 and 0.859. The present values, 0.707 and 0.866, belong to the cleaner channel.
2. State in the notes and in cell 45 that a cutoff from 78 to 143 noisy epochs would give the full claim, because of sub-5.
3. State that the shares over elderly choices hold with the young channels fixed by the rule.
4. Update the text that describes the outcome as pending: the notes and first deviation of the claim, cell 45, the summary (cell 64) and the README.
