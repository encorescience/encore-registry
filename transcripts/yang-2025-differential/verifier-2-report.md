# Verification report, round 2: yang-2025-differential (ds005385 v1.0.3)

**Main result.** I agree with all 38 outcomes. However, the conclusions, Summary and record notes quote numbers from a different run than the one whose outputs are in the notebook. All 38 "**Result:" cells contain at least one number that the output above them does not print. Most differences are small, but several sentences are now wrong in substance. The text should be regenerated from these outputs.

## 1. Outcomes and assumptions

The claims file and the record both hold 38 claims, with matching ids. The record has 15 reproduced, 2 partially reproduced, 21 not reproduced and 0 blocked. Cell 145 prints the same outcomes.

**Agreement.** I agree with every outcome, including the one that changed since round 1:
- **fig3c-offset-older-change** is now not reproduced. Cell 91 gives frontal p = 0.20, middle 0.29 and occipital 1.00 by the rank-sum test.
- It was partial in round 1. All four paired readings reproduce it, and it is partial without ICA removal.

**Assumed outcomes.** Seven are marked `assumed: true`. Each states its assumption, and each assumption is reasonable.

| Claim | What changes the outcome (re-executed outputs) |
|---|---|
| table1-low-alpha-age | 2 of 24 readings (cell 31); dropping flagged participants (cell 149) |
| fig3a-low-alpha-no-age-difference | Limits of 90 and 120 s, dropping flagged participants (cell 149); six extra electrodes (cell 153) |
| fig3c-offset-younger-no-change | Discarding samples, p = 0.047 (cell 88); 30 s limit, p = 0.044 (cell 149) |
| fig3c-offset-older-change | Paired test; no ICA removal (cell 91) |
| fig4c-low-alpha-wpli-older-mixed | 4 of 16 readings; no ICA removal (cell 105) |
| fig4f-high-alpha-wpli-older-decrease | 3 of 16 readings (cell 111) |
| fig5a-low-alpha-efficiency-older-no-change | 5 of 16 readings (cell 133) |

No unmarked claim changes under any reading, participant set, or electrode check, or without ICA removal.

**discussion-exponent-older-steepen-less** is reproduced by the letter of its criterion only. The caveat is stated in cell 65, the Summary, the README and the notes.

**Claims file against the paper.** I found no misreading in the text. The criterion for the steepening claim did not foresee a negative task effect. That is a gap, and it is now disclosed.

## 2. Sentences the outputs do not support

The record's notes repeat the conclusions word for word (seven add a question for the authors), so each item below applies to both.

### Wrong in substance

| Cell | Sentence | Printed output |
|---|---|---|
| 50 | "The frontal region alone is significant under the adopted readings, as in Table 1" | Cell 49: the middle region is significant too (z = -1.98, p = 0.048) |
| 50 | "With pre and post exchanged it would be reproduced" | Partially reproduced (cells 49, 145) |
| 59 | "With pre and post exchanged it would be partially reproduced" | Reproduced (cells 58, 145) |
| 125 | "Eloc rises after the task (p = 0.04), the reverse of Table 2" | Cell 124: z = 1.88, p = 0.060, not significant |
| 125 | "With pre and post exchanged it would be partially reproduced" | Not reproduced (cells 124, 145) |
| 32 | "partially reproduced under 20, not reproduced under 4 of 24" | Cell 31: 22 and 2 |
| 32 | "The four readings that find no region significant … with the ratio or the fitted peaks" | Two readings, both with the ratio |
| 71 | "frontal +0.103 (p = 0.06)" | Cell 70: p = 0.049, a significant increase |
| 41 | "none significant (p 0.26 or more)" | Cell 40: occipital p = 0.24 |
| 83 | "frontal -0.001" | Cell 82: +0.001 |
| 106 | "2 higher"; "rests on two pairs of 2016"; "0 to 309 higher" | Cell 105: 3 pairs; paired 326; maximum 335 |
| 112 | "1 lower and 4 higher"; "5 lower and 0 higher, 3 lower and 1 higher, 1 lower and 0 higher" | Cell 111: 1 and 3; the three readings are 5/0, 5/1 and 3/1 |

### Numbers only, conclusion unaffected

| Cell | Text | Printed |
|---|---|---|
| 29 | z 8.73, 10.73, 8.30 | 8.84, 10.68, 8.32 |
| 35 | z -0.88, -1.60, -0.70 | -0.84, -1.50, -0.68 |
| 44 | occipital p = 0.34 | 0.40 |
| 53 | smallest p 0.31 | 0.44 |
| 62 | z -0.40, -2.72, -3.04 | -0.21, -2.42, -2.94 |
| 65 | p = 0.007, 0.002, 0.69 | 0.016, 0.0033, 0.84 |
| 68 | limits p = 0.062, 0.088, 0.10 | 0.067, 0.081, 0.11 (cell 149) |
| 89 | p = 0.04 and 0.046 | 0.047 and 0.044 |
| 92 | p = 0.15, 0.23; paired occipital 0.054 | 0.20, 0.29; 0.067 |
| 98 | younger middle p = 0.59 | 0.43 |
| 103 | paired 12 higher; maximum 23 | 14; 27 |
| 109 | paired 3 higher | 2 |
| 115 | 753 pairs; range 154 to 890 | 791; 170 to 926 |
| 118 | 1471 pairs; range from 291 | 1468; from 289 |
| 131 | p = 0.72; paired 0.19 and 0.04 | 0.63; 0.23 and 0.020 |
| 134 | p = 0.11; paired 1.1e-04 | 0.089; 5.6e-05 |

