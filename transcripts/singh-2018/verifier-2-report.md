## 1. Outcomes and assumptions

The claims file has 55 claims and the attempt record has 55 outcomes: 43 reproduced, 7 partially_reproduced, 5 not_reproduced and 0 blocked. They match cell 207, the Summary (cell 206) and the README table, claim by claim.

**I agree with all 55 outcomes.** For 54 of them this is the outcome I gave in round 1.

**fig4m-response-conflict-topography:** I now agree with not_reproduced.
- In round 1 I gave partially_reproduced, because my copy had more electrodes on the right.
- Cell 120 now prints five electrodes on each side, so only part 2 holds under the adopted reading.
- The outcome is very weak evidence against the paper:
  - CP1 decides it, at p=0.0495.
  - The other 7 readings give partially_reproduced.
  - Without control 895, all 8 readings give reproduced.
  - Leaving out any one of 13 of the 28 controls changes the outcome. The Result does not say this.

**Assumptions (`assumed: true`, 14 outcomes).** All are stated and usable. These need comment:

| Claim | Comment |
|---|---|
| fig9-single-theta-classification | The binomial range is justified and is disclosed as chosen after seeing the results. However, only 6 of 16 readings reproduce the claim even with that range, and 6 of 32 overall (cell 198). Neither the Result nor the notes say so, although fig9-combined gives its own count. |
| fig3j-cue-theta-lower-in-pd, and others resting on the blink rule | The VEOG rule is reasonable as the first rule named. The second reason given is too general (see 2b). |
| fig4gh-response-conflict-controls-only | The swap within participants is stated and is the right choice for a paired test. |
| fig4m, fig5g, fig6f, fig3m, figs2 | They rest on the reader's readings of words, and say so. |
| fig5c, fig6c, fig6e-theta, fig6g, no-correlation-updrs, fig9-combined | Stated and reasonable. |

No other outcome needs the flag. The readings of the unflagged outcomes agree with each other.

**Claims file against the paper:** I found no misreading that changes an outcome.

## 2. Sentences the outputs do not support

The conclusions and the record's notes agree with each other. Every sentence of the Results is in the notes.

**a. Wrong numbers or facts**

1. **Cell 166 and the fig7-off-condition-effects notes:** "For errors it is not found (F(1,54) = 3.11, p = 0.084, and at best 0.058)".
   - The lowest p is 0.0511, with the template rule and the script's order for 820 (cells 162 and 165). That covers 4 of the 16 readings.
   - 0.058 is the lowest p with the VEOG rule only.
   - By the header's rounding rule, 0.0511 would count as found. The code uses the criterion's "p < 0.05", so the outcome stands, but the text should say this.
2. **Finding 20 (VEOG):** "Only the two recordings of sub-006 are lower, at 163 uV."
   - Cell 17 prints a VEOG SD of 20 for sub-051.
   - Cell 11 measured only 10 s per recording, and the finding does not say so.
3. **Deviation repeated under the EEG claims:** "participants.tsv is assumed, the only session table that also gives the 14 patients ON first". Cell 1 says "the only one that gives the 14 patients ON first".
   - Cell 4 shows that PDDys_4BIDS.xlsx of ds003490 also gives 14, with 820 ON first.
   - It is the only such table within ds003509. The second table supports the choice and should be cited.
4. **Cell 206:** "827 no usable trial after an error ON medication". The deviations say the same.
   - Participant 827 also has no usable error trial ON. Cell 124 shows a fewest-kept count of 0, the error maps have n=26 (cell 133), and variant cell 4 says so in a comment.
   - Their error value is therefore filled in for fig5f (both claims), fig5c and the fig5ef ANOVA, and for the error contrast of fig8abc. They are left out of the maps of fig5d, fig5ef and fig5g.
   - None of these claims lists it as a deviation.
   - The variants without missing participants keep the fig5f and fig5c outcomes (cells 124 and 130).
5. **README:** "labels shifted by a trial do not separate them". Cell 15 prints "4 above 2" for shifted labels: sub-002 ses-01, sub-034, sub-036 and sub-040.
6. **README:** "about 40 minutes" and "about 30 minutes". The main notebook prints 17 min (cell 208). The variant prints 14 min for its recordings (variant cell 1).

**b. Claims that go beyond the outputs**

7. **Cells 1 and 23, and the blink deviation:** the VEOG rule's values are "nearer the authors' own per person", "mostly in controls".
   - In cell 22 the advantage is found in controls only.
   - In patients the two rules are equal within 0.002 in r and 0.01 dB, and the template rule is slightly nearer for cue and response ON.
