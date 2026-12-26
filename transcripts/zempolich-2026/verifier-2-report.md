# Verifier report, round 2: doi:10.64898/2026.08.02.742317 on DANDI:001259 v0.261013.2200

Cells are B = `behavior.ipynb`, N = `neurons.ipynb`, P = `population.ipynb`, with new indices. I read the printed outputs and re-ran nothing. The attempt record gives 59 claims: 26 reproduced, 10 partially reproduced, 10 not reproduced and 13 blocked. The README and the three summary tables agree with it.

## 1. Outcomes and assumptions

**I agree with all 59 stated outcomes.** Only `fig3e` differs from my round-1 outcome.

| Claim(s) | Comment |
|---|---|
| `fig3e` reproduced (assumption) | I accept this by the letter of the criterion: 173 and 171 neurons against 158 ± 15.8 (N58). It is the weakest "reproduced" in the record; see below. |
| `fig2b` partial, `ed4ef` reproduced | Agreed with the 12 and 9 groups (B35, B40). |
| `fig1h`, `ed2d` reproduced (assumption) | Agreed. Mouse × trial position is a reasonable reading, and the text says the claims fail with mice as samples. |
| `fig2l`, `ed13` not reproduced | Agreed. Neither criterion has a partial outcome. |
| `fig3o` partial (assumption) | Agreed. By sign alone the adopted reading would meet the criterion (undershoot +1.2, overshoot −9.1). Requiring the interval to exclude zero is stricter than the claims file, but it is stated and reasonable. |
| `fig3p` partial (assumption) | Agreed, but the text leaves out a fact that matters (section 2, item 1). |
| `fig2p` reproduced (assumption) | Agreed on the criterion. The record rightly says that the second half of the statement, no dependence before movement, does not hold. |
| `ed5b`, `ed5c` reproduced (assumption) | Agreed. Shuffling within neurons is reasonable, and the failure with the pooled shuffle is stated. |
| 13 blocked | Agreed. No recording has laser trials, omission blocks or training sessions (B3). |

**`fig3e` in detail (N58).**
- Three of the ten seed-by-reading counts miss the tolerance: 183 and 174 for (a), 174 for (b).
- With 50 and 150 ms pieces, reading (a) gives 138 and 186, both outside. Reading (b) gives 146 and 169, both inside.
- Constant-rate neurons alone give 100 and 75.
- The share is 20.1%, against 23.4% (158 of 676) in the paper.
- One random 100 ms piece per trial tests for an increase, not for a *sustained* one.

**Assumptions.** All 21 outcomes marked `assumed: true` state their assumption, and I find each reasonable. The least secure are `fig3e`, `ed7d` (nine recordings; single trials give p = 3e-17) and `fig2j` (one detection size of five). `fig2r` lists an "Assumption" on the apex size but is not marked `assumed`. This does not change its outcome.

**Claims file against the paper.** The numbers I spot-checked match the text, and I found no misreading that changes an outcome.

## 2. Sentences against the outputs

The numbers in the "Result" conclusions match the outputs. These sentences are unsupported or incomplete:

1. **P26 and the `fig3p` note: "The gap closes as in the paper."** This is incomplete and bears on the conclusion.
   - P25 shows the gap is already gone at the feedback: +10.76 before, **−0.02 [−7.14, +6.72] at 0**, −2.22 at +125 ms.
   - From 0 to +125 ms the gap changes by only −2.20 [−9.63, +5.47], and undershoots move by −2.96, not up.
   - The quoted rise of 5.6 and fall of 9.1 come from reading (b), the means before and after. The closing therefore cannot be credited to the feedback. The text should say so. The outcome stays partial.
