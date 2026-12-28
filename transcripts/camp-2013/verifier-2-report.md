**Verifier report, round 2: de Camp (2013), camp-2013**

The claims file has 27 claims. The attempt record has 27 outcomes: 6 reproduced, 11 partially reproduced, 8 not reproduced and 2 blocked. I did not open the recordings or the image archive.

**Main result.** I agree with all 27 outcomes. However, the conclusions and the record quote numbers from a different run than the notebook supplied. Several sentences are therefore not supported by the printed outputs (section 2). No outcome changes.

## 1. Outcomes and assumptions

| Claim | Agree | Basis in the printed output |
|---|---|---|
| fig3-dye-coupling | yes, blocked | No injection list and no image of the exception (cell 107). The reason `other` replaces my `data_missing`. The record cites a protocol rule I cannot see. |
| fig8-gaba-colocalization | yes, reproduced | 4 of 5 cases at limits 1.2 to 1.5, and 3 of 5 from 1.75 (cell 102). Fragile, see section 3. |
| fig5-multiple-units | yes, not reproduced | 1, 2, 1, 1, 1, 3, 1, total 10 against 23 (cell 16) |
| fig5-antisynchrony-every-recording | yes, partial | 6 of 7 under s1, 5 of 7 under s2 (cell 34) |
| table1-long-timescale-rho | yes, not reproduced | 5 of 32 (cell 28) |
| table1-short-timescale-rho | yes, not reproduced | 2 of 32 under s1, 1 of 32 under s2 (cell 31) |
| table1-short-antisynchrony-rule | yes, not reproduced | 16 antisynchronous, 13 synchronous, 16 negative (cell 37) |
| table1-antisynchrony-both-most-frequent | yes, partial | 10 pairs, next 7 (cell 40) |
| table1-opposite-signs | yes, not reproduced | 1 and 1 (cell 43) |
| table1-one-timescale-only | yes, partial | 1, 5, 1 (cell 46) |
| table1-synchrony-both-rare | yes, not reproduced | 5 (cell 49) |
| fig6-7-11-spikelet-amplitude | yes, partial | All units are below the single neuron; (a) and (b) both fail (cell 52) |
| fig11-single-neuron-one-unit | yes, reproduced | One unit; 50 other events from 24.8 to 58.5 s (cell 55) |
| fig6-no-odour-response | yes, reproduced | Cell 60; weak test for unit 2 |
| fig6-unit2-rate-increases | yes, partial | 2.5, 0.5, 2, 15.5, 31 Hz (cell 63) |
| fig7-units-respond-differently | yes, partial | 4 of 5 units (cell 66) |
| fig7-response-trends-over-trials | yes, reproduced, fragile | One of four readings (cell 69) |
| fig7c-unit3-suppression | yes, reproduced, fragile | 0.93 Hz against a limit of 1 Hz (cell 72) |
| fig7-phasic-tonic | yes, partial | Conditions 1 and 3 hold (cell 75) |
| fig7d-unit4-when-others-quiet | yes, partial | 8.8 against 24.0 Hz; 2 of 19 bins above (cell 78) |
| fig9-antagonistic-linalool | yes, not reproduced | Both units rise in all trials (cell 81) |
| fig9-other-odours | yes, not reproduced | Cell 84 |
| fig9-unit2-lower-baseline-higher-peak | yes, partial | Lower baseline, tied peak (cell 87) |
| fig10-unit2-multisensory | yes, partial | Odour and light rise; no sugar or touch trials by the markers (cell 90) |
| fig10-unit1-first-sugar-only | yes, partial | First trial has the most spikes; its label is LinOl (cell 93) |
| fig10-opposite-rate-trends | yes, reproduced | Reading (b), also with all 21 pulses (cell 96) |
| fig9-10-oscillatory-activity | yes, blocked | No measure in the paper |

**Assumptions.** Every outcome with `assumed: true` states its assumptions, and they are reasonable. They cover the threshold, k-means, the imposed number of units, the separation limit, s1, the windows, the 1.5 ratio and trust in the markers. The new rule for `fig7-response-trends-over-trials` is also reasonable: a unit with no positive mean response fails the reading.

**Claims file against the paper.** I found no misreading that changes an outcome.

## 2. Sentences the numbers do not support

**Cause.** The mismatches in the Table 1 conclusions come at least partly from n90122ri, whose sort differs between the two runs.

| n90122ri pair | s1 in the record's `measured` | s1 printed (cell 31) |
|---|---|---|
| u1u2 | 0.941 | 0.461 |
| u2u3 | 0.234 | 0.626 |
| u1u3 | 0.186 | 0.129 |

The `measured` long-timescale values for this recording also differ: 0.66, 0.12 and 0.0 against 0.68, 0.10 and 0.01.

**Conclusions, repeated in the record's notes:**