The remaining conclusions (cells 38, 47, 56, 74, 77, 80, 86, 95, 122, 128, 137, 140, 143) differ only in z, p or the last digit of a difference.

### Other notebook text

- **Cell 0:** "Random numbers. None are drawn … so there is no seed to vary." This may be true, but the text and the outputs show that results still vary between runs. The notebook should say so, because some p values cross 0.05.
- **Cell 16:** "the electrodes swing to its limits for about half a second." The plot in cell 15 shows about 0.1 s at the limit, with the disturbance lasting about half a second.
- **Cell 20:** "0.3 per recording against 4.3". Cell 19 prints 4.36.
- **Cell 148:** "the largest gradient, 0.063". Cell 147 prints 0.068.
- **Cell 150:** quotes p = 0.020 and 0.063; 0.031 against 0.062, 0.088 and 0.10; and 0.058 and 0.046. Cells 31, 67, 88 and 149 print 0.018 and 0.059; 0.033 against 0.067, 0.081 and 0.11; and 0.056 and 0.044. Its count of 35 stable outcomes of 38 is correct.

### Summary (cell 154)

- The "exchanged" column is wrong for table1-offset-task-frontal, table1-exponent-task and table2-high-alpha-efficiency, as above.
- "high-alpha efficiency only in part" is not supported. The exchanged outcome is not reproduced.
- "The z values are near the paper's for alpha power" holds for high alpha only. Low-alpha age z is -1.59, -2.37 and -1.59, against -2.57, -3.11 and -2.17.
- The outcome counts, the seven assumed marks, the correlations of 0.96 and -0.96, and the 9 against 3 interaction signs are correct.

### README

- All 38 table rows and the seven "(assumed)" marks are correct.
- "The age effects match the paper" is too broad. Low-alpha age is only partial, fig3a-low-alpha-no-age-difference is not reproduced, and high-alpha wPLI still differs by age after the task.
- "the task effects of the paper's Table 1 match in direction": 10 of 12 do (cell 145). The two that do not are high-alpha terms near zero.
- "It takes about 55 minutes" is not printed anywhere. Cell 2 prints 34 minutes for the reading and cleaning.

### Attempt record

- My round-1 reasons are given in my own words for all 38 claims. The only change moves "by the letter of the criterion" from my outcome column into the reason.
- The author's responses carry the same outdated numbers. The ones that matter:
  - "Four of 24 readings": two.
  - "Eloc now rises significantly after the task (p = 0.04)": it does not.
  - "two pairs of 2016": three.
  - fig4f "on 1 to 5 pairs": 4 to 6 significant pairs.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 steepening criterion | Resolved by disclosure |
| B2 fig4c assumed | Resolved; the pair count needs correcting |
| B3 threshold reading and citation | Resolved |
| B4 `late_ses1` | Resolved (cells 14, 15, 149) |
| B5 clean-data limit | Resolved (cell 149) |
| B6 ICLabel input, ICA sampling | Resolved (cells 18, 19). The every-sample check covers 7 participants |
| B7 fit quality | Resolved (cell 21) |
| B8 convergence | Resolved (cell 147) |
| B9 FCz left out | Resolved (cell 151) |
| B10 whose labels are exchanged | Resolved in wording |

**What remains that bears on a conclusion:**
1. The text and outputs come from different runs. No outcome changes, but the sentences listed first in section 2 do.
2. Run-to-run variation is not disclosed. It matters most for the claims near 0.05.
3. The true order of pre and post cannot be settled from the archive. This bears on every task claim and is stated.
4. The mixed model was not compared with glmmTMB. This is stated.

## 4. Critical findings

No finding is rated `critical`, and none is rated `major`. I would not raise any of them. The six with a severity are all `minor`, which is right: each is evident from the values or easy to work around.

Notes on the findings, by number in the list:
- **Finding 1 (task direction):** cell 145 shows the correlations. The electrode offsets it quotes (269, 1111 and 1129 uV) are in cell 8, which it does not name.
- **Finding 4 (events):** "about every 200 ms" is printed for one recording only (cell 12).
- **Findings 2 to 6 and 12 (versions):** they name versions 1.0.0 to 1.0.3, but the outputs show only 1.0.3. The extension rests on cell 0's statement that the data files are identical, which I confirmed in round 1.

## 5. Plots

I opened all 46 images. Every claim's cell has a plot, and none contradicts its printed numbers.

**Plots to improve:**
- **Cell 15, right:** the three recordings with a step above 200 uV away from a marked break are hidden behind the orange bars.
- **Cells 70, 73:** the signed-rank values stretch the axis, so the rank-sum points sit on the 0.05 line. Whether frontal p = 0.049 is significant cannot be read.
- **Cell 64:** it repeats the interaction plot of cell 61. The claim is about the change in each group, which is visible only by comparing the pre and post means.
- **Cells 67, 79, 88, 91, 127, 130, 139, 142:** the dashed 0.05 line runs through or against the legend text. This is cosmetic.
- **Cells 114, 117:** the "Bonferroni" label is printed over the points.

**Findings without a plot:** padding (cell 11), events (12), montage (13) and `late_ses1` (14). All are minor. A short trace of the end of one file would show the padding well; the others are clear as text.
