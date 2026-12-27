# Verifier report, round 2: baratham-2022-01

The claims file has 38 claims and the attempt record has 38 outcomes, in the same order: 16 reproduced, 9 partially reproduced, 6 not reproduced and 7 blocked. I read the full notebook output, the helper, the README, the claims file and the record. I did not download the data or re-run anything. Cell numbers are 0-based.

## 1. Outcomes and assumptions

**I agree with all 38 outcomes.** The one I disagreed with in round 1, fig3ab-tmua-weights-smaller, is now partially reproduced, and cell 86 supports that (2 of 4 positions, all seeds and all tMuA readings).

Three outcomes need a qualification:

- **fig4f-peak-near-100hz.** "Partially reproduced" is not defined by the criterion. The record and cell 92 both say so, which is acceptable.
- **fig4g, both claims.** "Not reproduced" is right under the criterion's baseline. The explanation given for the mean-normalized claim is incomplete (section 3, item 1).
- **fig3ab-tmua-weights-smaller.** The outcome is right by the criterion, but the reversal along x may come from pooling recordings (section 3, item 2).

**Assumptions.** Ten outcomes carry `assumed: true`. Each states its assumption, and each assumption is reasonable.

| Claim | Assumption | View |
|---|---|---|
| fig1-hg-exceeds-5sd, fig4g-correlation-zscored | 0 dB is the "single amplitude" | Reasonable; the effect of -10 dB is stated |
| fig2g-boundaries-overlap, fig2h-bf-by-component, fig2i-bandwidth-decreases | Boundary, weight, tuning and tMuA readings | Reasonable; alternatives are run |
| fig2d-neighbours-differ | [Q-max] as best frequency | Reasonable; Eq. 6 with the adopted boundary gives 0 pairs, and this is stated |
| fig3c-lower-frequencies-spread | Tuned electrodes as regressors, one value per target | Reasonable, but the stated dependence is too narrow (section 2) |
| fig3ab-tmua-weights-smaller | Same model choices, 4 SD threshold | Reasonable; all 28 combinations are given |
| fig5c-experiment-magnitude-and-frequency, fig5c-curves-correspond | [Q-max], peak time per attenuation, 35 Hz run included | Reasonable; the paper's text places the Figure 4 input among the Figure 5 simulations |

The unmarked outcomes are correctly unmarked. Either no reading changes them, or the criterion accepts a match under one reading (fig2h-median-bf, bf-correlated-across-components, fig2i-median-bandwidth).

**Claims file.** I found no misquoted number and no new misreading. The two round-1 omissions remain: the 1.8 mm by 0.4 mm passage, and the code's baseline rule. The record explains why no question to a reader was added.

## 2. Sentences checked against the outputs

The numbers in the conclusions, Summary, README and notes match the outputs except for these.

**Not supported, or too broad**

1. **Cell 95:** "Taking the stored rows of R18_B12 and R32_B7 as well, as the code would, gives 0.902 and 0.921." The figures are right for 0 dB.
   - The code also selects amplitude 7, which is -10 dB (record finding 17).
   - Cell 94 prints the stored simulation baseline at -10 dB as 0.830 and 0.865, both outside tolerance.
   - The same gap affects these sentences:
     - Cell 141: "would be with the baseline that the paper's code uses"
     - README: "would be with the one that the paper's code uses"
     - Record notes for this claim: "as the code would have it"
2. **Cell 95:** "The difference from the paper most likely comes from the baseline, not from the data." This is an inference. Given item 1, the level matters as well.
3. **Cell 84:** "With all other electrodes as regressors and one value per target, the rank correlation along x is -0.10 or -0.20, which meets the criterion in both directions, so the outcome rests on the choice of regressors."
   - This is true for the adopted tMuA. With response a, cell 83 gives +0.20 and a failure for three tMuA readings (500–1100 Hz at 5 SD; 500–5000 Hz at 4 and 5 SD).
   - With tuned regressors and response b, four tMuA readings meet the criterion in both directions. The outcome therefore also rests on the response and the tMuA threshold.
   - The record's note has the same gap.
4. **Cell 68:** "scaling the boundary over all eight amplitudes gives 0.94 octaves or less". Cell 67 prints 1.01 for first-b under tuning reading a, with two tMuA readings. The record's note repeats the 0.94. The conclusion is unaffected.
5. **Cell 45:** the tMuA area "is centred on 6.6 to 10 kHz where it is softest, as the criterion asks, under every reading of tMuA". The criterion does hold under every reading, but the range does not. Cell 44 prints 4.3 to 13.5 kHz for 500–1100 Hz at 3 SD, and 7.6 to 15.6 kHz for 500–5000 Hz at 3 SD.
6. **Record, fig5c-curves-correspond:** "with the steepest rise the recordings lie below unity on the few electrodes that are left". This holds for [Q-max] only. With Eq. 6, steepest-b gives +0.30 and +0.29 (cell 110).
7. **README:** "15 fit the linear models". The model cell ends at 24.6 min and starts after 19.0 min, and everything after 19.0 min takes 13.0 min (cells 30, 74, 140). The 6.6 min spent on preprocessing variants is not mentioned.