| Text cell | Quoted sentence | Printed |
|---|---|---|
| 29 | "25 have the printed sign" | 24 (cell 28) |
| 29 | "Half are negative (16 of 32...)" | 15 of 32 (cell 28) |
| 29 | "n90122ri u1u2 at 0.66" | 0.68 (cell 28) |
| 32 | "the variants of the sort give 0 to 5 under s1" | 0 to 4, apart from the Table 1 counts (cell 31) |
| 38 | "16 pairs are antisynchronous and 14 synchronous" | 16 and 13 (cell 37) |
| 38 | "six of the ten variants give a partial or full match" | Seven: all but mixture, 220 Hz n90127le and figure templates (cell 110) |
| 41 | "against 8 for the next" | 7 (cell 40) |
| 41 | "two lose the lead" | Three: mixture, Table 1 counts, and threshold x1.15 by a tie at 8 (cells 40, 110) |
| 47 | "seven of the ten variants of the sort match no count" | Five (cells 46, 110) |
| 82 | "+9.1 and +9.8 Hz under r1, +14.4 and +16.8 Hz under r2" | +9.00 and +9.88; +14.25 and +16.88 (cell 81) |
| 85 | "(-5.9 Hz)", "(+14.9 Hz)" | -6 and +15 (cell 84) |
| 88 | "11.4 against 14.8 Hz" | 11.28 against 14.89 (cell 87) |

**Other sentences in the record:**
- **`table1-short-antisynchrony-rule`, notes:** "(16 and 14 pairs under each)". All five seeds print 16 and 13.
- **Responses that report corrections:** "24 in the earlier text, is corrected to 25", "13 in the earlier text, is corrected to 14" and "7 in the earlier text, is corrected to 8". The supplied notebook prints 24, 13 and 7, so each correction moves away from its output.
- **`table1-one-timescale-only`, response:** "seven of the ten variants of the sort match no count". Five do.
- **`table1-short-antisynchrony-rule`, response:** "six of the ten variants". Seven do.
- **`table1-short-timescale-rho`, response:** "k-means now runs to full convergence so that the numbers hardly depend on the machine". The n90122ri values above contradict this. The `pct.py` docstring says the same.

**Overstated:**
- **Cell 25:** "The sort is near the author's in its total and its time course".
  - The implied total for n90122ri is 1893 against 1404 detected, 26% fewer. For n90122b and n90127le no total can be derived.
  - The RMS error against Figure 5 (cell 22) is about as large as the mean rate per unit, or larger, in n90122ri (3.0 against 1.0 Hz), n90127ri (5.0 against 4.6) and n80108 (4.7 against 4.5).
  - By my own calculation, constant rates would fit n80108 almost as well (4.9 against 4.7 Hz).
- **Finding 10:** "the units are largely ranges of spike height, with time courses close to Figure 5".
  - The same objection applies to the time courses.
  - In the figure of cell 24, the units of n90127ble and n90127le overlap widely in height.
- **Response on `fig7-units-respond-differently`:** "numbering without the seconds around the stimuli gives the same numbers". This is true for n90127ri. It is false for n90122ri, where the best order becomes (2, 1, 3) (cell 24). The sentence should name the recording.

**No unsupported sentence found:**
- All other "Result" conclusions, the Summary section and its table.
- The README, whose outcomes match the record. Its run time of "about two minutes" is not printed anywhere.

**My round-1 reasons.** They are given faithfully in my words, with cell references removed and some shortening. `agrees: false` for `fig10-unit1-first-sugar-only` is correct.

## 3. Round-1 points

**Resolved:**
- **B1:** one rule, the markers, now applies to both n90122b claims. The legend order and the label times are shown.
- **B2:** the separation measure is calibrated and its meaning stated.
- **B5:** the rule, all four readings and the scale check are printed.
- **B6, B7, B9, B10, B12, B13:** each is answered in the outputs or the text.
- **Section C requests:** the deleted channels, label times, numbering margins, tuned sort, drift, Figure 11C check, file list and mask control are all shown.

**Resolved by disclosure, with the limit remaining:**
- **B3:** the choice of main sort is now justified by 18 of 28 labelled spikes against 12. The dependence on the sort is stated.
- **B4:** the implied counts confirm that the units are not the paper's, most clearly in n80108.
- **B8:** the margins are shown. They are almost nil for n90122ri (3.01 against 3.06 Hz) and n80108 (4.69 against 4.70 Hz).

**Still bearing on a conclusion:**
1. **The text and the outputs come from different runs.** The sentences in section 2, the `measured` lists and the responses must be regenerated from the deposited run. The n90122ri sort should be made stable, or its instability stated.
2. **Colocalization (B11) is still fragile.**
   - n90122ri decides the count at 1.56 against 1.5.
   - The n80108 channel assignment rests on weak evidence: the dye JPEG correlates 0.59 with one channel and 0.56 with the other (cell 103). The conclusion does not say so.
   - The n80108 dye and GABA images look nearly alike (cell 104), so bleed-through is a real concern there. Without n80108 the count would be 3.
3. **Unit-level failures cannot be separated from sorting differences.** The notebook says this. Only the author's sort can settle it.
4. **The pulse-code argument for n90122b has a limit the text omits.** Code 1 is not reserved for sugar, touch and light: two hexanol trials of n90120ri also have code 1 (cell 3). The argument that sugar and touch never have code 2 still holds, but on five pulses in two recordings.

## 4. Critical findings

No finding in the attempt record is rated `critical`. Four are `major` or `minor` metadata errors, and none of the others is rated higher than `major`.

I would not raise any of them to `critical`:
- **Finding 2 (n90122b stimuli, `major`):** cell 8 shows what it states. The conflict is visible by comparing the markers with the paper's legend, and the files do not show which is wrong. `major` is right.
- **Finding 3 (voltage scale, `major`):** cell 9 shows it. Baselines of +124 and -297 mV are evident from the values, so it is not critical. `major` is defensible because the amplitude claim depends on it.

Cell 3 prints that version 4 has the same files as version 5, which supports the `versions` given. No finding states `fixed_in`.
