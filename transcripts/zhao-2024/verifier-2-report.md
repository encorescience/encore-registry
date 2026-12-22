**Counts from the claims file and the record:** 35 claims and 35 outcomes. These are 30 reproduced, 1 partially reproduced, 2 not reproduced and 2 blocked. Seven outcomes carry `assumed: true`. The README and Summary tables match the record.

## 1. Outcomes and assumptions

I agree with all 35 stated outcomes. "Reproduced" means the paper's statistics hold on the deposited figure values. The steps from recordings to those values remain untested, and the record says so.

| Outcome resting on an assumption | Stated? | Reasonable? |
|---|---|---|
| fig2-dwell-times (dwell = step/(1-p)) | yes | Yes. "Yielding" supports it, and the 5 s step comes from the data (cell 8). The failure is shown for reading (a) only, and the record says so. |
| fig3e-overlap-five-sessions (other four state 3 values stand) | yes, with the 6.1-point margin | Yes, but it cannot be checked. The example's own error, 8.9 points, exceeds the margin. |
| fig4g-gamma-gc-directions (Fig4G labels right) | yes | Yes, but the case is stated one-sidedly (section 3, item 1). |
| discussion-gc-md-vp-asymmetry (same) | yes | Same point. The result also comes from one animal, which is stated. |
| fig6bc-delta-sleep (active values pooled, paired) | yes | Yes. The pairs are not independent, which is stated. One active value per session also gives p ≤ 0.00082 in every area. |
| fig7f-coupling-strength (no sphericity correction) | yes | Yes. The corrected interaction, p = 0.055, is given. |
| discussion-coupling-strength-sleep-similar (one-way test within a state) | yes | Yes. It is the criterion's own choice, and the corrected p (0.0018) agrees. |

I found no other outcome that needs the flag. I found no misreading of the paper in the claims file that changes an outcome.

## 2. Sentences checked against the outputs

The numbers in the "Result" cells, the notes, the Summary and the README match the printed outputs. These sentences are not supported, or go too far:

1. **Finding 11:** "Only a paired test that pools DMN and exploration values, using each sleep value twice, gives it in every area."
   - This is false. In cell 99 the paired test on the mean of the two active states gives p = 0.00014, 2e-7, 5e-8 and 0.00082, all below 0.01.
   - Cell 100 says "the only one of the four", which is correct.
2. **Cell 38:** "No single step gives all three", and **finding 10:** "no single step gives all three."
   - This holds for the exact means but not within the printed spreads, which are the criterion's tolerance.
   - Scaling the means in cell 37, any step from about 5.85 to 5.94 s puts all three within tolerance. At 5.9 s they are 426, 43 and 68 s.
   - The outcome stands. The deposit shows 5 s, and no whole number of 0.5 s frames falls in that range.
   - The Summary (cell 132) says the dwell times "do not follow from the deposited transition matrices". It should add "at the 5 s step".
3. **Cell 7:** "The files agree with each other wherever two of them hold the same quantity."
   - The notebook contradicts this. Fig4F and Fig4G disagree on directions (cell 12), and Fig3E and Fig3A disagree on state 3 (92.69 against 83.81%, cell 15).
   - The Fig6D share is not among those in Fig6F (cell 18).
4. **Cell 7:** "No two sessions are duplicates", and the README's "duplicate sessions".
   - Only the Fig3F time shares were compared (cell 4). The Fig4, Fig6 and Fig7 rows were not.
5. **Cell 121 and the sleep-angle notes:** "The Circular Median test is conservative with 15 angles per group."
   - No output shows this. It comes from my round-1 simulation and should be attributed or computed.
   - The Fisher p (0.027) does not offset the point, since on these counts Fisher's test is no less conservative.
6. **Finding 5:** "No file or README entry gives a unit" and "which the README calls power".
   - The named cell (16) prints nothing on units.
   - Cell 5 shows that the README calls the Fig5C values "average gamma amplitude".
