## 1. Outcomes

The claims file has 41 claims. The attempt record gives 11 reproduced, 19 partially reproduced, 4 not reproduced and 7 blocked. Every outcome matches the notebooks' computed outcome and the Summary table, including the assumption marks.

**I agree with all 41 stated outcomes.** Some of them carry conditions:

| Claim | Comment |
|---|---|
| suppfig4-behaviour (now reproduced) | I agree, but only just. Late coverage is 69.7612% against a bound of 69.75% (cell 124). Full-length blocks are the better reading of "10-min block". All 8 readings with blocks of 9 min or more and positions as tracked reproduce it. The assumption is stated and reasonable. |
| fig2c-grid-score-drop | I agree under the adopted clock blocks. Changing only the block rule to `rec` gives not reproduced (largest p = 0.125, cell 32). See section 3, point 1. |
| spatial-modulation-in-lowest-grid-scores | I agree, but it is fragile. Two of five seeds give N. The `rec` blocks also give N (p = 0.20, cell 109), which the text does not name. |
| rate-and-grid-minimum-at-40-min | I agree, as an assumption. Reading "between T20 and T50" to include T50 is at least as natural, and would make all 16 readings reproduced. The record discloses the choice. |
| fig4c-directional-cells-less-affected | N rests on p = 0.0012 against 0.001. This is stated correctly. |
| suppfig7-grid-loss-by-rate-quartile | N depends on the threshold, as stated. It also depends on how T30-T160 is formed, which is not stated (section 2). |
| weak-theta-modulation-preserved | N depends on a measure chosen because it fits fig7c. This is stated, and using one measure for both claims is reasonable. |
| suppfig8-border-cells | Reproduced on weak evidence: 5 cells, and all five scores fell. This is stated. |
| fig8b-model-excitatory-drive | Partial with head direction, as the criterion words it. The movement result is given in full. Reasonable. |

**Assumptions.** Each `assumed: true` outcome states its assumption, and each choice is defensible. The weakest is the clock-block rule (section 3, point 1).

**Claims file against the paper.** Two points stand from round 1; neither changes an outcome.
- fig7c says 5-ms bins "resolve 125 Hz"; they reach 100 Hz.
- fig8b does not mention the Results' "direction of the animal's movement".

## 2. Sentences checked against the outputs

The numbers in the "**Result:" cells agree with the printed outputs. These sentences are not supported, or go too far:

1. **Cell 128:** "The drop is significant in every block under every variant."
   - Cell 127 tests only T20-T30 and the T30-T160 mean (`for q in ("T20", "late")`). The per-block tests were not run for any variant.
   - The Summary (cell 131) therefore also goes too far: "the LED decides whether fig2c-grid-score-drop is reproduced". So does finding 16: "so the outcome of the claim … depends on it".
   - What is shown is that LED 2 puts the three means within tolerance. The criterion also needs p < 0.001 in every block.

2. **Cell 36 and the notes of fig2c-above-chance-until-40:** "The block means follow Fig. 2c, so the failure comes from the percentiles."
   - With the paper's own 0.184 the claim still fails, because the T40-T50 mean is 0.208 and the first crossing is at T50 (cells 32 and 35). The block means contribute to the failure.
   - No output compares the means with Fig. 2c.

3. **Cell 92 and the notes of suppfig7:** "The outcome therefore depends on the threshold."
   - This is true but incomplete. With the recomputed threshold, taking T30-T160 as one stretch of data also gives partial (upper quartile 0.586, cell 91).

4. **Cell 24:** "In the other five the maps are weak."
   - This does not hold for 12099_230408 after infusion, where coherence is 0.42 at no shift and 0.45 at the best shift (cell 21).

5. **Cell 24:** "The first recording starts 4.0 to 20.0 min after zero, which fits the paper's 5 to 30 min."
   - Four sessions start before 5 min: 4.0, 4.3, 4.5 and 4.7 (cell 20). The fit is approximate.

6. **README:** "so every claim is run with both" thresholds. **Summary:** "Every claim that uses it is also run with 0.184."
   - hd-cell-rate-marginal-drop excludes grid cells by the recomputed threshold only (cell 94).
   - The comparison group in fig4c also uses only the recomputed threshold (cell 64).

7. **README:** "The model gives a grid pattern when the direction of movement drives it."
   - This holds only with four preferred directions. With the three the paper prints, movement gives 0.127 (model cell 7).

8. **README:** "the clock of every session"; cell 19 says the same.
   - Only the 31 sessions of the sample were checked (cell 21).

