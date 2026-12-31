**Round 2 report, mishra-2022-01**

I read the printed outputs, `dens.py`, the README, both YAML files and the paper. I re-ran nothing. Cell indices count from 0.

## 1. Outcomes and assumptions

The claims file has 15 claims. The attempt record has 15 outcomes: 1 reproduced and 14 blocked. **I agree with all 15.**

| Claim | Outcome | Agree | Basis |
|---|---|---|---|
| trials-with-clicks | reproduced, `assumed: true` | yes | Reading (a) fails with 264 trials. Under O3(a), all 9880 choices of three participants give 237 to 255 trials and 37 participants, inside both tolerances (cell 18). |
| stimulus-variance-zero | blocked | yes | 84 of 235 observations. At face value it is partial in the main reading (3 of 4 and 17 of 30, cell 28). |
| ecg-main-effect-right-po-alpha | blocked | yes | 85 of 235 observations and 24 of 40 participants (cell 21). |
| fig4a, fig4b, fig4c, fig4d | blocked | yes | Same missing data. |
| fig4-coupling-stronger-with-familiarity | blocked | yes | Rests on four blocked claims. |
| arousal-right-pf-gamma-three-way | blocked | yes | Same missing data. |
| fig5-arousal-pattern-by-familiarity | blocked | yes | Rests on a blocked claim. |
| fig6-arousal-right-fc-lower-beta-by-familiarity | blocked | yes | Same missing data. |
| arousal-left-fc-alpha, arousal-left-po-lower-beta | blocked | yes | Same missing data. |
| arousal-left-po-no-familiarity-interaction, arousal-po-no-three-way | blocked | yes | Same missing data. The face-value results are stated beside the block. |

**The assumption.** Only trials-with-clicks has `assumed: true`.
- It takes "Three ECG recordings were deleted" to mean three participants. This is stated in the record, the README and cells 17 and 19.
- It is reasonable: there is one ECG recording per participant, and Methods 2.5.2 uses "segments" for the click parts.
- The conflict with "40 subjects" is disclosed.
- The outcome also needs artefact rejection to remove no more than 25 further trials. This is stated too. The "about 6 of 244" bound applies only to the author's amplitude stand-in on the signals present, not to the paper's manual rejection.

**Claims file.** I found no misreading that changes a criterion. The header's "set of 15 (Table A1)" repeats the paper's own inconsistency.

## 2. Text against outputs

The numbers I checked in the "Result:" conclusions, Summary, README and record notes match the outputs, except for the points below. None changes an outcome.

1. **"Any reading" is too broad for the ECG main effect.**
   - Cell 32: "the ECG coefficient is not significant under any reading (smallest p 0.509)". Cell 76: "No effect the paper reports is significant there under any reading."
   - These hold for the 16 combinations defined in cell 27. Cell 71 then runs O3(a) as the claims file states it. There the ECG effect has p < 0.05 in 21 of 253 sets (smallest 0.001), always positive, opposite to the paper.
   - The record's note gives both facts. Cells 32 and 76 should say "the 16 readings" and mention the opposite-sign result.

2. **"Paper's sign under every reading" has the same problem.**
   - fig4b (cell 38 and the record): the coefficient reaches +0.001 and +0.054 in the fuller O3 sets (cell 71).
   - Three-way interaction (cell 50 and the record): it falls to -0.651 with sub-mit123 and two others left out (cell 71).
   - For fig4c the statement holds in every set.
   - Likewise, the record's fig4d range "0.708 to 0.998 over all readings" covers only the 16. Cell 71 reaches 0.059.

3. **README: "If they were three segments, 261 trials would be left".** Cell 18 prints 261 for three *trials*. Three deleted click segments would leave 261 to 264, because a trial can have several clicks. The conclusion (outside tolerance) is unchanged.

4. **"In every snapshot" is loose.**
   - It appears in cells 0 and 76 and in the README, about 31 of 40 files.
   - Snapshots 1.0.0 to 1.0.3 have 38 recordings and lack sub-mit081, one of the incomplete ones (cells 9 and 10). There it is 30 of 38.
   - The record's wording, "in every snapshot that has them", is right.

5. **Cell 68: "so it depends on how channels are rejected".**
   - The earlier p = 0.042 is not printed in this notebook, as the cell says. It matches my round-1 report.
   - The OpenBLAS kernel was also fixed between versions, so the cause is not isolated. "Consistent with" would be safer. The same applies to the record's "With the corrected channel rejection…" responses.

6. **README: "The paper's preprocessing and models are run on what is left".** The preprocessing uses stand-ins for the manual rejection, blink rule and channel rejection. The notebook says so; the README should too.

7. **Not verifiable from the outputs.**
   - "three full runs on one machine gave the same output" (record).
   - The processor dependence (cell 76), which is marked "not run here".

**Round-1 reasons.** The record states them faithfully, condensed and close to my wording. The `agrees: false` on trials-with-clicks correctly reflects the earlier partially_reproduced. One omission: problem 10 drops my remark that one clip under two labels would alter the stimulus random effect. It has no bearing on an outcome.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Reading of the ECG deletions | Resolved: assumption, range and alternative are stated. |
| 2. Power threshold | Resolved: rule dropped, power shown as context. |
| 3. Significant result in an absence claim | Resolved: right PO theta is reported openly (cells 67 and 68). |
| 4. Stimulus variance in one reading only | Resolved: all 16 run (cell 28). |
| 5. Kurtosis rule | Resolved: `trimmed_z` trims as I described for `rejkurt.m`; 167 rejections against 23 (cell 24). |
| 6. O3 not in the stated form | Largely resolved: added in cell 71 for seven key tests, always including sub-mit123 or its flat segments. The wording in section 2, items 1 and 2, remains. |
| 7. ICA quality | Resolved as disclosure: instability is shown and stated (cells 24 and 25). The instability itself remains. |
| 8. Residuals and influence | Resolved (cells 71 to 73). |
| 9. Four participants without a shown clock | Resolved: none of the 27 tests is significant without them (cell 70). |
| 10. Stimulus labels | Resolved as far as the data allow (cells 7 and 15). |
| 11. 15 against 16 clips | Resolved: recorded as a paper inconsistency. |
| Section C | Clicks of the six unrated participants, power before and after cleaning, rejected electrodes and leave-one-out runs are now shown. |

**What remains that bears on a conclusion**
- **trials-with-clicks** rests on O3(a) and on limited artefact rejection. Only the authors can settle which recordings were deleted and how 40 subjects remain.
- **The 14 blocked claims** need the full `.fdt` files and the six missing ratings files.
- No other round-1 point bears on an outcome.

## 4. Critical findings

**No finding is rated `critical`.** I would not raise any of the 13 to `critical`:
- **Truncated signals (1), missing ratings (2), absent recordings (3) and absent described files (4):** `major` is right. The user would notice each.
- **Onset in samples (5), table mismatches (6), trial count (7), stimulus labels (12) and flat ECG in sub-mit123 (13):** `minor` is right. Each is evident from the values or easy to work around.
- **Findings 8 to 11** are questions for the authors and paper inconsistencies, and carry no severity.

One correction to a non-critical finding: finding 2 lists versions 1.0.0 to 1.0.6, but its cell (11) checks only 1.0.6. Cell 10 compares only files present in both snapshots, so neither output shows that the six ratings files are absent from the earlier ones.