7. **Finding 7** names the cell `finding-gc-direction-labels` (cell 12).
   - That cell supports only the point about the Granger rows. The block of weak coupling rows is in cell 6.
8. **Finding 15:** "The legend of Fig. 6 and the Methods give the bimodality coefficient of 0.83".
   - Only the legend gives the value. The Methods name the test and the epochs.
   - The Summary's "is that of all epochs" holds only with the small-sample correction (0.834, against 0.858 without, cell 102).
9. **Cell 9:** "Every epoch in both files starts and ends on a multiple of 10 frames."
   - Cell 8 prints no end frames for Fig1G. This is trivial.

**My round-1 reasons.** They are in my own words, apart from two edits:
- In both Granger direction claims, "The argument for Fig4G is reasonable" drops my reasons without marking the cut.
- The `circ_cmtest` sentence is lightly reworded.

Neither edit changes the meaning. The record does not say that I marked problems 1 and 2 as affecting a conclusion.

## 3. Round-1 points

**Resolved**

| Point | Where |
|---|---|
| 1, unclassified time in Fig3E | margin and assumption stated, cells 15, 52, 53 |
| 2, Granger labels | assumption and reversed result stated, cells 12, 13, 78, 79, 84, 85 |
| 3, non-independent pairs | cells 99, 100 |
| 4, sphericity | cells 111, 112 |
| 5, dwell-time reading (b) | cells 37, 38 |
| 6, the 89.5% session and the pooled reading | cells 18, 105, 106 |
| 7, conditioning on V1 | cells 13, 78, 81, 87 and finding 17 |
| 8, animal order | cells 6, 7 |
| 9, frequency axis | cells 19, 20 |
| 10, trial HMM fit | cells 28, 29 |
| 11, differing p values | cells 55, 56, 69, 70 |
| Section C, README passages | cell 5 |
| Section C, check of the CircStat port | cells 117, 120, against scipy and not the toolbox itself |

**Remaining, bearing on a conclusion**

1. **fig4g-gamma-gc-directions and discussion-gc-md-vp-asymmetry.** Cell 13 lists two supports for the Fig4G labels and omits evidence against them.
   - The claims file says the printed Fig. 4f arrows for AC-VP and AC-MD point the way Fig4F's labels do.
   - Only finding 2 mentions this. It belongs in cell 13 and in both outcomes' deviations.
   - The outcomes can stay as they are.
2. **fig3e-overlap-five-sessions.** The unclassified share of the other four sessions is not deposited, so only the authors can settle it.
3. **fig2-dwell-times.** Reading (b) is untested for 14 sessions, so this too needs the authors.

The sentences in section 2 need correcting but change no outcome.

## 4. Critical findings

One finding is rated `critical`: **number 2**, the opposite Granger directions in the README for Fig4F and Fig4G.

- **Named cell:** `finding-gc-direction-labels` is cell 12, and it shows the core of the finding.
  - The six Fig4F averages equal the means of Fig4G rows 7 to 15 only with every direction reversed (largest gap 7e-18).
  - The value 0.0425 is AC>VP in Fig4F and VP>AC in Fig4G.
  - The column-order check is printed too: Fig4G's list follows it, and Fig4F's does only once reversed.
- **Not shown by the outputs:** the MVGC storage convention, which is cited from source code, and the printed Fig. 4f arrows, which come from the claims file. The README's two lists are printed in cell 5.
- **Versions:** the finding gives no `versions` or `fixed_in`, so there is nothing to check.
- **Rating:** I agree with `critical`.
  - One list has every direction reversed, and neither the README nor the files flag it. Anyone using that list as given gets every direction wrong.
  - The conflict appears only when the averages are recomputed from nine particular rows.
  - Which list is wrong is an inference, and the finding rightly says "likelier". If it is Fig4F's, the damage is limited to 12 averages. If it is Fig4G's, it reaches the per-session values and two outcomes.