**Minor wording**

- **Cell 32:** "(next cell)" for the raised 60 Hz baseline. That output is in the previous cell, 31.
- **Cell 108:** electrode numbers "fall off as the paper's do". At -50 dB, 226 of 258 (88%) remain, against 206 of 299 (69%).

**Round-1 reasons.** All 38 are recorded in my words. They are close to verbatim, with the lettered problems added in short paraphrase and marked. Two paraphrases lose a detail:

- (B1) says the stored baseline "passes for both claims". I wrote that z-scoring passes for 10–1100 Hz only. The same entry keeps the 0.826 that shows this.
- fig3c-dv-exceeds-ap does not carry my note that B2 affects x–y comparisons, although the response addresses it.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 simulation baseline | Resolved as raised; a new gap is item 1 below |
| B2 excluded neighbours as zero | Resolved. They are now missing values, with the old rule as a variant |
| B3 grid orientation | Resolved. The passage is quoted, used for R32_B7 and decides nothing |
| B4 median best frequency uninformative | Resolved in the conclusion, notes and README |
| B5 35 Hz file | Resolved. The offset prints as +0.0045 and is reported as on unity |
| B6 375 Hz chance level | Resolved. The conclusion rests on the 46 electrodes, against 8 at -70 dB |
| B7 stored baseline of the recordings | Resolved: 61.6% above 5 SD; fig4g values given |
| B8 tuning reading a conservative | Resolved. Shuffled trials give 4.1% (b) and 0.3% (a) |
| B9 tMuA readings partly crossed | Resolved for Figure 2 and for regressors by response. Tuning reading a in Figure 3 is run with the adopted tMuA only, which is enough |
| B10 60 Hz check | Resolved. The notch on R32_B7 removes the 47 Hz maximum |
| B11 dependent samples, duplicate channels | Resolved by a statement and a variant |
| B12 undescribed series | Resolved. Listed in cell 18 and recorded as a finding |

The controls I asked for in round 1 (5 SD chance level, bandwidth of shuffled areas, odd and even trials) were also added.

**What remains that bears on a conclusion** (all new in this round; none changes an outcome)

1. **fig4g-correlation-mean-normalized.** Say that the match with the code's baseline holds at 0 dB, and that at the code's own level (-10 dB) it gives 0.830 and 0.865, outside tolerance. The z-scored claim passes there (0.656 and 0.718), and the paper's order of the two holds.
2. **fig3ab-tmua-weights-smaller.** The larger tMuA weights along x may reflect the mix of recordings.
   - In R32_B7 high gamma is larger at all four positions. In the two R6 recordings both components are near 0 along x (at most 0.058). R18_B12 has no tMuA value along x (cell 86).
   - R32_B7 supplies 37 of 64 tMuA targets but 105 of 252 high gamma targets (cell 80, paired counts).
   - Cell 87 mentions R32_B7 but not this explanation.
3. **fig2i-median-bandwidth.** The pooled 1.40 octaves combines recordings at 0.97, 2.24, 1.54 and 1.99 (cell 67). Only one of the four is within tolerance. Neither the conclusion nor the notes say so.
4. **fig2d-neighbours-differ.** Cell 55 prints that only 15 of 107 electrodes in R32_B7, and 10 of 44 in R6_B16, keep the same best tone in both halves. The text omits this. The five repeatable pairs in R18_B12, where 47 of 55 electrodes repeat, are the firmer support and still meet the criterion.
5. **fig3c-lower-frequencies-spread.** Widen the stated dependence as in section 2, item 3.

## 4. Critical findings

**No finding is rated `critical`.** Of the 20 findings, 7 are major, 5 are minor and 8 have no severity. None gives `versions` or `fixed_in`.

**I would rate one otherwise: finding 4** (clock of `raw_stimulus` in R32_B7), now `major`.

- **Evidence:** its named output, cell 4, shows what it states. The slope is -11.69 ms per 1000 s, and the offset moves by 16.6 ms from the first to the last sampled tone.
- **Rating:** I would rate it `critical`. "Signals on different clocks" is one of the definition's own examples, the finding says nothing in the file mentions the drift, and an analysis aligned to that series would be wrong without warning.
- **Case for `major`:** the marks and the trials table are correct, and comparing them with the sound reveals the drift. If `major` is kept, the record should give that reason.

I would leave finding 5 (near-identical channels) at `major`. Cell 13 shows the duplication, but the outputs cannot tell shorted contacts from a channel-map error.