8. **README:** "Three outcomes rest on less".
   - Cell 206 lists more: the chance level for fig9-single, the trial before for fig6g, the blink rule for fig3j, and p=0.048 and 0.0498 for fig5c and fig6c.
   - The README should name at least fig9-single and fig6g.
9. **figs2 notes:** "LASSO reaches a mean within 10% only under one of the five seeds." Cell 204 prints only how many variants pass per seed. It does not say which one fails under the other seeds.
10. **Finding 5:** "The EEG event files are not affected." No output shows this. The session concerned, 803 session 1 (sub-004 ses-01), is itself odd in cell 15: 3 blocks but 301 correct responses, where 3 blocks should give 240. Cell 16 names it as an exception without explaining it, and no finding covers it.
11. **Cell 206 and the fig4m response:** the "0.002 dB" difference between processors is not printed anywhere. The statements about the "first run" cannot be checked from my materials either.
12. **Cell 109:** "(largest p = 0.35)" should read "the largest cluster has p = 0.35". Other readings run from 0.27 to 0.57.

**c. Omissions worth adding**

- **fig2a-rest-alpha:** log-transformed power gives p=0.026 with PD higher (cell 62). It is not the paper's test, but it supports calling the result inconclusive.
- **Control 8070:** the resting recording has 2 eyes-closed markers where others have 30 (cell 8). This appears in no note, deviation or finding.
- **fig9-single:** error theta classifies 27% of patients correctly, which is below the binomial range. Only the mean of the two groups (38%) is at chance.

**Round-1 reasons:** all 55 are quoted in my own words, unchanged. The record rightly says that their cell numbers and last digits belong to the round-1 copy.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Header rule in `main_only` | Resolved (cells 130 and 152). |
| 2. Chance level | Resolved as a stated assumption. The count of 6 of 16 readings is still missing. |
| 3. Permutation scheme | Resolved (cell 1 and the deviations). |
| 4. Control 895 | Resolved. Outcomes without 895 are printed for fig4m and fig6f (cells 120 and 155). |
| 5. fig5ef and the cleaning set | Resolved. All readings and seeds are run, with matched samples. The epochs that are cleaned decide it, not the sample. |
| 6. Six participants without rest | Resolved. Resting alpha is now called inconclusive. |
| 7. Orientation of sensitivity | Resolved. Under (b), all three classifier claims keep their outcomes with the main seed. |
| 8. Reasons for `at most 6` and `pooled` | Resolved. |
| 9. Baseline over all cleaned epochs | Resolved. Alpha is not significant there (p=0.10) and the notes say so. |
| 10. Participant 820 | Resolved in cell 21. The "only session table" wording remains (2a, item 3). |
| 11. Participants left out of maps | Accepted as disclosed. The error-trial gap for 827 remains (2a, item 4). |
| 12. 10-fold | Resolved. |
| 13. Para-median leads | Resolved (cells 92 and 93). |
| Could not check: blink components, `pop_rejchan`, 824's channels, reaction times | Resolved (cells 17, 18 and 55). |
| Could not check: event timing | Still open for the 15 recordings named, and disclosed. |

**What remains that bears on a conclusion**
- State in fig9-single that only 6 of 16 readings reproduce it with the adopted chance range.
- Correct "at best 0.058" in fig7-off-condition-effects.
- Add the filled-in or missing error value of 827 to the Figure 5 claims and the fig8abc claims.
- Correct the reason given for the blink rule, which decides fig3j-cue-theta-lower-in-pd.

None of these changes an outcome.

## 4. Critical findings

**No finding is rated `critical`.** Of the 20 findings, 5 are major, 6 are minor and 9 have no severity.

I would reconsider one rating:
- **Finding 5 (duplicate behaviour files, major; cell 9).** The output shows that 803_B4 is byte-identical to 803_B1. That is one block deposited as two, with nothing in the files to say so, which fits the definition of `critical` for anyone using the BEH files.
- The effect is limited to one block of one person, and the EEG events are a separate source, so `major` is defensible. The record should give that reason.

The other major findings (1 to 4) are shown by the cells they name (5, 4, 7 and 8), and I would keep `major`. For finding 2, the sources in the dataset disagree openly, so the problem can be seen.

The findings that list versions 1.0.0 and 1.1.0 rest on the statement in cell 0 that the files are identical by checksum. No output prints that comparison.
