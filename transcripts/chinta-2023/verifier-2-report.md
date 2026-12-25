Verifier report, round 2: doi:10.1038/s41467-023-41755-z, DANDI:000301 version 0.230806.0034.

Cell numbers are 0-based positions in the notebook. I read the stored outputs, code, claims file and paper text. I did not re-run the notebook or open any data file.

Counted from the attempt record, there are 40 outcomes: 15 reproduced, 6 partially reproduced, 1 not reproduced and 18 blocked. The ids match the 40 claims. I found no place where the claims file misreads the paper.

## 1. Outcomes and assumptions

I agree with all 40 stated outcomes. I hold these with low confidence:

| Claim | Outcome | Why confidence is low |
|---|---|---|
| fig6d-accuracy-follows-contact-change | partially_reproduced | This follows five other thresholds and not the adopted one (2), where the order fails. The assumption is stated. See 2.2 for seeds. |
| fig5b-whisking-stable | reproduced (was not_reproduced) | The new scaling order matches the Methods and is what I asked for in B9. It gives p = 0.062 in window a. In window b, four of five scalings give p < 0.05 with classes K (cell 106). |
| figs2c-whisker-trimming | partially_reproduced | The criterion is met, but the fall in M38 is mostly explained by having fewer trials (see 2.1). |
| fig6a-chance-before-motion | reproduced | M42 is at the edge of the range, and more runs fall outside it than the notes say (see 2.3). |
| figs8d-whisker-map | reproduced | Under the contact index, both movements used go in the caudal direction (see 2.4). |
| fig2-single-whisker-sufficient, figs4e-gow-whisker-number, figs4f-low-whisker-number | reproduced, not_reproduced, partially_reproduced | Whisker counts cover only 1 to 4 tracked whiskers. figs4e and figs4f also change with the measure. |
| figs5c-angle-no-correlation | blocked | One mouse with p < 0.05 is enough for "not reproduced", and M52 has this under all four detectors (cell 91). Blocking is defensible, because onsets cannot be checked, but it is the closest call among the blocked claims. |

**Assumptions.** Nineteen outcomes carry `assumed: true`, and each states its assumptions.
- **Contact index (18 outcomes):** stated with its limits. It is reasonable as a working choice but not validated.
- **Movement types tested alone:** reasonable, but chosen partly because it approaches the paper's 67%. The record says so.
- **Others:** the start of trimming in M38, M42 as the example mouse, the largest GoW movement, scaling over the recording, and M41 by shank counts are all reasonable.
- **figs8d:** it also rests on the contact index, through its own assumption. The README and finding 14 say 18 outcomes rest on the index; 19 is more accurate.

**Different readings for one decoder.** fig6a-decoding-accuracy is judged with simultaneous trials, because the defaults fail its timing condition. fig6a-chance-before-motion is judged with the defaults. The notes give both results for each claim but do not point out the switch.

## 2. Sentences against outputs

The 31 "**Result:" conclusions match the attempt record's notes word for word, apart from the added author questions. The README table and the Summary table match the record. The numbers I checked agree with the outputs, except for the following.

1. **Cell 62 and figs2c notes:** "Fewer trials do not explain the fall, as intact trials cut to the number of trimmed ones still give 58.4%."
   - This is not supported for M38. Cell 61 prints 55.5% for M38 and 61.4% for M45 after the cut.
   - M38 falls from 74% to 51%, so the cut alone accounts for about 18 of its 23 points. The sentence holds for M45 (81% to 3%, against 61.4%).
   - The control was not run for the start at trial 234, where M38 falls to 30%.

2. **Cell 120 and fig6d notes:** "at 2 the order changes with the seed, so the outcome follows the five thresholds that agree."
   - This is incomplete. At threshold 7 the mean of the peaks holds the order in only 1 of 5 seeds, and at threshold 3 the window mean holds it in 2 of 5 (cell 119).
   - The peak of the mean curve does hold in 5 of 5 seeds at all five thresholds, and that reading supports the outcome.
   - Thresholds 0.5 and 1 give identical values for external selective neurons, so they are not independent support.

