## 1. Outcomes

The claims file has 40 claims and the attempt record has 40 outcomes: 13 reproduced, 18 partially reproduced and 9 not reproduced. 15 are marked `assumed: true`. Conclusion cells, Summary labels and record agree, and each conclusion text is identical to its record note. I did not have docs/protocol.md, so I take the quoted meaning of "partial" on trust.

**I agree with all 40 outcomes. One needs an assumption flag, and several are weak.**

| Claims | View |
|---|---|
| fig1b, fig2b, fig2d, fig3f, fig4j, fig6b | Agree, reproduced. fig2d holds only with the 30 s baseline (65 s: p 0.075, no value matches). fig3f is p 0.11 with mice as units. |
| fig1g-j | Agree, assumed. Exactly 9 of 12 values match. The notes omit one dependency (section 3, item 1). |
| fig1f, fig3cd, fig4a-e | Agree, assumed. These are claims of absence with little power (3 mice in fig1f, one complete mouse in fig3cd). |
| fig2i | Agree, assumed. The 1 s and 3 s dilation durations differ by 0.6 s. |
| figs1k | Agree, assumed. It compares two images of one field in one mouse. |
| fig4g-i | Agree, assumed. This is the reading the criterion names, but the exclusion leaves almost no dilation to compare. |
| **fig6c-e** | **Agree with "partial" by the letter only; it should be `assumed: true`.** The second match needs a whole-recording peak window, which the paper does not state. With the 60 s window at most 1 of 4 values matches in every reading, which would be not reproduced. |
| fig1k, fig2j, fig3b, fig3i, figs3h, fig5b-d, fig5h-j, fig6f-h, figs5i | Agree, partial. |
| fig2gh, figs2-cohort2 | Agree, partial, assumed. |
| figs1q, mild-dilation-size, figs4f-g | Agree, partial. The criteria define no partial outcome, and the record says so. This replaces my round-1 "not reproduced" for figs4f-g, because both ANOVAs now hold in 20 of 32 readings. |
| awake-vs-anesthetized | Agree, partial, assumed. |
| figs1p | Agree, partial, assumed, weak. This replaces my round-1 "not reproduced": the order holds within the puffs, but p is 0.09. |
| figs1n | Agree, partial, assumed. The test holds in every reading. The value matches occur only on the unfiltered trace. |
| fig3h, fig5e-g | Agree, not reproduced, assumed. fig3h reverses with the strict dilation definition, and fig5e-g becomes partial with the whole frame. |
| figs4z | Agree, not reproduced, assumed. The data do not settle the claim. |
| figs5a-d | Agree by the criterion, but this is weak evidence against the paper (section 3, item 4). |
| fig3k, fig4-values, fig4k, fig6j, fig6kl | Agree, not reproduced. |

**Assumptions.** The 15 flagged ones are stated and reasonable. The 20 Hz rate and the 36 s shock time are well supported. Seven unflagged outcomes also list an "ASSUMPTION" under deviations:
- fig1b holds under every ROI and Blood Offset, and fig6kl fails on the rate, which does not use the assumed duration definition. Neither needs the flag.
- For fig5b-d, figs4f-g, fig5h-j and fig6f-h, the tests were never printed for other ROIs (section 3, item 3).
- fig6c-e needs the flag, for its peak window.

**Claims file against the paper**
- **fig6c-e:** the criterion reads the recordings as 1 and 4, or all four. Table S1 says "#1 and 6". The attempt's substitution is right and disclosed.
- I found no other misreading in the passages I checked: SI Image Data Analysis, Tables S1 to S4, and the legends of Figures 1E, 6 and S5.

## 2. Statements the outputs do not support

**Contradicted, or true only for some readings**

1. **Cell 141 and the findings:** the rate is "two to six times the printed one in every group, and further away in the other units".
   - As a fraction per second, four of eight groups are closer to the paper than in percent per frame.
   - Awake wild type is 0.0138 against 0.05 (3.6 times off, against 5.5). The others are 0.2 s cohort 1, IP3R2+/+ and mild.
2. **Cell 57:** the 8% peak is "between the startle peaks of anesthetized and awake mice".
   - The 7.98% is a filtered peak. Filtered awake startle peaks are 5.2 to 7.6% (cell 65), all below it.
   - The sentence holds only for unfiltered peaks.
   - "Above the whisker peaks found here (3.7 to 6.4%)" also mixes a whole-recording window with a puff window. On the same window the whisker peaks are 4.7 to 6.7%, so that part survives.
3. **Cell 66:** the awake response is "shorter with it (9.6 against 24.7 s)".
   - This is true for three of the four corrected readings. The filtered first shock gives 40.6 against 24.7 s, which is longer.
4. **Cell 72:** "Within the mice the correlation is strong in two of three with the short filter (0.97) and weak in the third (0.29)."
   - The outcome rests on the 100-frame filter, where the per-mouse r values are 0.22, 0.28 and -0.52 (cell 71). The text omits them.
   - The pooled p of 0.032 is therefore not seen within mice.