9. **Record, block-rule deviation repeated across claims:** the figure file "leaves out pieces under about 3 min".
   - Cell 23 prints spans of 4 to 20 min, most commonly 20. That does not show a 3-min rule, and it does not support 10-min clock blocks.

10. **Finding 11:** "Four claims on directional cells depend on it."
    - Seven claims list the vector-length threshold as a deviation. It also enters cell-sample and rate-drop-similar-across-groups.
    - Among the readings run, changing only this threshold alters the outcome of fig4c alone.

11. **Finding 15:** start times differ "by up to 4 s in most sessions".
    - In cell 20, 16 of 31 sessions show no difference, 12 differ by 2 to 4 s, and 3 by more.
    - The finding points to cell 15, but the start times are in cell 20.

12. **Cell 125 and the notes of suppfig4:** "The rule of 9 min or more was fixed before its result was seen."
    - No output can show this. It matters because the margin is 0.01 of a percentage point.

13. **Summary and README:** grid scores "return by 6 h or 24 h".
    - They return to the paper's value. They stay below the same cells' baseline (p = 4.2e-5, cell 41), which the result cell says and these do not.

**My round-1 reasons.** All 41 are recorded in my own words; the table reasons are verbatim. The Problem texts are shortened. The main omissions are the p. 314 passage supporting movement direction (Problem 1) and the note that three-direction movement used only three paths (Problem 13).

## 3. Round-1 points

**Resolved**
- **1:** the deciding heading is named and both results are given.
- **2:** block lengths and coverage growth are printed. Fragments were the cause.
- **3:** the choice of theta measure, and that 0 of 96 readings reproduce both claims, are stated.
- **4:** all 301 files and the figure file are surveyed.
- **5:** the threshold caveat is in place. The mismatch itself remains unexplained.
- **6:** the fig4c wording is corrected.
- **7:** the checksums are corrected; I hashed both supplied PDFs and they match.
- **8:** direction tests are added for fig2b, the dynamic pass rate and fig4d. None is needed for cell-sample.
- **9:** the 20-min baseline is stated as the attempt's own choice.
- **10:** the printed median is now used with the printed threshold.
- **11:** no sample lacks an LED, and LED 2 is run.
- **12:** kernel, overlap, smoothing constant and τ are varied.
- **Shuffle pool:** two cells with 100 spikes or fewer are removed.

**Partly resolved**
- **13:** I = 0 and another start pattern are added. I = 0, 1, 2 and 4 still use two paths, and the τ check uses one. This does not affect the outcome.
- **Time zero:** still an assumption, and stated as one.
- **Clock:** supported in 82 of 87 session phases, and unsettled in five.

**What remains that bears on a conclusion**
1. **Block rule.**
   - The paper describes 10-min trial blocks or 30-min blocks, and the claims file says a 30-min recording "is cut in three". Both favour cutting from each recording's own start.
   - The attempt uses that rule for suppfig4 but clock multiples elsewhere, so real 10-min trials are split.
   - Under `rec`, fig2c-grid-score-drop and the lowest-quartile claim both become not reproduced. The inconsistency should be justified, and both results should name this dependence.
   - The block that fails in fig2c, and its cell count, should be printed.
2. **LED 2.** The per-block tests are needed before saying that the LED decides fig2c.
3. **Grid threshold.** 0.416 against 0.184 is unexplained. It decides suppfig7 and shifts fig2b.
4. **suppfig4.** Its reproduced outcome has essentially no margin in the adopted reading.

## 4. Critical findings

One finding is rated `critical`: **number 2**, one neuron deposited as two (12048_080708_t5c1 and t6c8).

- **Does the named cell show it?** Yes. The finding names `finding-same-neuron-twice`, which is the tag of cell 11. That cell prints:
  - 61.1% of the smaller unit's baseline spikes within 0.5 ms of the other's, and 0.8% after a 50-ms shift;
  - both units marked GRID, with empty exclusion and comment fields;
  - no other pair above 30% among 581.
- **Limits.**
  - The output shows shared spikes, not identity. "Look like one neuron" is the right strength.
  - Only pairs within the 173-cell sample were checked, not all 301 files.
  - Pairs below 30% are not listed.
- **Is `critical` right?** Yes, by the definition given: one unit deposited as two, with nothing in the files marking it. The practical effect here looks small, as it concerns two of 135 grid cells. No output measures that effect, and the pair is also kept among the cross-correlation pairs.
- **Versions.** The finding gives no `versions` or `fixed_in`, so there is nothing to check.