3. **Cell 113 and fig6a-chance notes:** "so one seed of five is outside."
   - This is true for the five seeds of cell 112. Cell 109 prints the same measure ("before") for five more default runs in M42: 37.53, 37.08, 37.38, 36.50 and 35.13.
   - Three of those are outside, so 4 of 10 default runs are outside. Their mean is 36.4%, still inside.
   - "Simultaneous trials (37.0%) ... just outside" also depends on the seed. In cell 109, four of five simultaneous runs are inside.

4. **Cell 126 and figs8d notes:** "Different whiskers drive different parts of the colliculus in M41."
   - The numbers are right. The text does not say that the caudal excursion and the return from rostral both move the surface caudally.
   - By cell 125, no rostrally directed movement gains a whisker. The paper's description, rostral and caudal movements gaining C3 and C1, is therefore not what was tested.
   - The notes disclose only that the rostral excursion gains none.

5. **Cells 10 and 62, finding 1, figs2c notes and `sc_touch.py`:** "a pause of 110 s follows."
   - Cell 61 prints 110 s from the start of trial 205 to the start of trial 206. That includes trial 205, so the pause is shorter.

6. **Cell 22 and finding 12:** "the position of the shanks ... cannot be read from the electrode table."
   - This is not shown. The table has an x column (cell 5), but it is neither loaded nor printed. Cell 23 prints y and z only.
   - "Files M26, M27 and M29 have 64 channels" is shown for M26 only. Cell 125 shows four shanks for M27 and M29, not their channel counts.

7. **Cell 0:** "It is also the only published version." No output shows this.

8. **README:** "It takes about 19 minutes." The stored cell timestamps span 17 minutes. This is trivial.

**My round-1 reasons.** The record states them faithfully for all 40 claims. "Same reason" is expanded correctly, and "low confidence" and "borderline" are kept. `agrees: false` for fig6d and `agrees: true` for fig5b are correct for the notebook I reviewed. The fig5b response explains the later change.

## 3. Round-1 points

**Resolved**
- **B1:** all 48 readings were run for the other two M38 trial selections, and none has both values within tolerance.
- **B2:** everything was recomputed at six thresholds.
- **B3:** window variants were added and the limit is stated.
- **B4:** the timing condition is now evaluated.
- **B6:** the reason for blocking was corrected.
- **B7:** the search now runs across trials.
- **B8:** speeds are shown by movement type.
- **B9:** frames are scaled first, and the outcome changed.
- **B10, B11 and B15:** the limits are disclosed, with some tests over mouse means added.
- **B12 to B14:** the code was corrected.
- **C1 to C6:** answered. The full file listing covers M41 and M50 only.

**Partly resolved**
- **B5 and C7:** the limits of the contact index are now stated, and curvature against angle is shown. The labels are still not validated.

**Not resolved**
- **C8:** the main figures and the Source Data file are still not in my materials.

**What remains that bears on a conclusion**
1. The contact labels are unvalidated, and 19 outcomes use them. The return from rostral in M42 is still labelled "no change" while the rate rises from 7.8 to 23.3 spikes/s (cell 6). This feeds fig2a and the fig6d groups.
2. The trial-count control undercuts the M38 half of figs2c. It should be reported per mouse and run for trial 234.
3. fig5b passes narrowly and depends on the window and the scaling.
4. The fig6d order depends on the threshold, the accuracy measure and the seed.
5. fig6a-chance should report all ten default runs.
6. figs8d should say that both gaining movements go caudally.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it.

The nearest is finding 1, the unmarked trimming in M38.
- Cell 11 shows no trials marked trimmed, video ending at trial 205, and the response falling from 3.0 to 0.5 spikes/s from trial 234.
- An analysis of all M38 trials would mix two conditions, which argues for `critical`.
- I keep `major`. The missing video for the last 51 trials is a visible sign, and that these trials were trimmed is inferred, not established.
- Cell 11 does not print the pause or the 156 units. Cell 61 does.

I would also keep the `minor` ratings for the wrong unit labels (findings 6 and 20). The one mislabelled trial in M45 is visible in the surface position series (cell 29).