5. **Cell 119:** "After the exclusion the mean AUC is not above zero in either genotype (-18 and -60)."
   - With the 30 s baseline the means are +41 and +30 (cell 118). The sentence needs "with the 65 s baseline".
6. **Cell 36:** the peak difference is "close to the SEMs (10.1 and 5.6 points)".
   - The difference is 14.5 points, larger than both.
   - The criterion asks for the SEMs of Table S1 (4.4 and 1.6), which are not used.
7. **Cell 11:** "the fitted curves follow the recordings".
   - In the whisker example the fit runs well below the trace for several hundred seconds, long after the puffs.
8. **README:** the notebook "takes about 45 minutes". Cell 142 prints 25.8 min.
9. **Record, fig2b response:** "at least 97% of pixels explained in all 272 copies". The minimum is 0.9656.
10. **Record, fig2b response:** in the 50 copies the rectangles' angles "fall on the bright pixels". The minimum overlap is 0.02, and 2 of 50 are not above 0.3 (cell 13).
11. **Record, figs4z deviation:** these mice "show no movement of their own that would confirm" the shock times.
    - The cell 68 figure shows fluorescence transients at several shock lines in the IP3R2-/- mice. That supports the times.

**Not shown by any printed output**

12. **Cell 63:** the order is lost "because one 0.5 min recording has a late maximum".
    - No per-mouse whole-recording values are printed. The mean 0.5 min trace itself stays raised for about 300 s (cell 62).
13. **Cell 54:** "p at most 0.0006". Cell 53 prints 0.00. The figure comes from round 1.
14. **Cell 45:** the stronger result "comes from two repairs". No output separates their effects.
15. **Cell 128:** the onset reading "catches the vasomotion that is under way when the light comes".
    - This is untested. The centred 20-frame mean and 100-frame median filters also carry the response back before the LED.
16. **Cell 51:** control peaks "show how much movement and light left after the pulse add". Neither contribution is measured for those peaks.
17. **Cell 78:** the image is "8-bit and compressed". This is not printed, though blocks are visible in the figure.

All other sentences in the conclusions, Summary, README and notes match the printed outputs or the figures. README outcomes match the record, with fig6c-e and fig6f-h sharing one row.

**My round-1 reasons.** The record states them faithfully. The wording is mine, shortened, with my table labels joined on. The three cases without an outcome from me (figs1n, figs4z) or with a disputed reason (the 20 arteriole claims) are described correctly. `agrees: true` refers to the round-1 outcomes, and the responses make later changes clear.

## 3. Round-1 points and what remains

| Point | Status |
|---|---|
| B1, test for fig3cd | Resolved. A corrected within-mouse F now runs with missing recordings. |
| B2, ROI and Blood Offset | Mostly resolved. Values are shown for all variants, tests only for some (item 3). |
| B3, across-recording correction | Resolved as far as the paper allows. It is stated and shown under an assumption. |
| B4, LED removal | Resolved. It is capped at the nominal length plus two frames, with raw traces shown. |
| B5, mixed filtering | Resolved. |
| B6, peak window | Resolved in the analysis. The dependence is not flagged for fig6c-e. |
| B7, startle claims | Resolved. Both are tested. |
| B8, "too large" | Resolved. All arteriole files are analysed, and the rectangles lie across vessels in the examples. |
| B9, duplicates | Resolved by vessel pattern, with all-files variants. |
| B10, leftover light | Quantified: median 1.86%, at most 11.8% of baseline in controls. |
| B11, direction of rise time | Resolved. |
| B12, false statements | Resolved. |
| B13, decay wording and recordings 1 and 6 | Resolved. |

**What remains and bears on a conclusion**

1. **fig1g-j, and the claims using its adopted reading.** The SI says the 20-frame filter was applied to anesthetized data "to enable differentiation", which suggests that peaks were read unfiltered.
   - Unfiltered peaks with decay (b) match 4 to 7 of 12 values, which would be partially reproduced.
   - The criterion allows either reading, so the outcome stands. The notes should name this dependency beside the decay reading.
2. **fig6c-e.** Mark it as assumed, and say that the 60 s window would give not reproduced.
3. **Tests under other ROIs.** Only value matches are printed for fig5b-d, figs4f-g, fig5h-j and fig6f-h, and no ROI variants at all for fig1f, fig3cd and fig4a-e. Since fig5e-g changes outcome with the ROI, the tests should be shown for these too.
4. **figs5a-d.** The outcome comes from an onset at or near the first frame. With the stricter onset, three of four groups meet all conditions (65 s baseline). The note says this; the README and Summary do not.
5. **figs1p.** The bleaching fit may contribute to the slow rise during the puffs. Per-mouse fits and traces would show how much of the ordering depends on it.
6. **figs5i.** The mean Pink Flamindo and GCaMP6f traces peak together within a few frames of the LED (cell 71). Crosstalk between channels or leftover light could produce such a correlation, and neither is discussed.

I did not re-run the notebook or download data.