2. **N11: "in four of the nine M2 recordings it is unchanged or lower."** N6 shows six: m74 (+0.61), m75 (−5.11), both m78 (−3.51, −5.79), m80 (−0.73) and m81 (−0.80).
3. **B7: "1000 tone times that are all NaN."** B6 prints 860 NaN tone times for each of the eight files.
4. **N57: "The intervals here last 0.15 to 0.4 s."** Those are the medians by recording (N51). Up to 24% of intervals are shorter than 0.1 s (N58).
5. **N59, `fig3e` conclusion.** It names only seed +4000 as outside the tolerance. Seed +2000 gives 183 for (a), further outside. The 50 and 150 ms variants are mentioned in the record without their counts.
6. **README run times.** It gives "about 31 minutes" for neurons and "about 21 minutes" for population. The notebooks print 39.6 (N66) and 26.8 (P48). Behavior prints 0.3 min, against "about one minute" (B59).
7. **Finding 10** (tone, sorter, zone and `opto_time_end` descriptions) names no cell, and no output prints these texts. In **finding 9**, the epoch "without an end" is not printed either.
8. **`ed15h` note.** It leaves out that control mice also differ in zone 1 (−0.161 mm, p = 0.00011, B59). This weakens any reading of the zone 2 effect as silencing. The claim stays blocked.

The Summary sections are otherwise supported.

**My round-1 reasons** are given in my own words for all 59 claims. The only additions are bracketed "(Marked …)" remarks. They cite round-1 cell numbers, which no longer match the notebooks. "B1" and "B2" there mean my problem list, not cells. A short note in the record would prevent confusion.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Genotype suffix | Resolved (B9, B10, B34). |
| 2. Unequal windows in `fig3e` | Resolved. The simulation confirms the bias: 676 and 559 of 862 constant-rate neurons are called increased (N58). |
| 3. The same bias in `ed5e` | Resolved. The shares are now 46.1% and 49.2% (N45). |
| 4. Readings not run | Resolved for `ed5b`, `ed5c` and `ed10` (N23, N37, P34). |
| 5. Tests over 1000 runs | Resolved. Sizes and intervals come first (P8, P24, P26). |
| 6. Circular decoding in `fig2i` | Resolved in the conclusion, note and summary. |
| 7. M2 clock | Mostly resolved (N9). The count in N11 is wrong. |
| 8. 39 s jump in m78_ses-240812 | Resolved (N11; z = 107.5 against 33.9). |
| 9. M2 unit count and contamination | Resolved as a disclosure (N10). |
| 10. Choice of PCs for the CCA | Resolved (P40). |
| 11. `ed8` and `ed10` confounds | Resolved (P30, P33, P35). |

**What remains that bears on a conclusion**
- `fig3p`: say that the gap has closed by the time of the feedback.
- `fig3e`: the match depends on the size and place of the 100 ms piece and on the seed. State the full spread in the conclusion.
- M2 clock: in five of nine recordings the artifact check rests on the passive tones alone, which were played after the task. The two halves agree within 0.5 ms, but that does not test for drift between task and passive listening. The record says these five rest on the passive tones, but not that drift is untested.
- `ed15h`: whether the eight 2024 laser sessions belong to the missing M2 recordings cannot be settled from the files.

## 4. Findings rated critical

Two findings are rated `critical`. Neither gives `versions` or `fixed_in`.

**Finding 1, spike clock (`finding-spike-clock`, N3): supported, and `critical` is right.**
- N3 shows it for m63_ses-231022. As deposited, firing around passive tones goes from 1728 to 1824 spikes/s. Read 975.949 s earlier, it goes from 812 to 6892. Entry and exit tones also show a rise.
- N3 covers one recording only. The claim for all 34 is shown in N6: offsets of 749.7 to 1156.8 s, and agreement within 0.5 ms in 21 recordings. The finding names that cell in its text.
- The M2 statement (four of nine confirmed, halves within 0.5 ms) is shown in N9, which the finding does not name. It should.
- The trials (1121 to 2064 s) fall inside the range of the spikes (0 to 2702 s), so nothing looks wrong and an analysis of the files as given fails silently.

**Finding 2, spike times 1.5 times too long in m54_ses-231030 (`finding-spike-scale`, N7): supported, and I would keep `critical`.**
- N7 shows the last spike at 4050.9 s in a raw recording of 2700.6 s, a ratio of 1.5. All other recordings lie at 0.9993 to 1.0.
- Divided by 1.5, firing follows the tones at one lag (−1020.62 s, z = 58.2). Undivided, the best lag has z = 14.4.
- The rating is less clear-cut than for finding 1, because comparing the spikes with the length of the raw voltage reveals the error. Nothing flags it, though, and an analysis of the spike times as given comes out wrong. The finding should say that this comparison is the only trace in the file.
