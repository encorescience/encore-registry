# Verifier report, round 3: Lakhani et al. 2024 on DANDI:001171

**Main result.** I agree with all 10 proposed outcomes. Each follows from this notebook's printed numbers, with the criterion in the claims file applied as written. Seven of the ten are not stable: the same sort with rounding noise gives another outcome. They should be published only with that caveat, which the notes already carry.

Cell numbers are 0-based.

| Claim | Recorded | Proposed | Agree | Reason |
|---|---|---|---|---|
| fig3e-ko-spontaneous-decrease-p16 | reproduced | not reproduced | **Yes** | Cell 68: 0.483 against 0.261 Hz, 33 and 13 units, p = 0.0587. The rate is lower in WD, but the criterion needs p < 0.05. This is a near miss: 8 of 20 variants and the noise run give reproduced, and 12 of the 13 WD units come from one mouse. |
| fig4c-responsive-vrc-low-velocities-p21 | reproduced | partially reproduced | **Yes** | Cell 93: interaction p = 0.0077, but Tukey is not significant at 65, 195 or 326 (p = 0.155, 0.094, 0.075), nor at the three fastest. Only one of the two conditions holds. The main effect reading (p = 0.14) would give not reproduced, but the claims file supports the interaction best. |
| table1-threshold-same-p16 | not reproduced | partially reproduced | **Yes** | Cell 99: reading (a) decides absence, p = 0.070 (t test 0.055). The WT mean is out of tolerance under both unit readings (176.7 and 294.5; the limit is 299.0). |
| table1-threshold-lower-ko-wd-p21 | not reproduced | reproduced | **Yes** | Cell 105, reading (b): 453.3 against 346.7, p = 0.033, both means within 10%. The claims file counts a match under either unit reading and supports Mann-Whitney best. The result depends on both choices: reading (a) gives p = 0.085, and the t test under (b) gives 0.060. |
| fig5d-wt-recruitment-p21 | not reproduced | partially reproduced | **Yes** | Cell 121: 9 of 51 against 15 of 41, z = 2.06, p = 0.040, WD higher. Both shares (17.6% and 36.6%) are out of tolerance. The WD units come from 3 mice. |
| fig5g-ko-responsive-vrc-increase-p21 | not reproduced | partially reproduced | **Yes** | Cell 130: main effect p = 0.075. Tukey is significant at 326 (p = 0.019, WD higher) and nowhere in the other direction. Only one of the two conditions holds. |
| fig5-ko-wd-weaker-low-velocities-p21 | partially reproduced | not reproduced | **Yes** | Cell 136, deciding reading (P21 WT WD, all units): −0.09, +0.47 and +1.25 Hz at the low velocities, none significant. KO WD is not lower at all three. |
| fig6a-fs-overall-vrc-ko-p16 | reproduced | not reproduced | **Yes** | Cell 143: KO is higher at 195, 326, 456 and 797, so it is not lower at all six. Only 8 WT units. |
| figs2c-ko-bw-vrc-same-p16 | partially reproduced | reproduced | **Yes** | Cell 183: main effect p = 0.95, and no velocity is significant (smallest p = 0.40). 11 of the 12 WD units come from one mouse, so this is weak evidence of no change. |
| figs2e-wt-bw-vrc-same-p21 | reproduced | partially reproduced | **Yes** | Cell 189: main effect p = 0.39, but Tukey is significant at 195 (p = 0.033, WD higher). |

## Do the numbers derive from the data?

- **Outcomes.** `stats_wd.py` computes them from the unit table, which comes from the sort in cell 23. The rule for each of the ten matches its criterion.
- **Recalculation.** From the printed means, s.e.m., F values, s.d. and counts, I recomputed:
  - the Tukey p values of the five velocity-curve claims judged on one comparison;
  - their ANOVA p values;
  - the proportion test;
  - the threshold t tests.

  All agree with the printed values within rounding. The Mann-Whitney tests and the four curve comparisons of cell 136 need the unit values, so I checked their code only.
- **Text.** The notes, reasons and conclusion cells for these ten now match the printed outputs. This settles N2 of round 2 for these claims.
- **What the reasons say about round 2.** All ten statements are correct.

## Was a choice made to reach the result?

I found no sign of it.

- **What changed.** The stated change since round 2 is the rounding-proof calculation in `wd._pca`. The five sort variants have the same names as before, and the unit total barely moved (785 to 786). I do not have the earlier `wd.py`, so I cannot compare the code line by line.
- **Direction.** Five proposals move towards the paper and five away from it.
- **Open readings.** The deciding ones are those the claims file calls best supported. The Tukey form was chosen on the paper's own curves (cell 31), not on this dataset.

## Stability

The new sort is one draw among equally valid ones. It is now repeatable, but not more correct.

| Claim | Round 2 notebook | This run | This run with noise |
|---|---|---|---|
| fig3e | reproduced | not | reproduced |
| fig4c | reproduced | partially | reproduced |
| table1-threshold-same-p16 | partially | partially | not |
| table1-threshold-lower-ko-wd-p21 | not | reproduced | reproduced |
| fig5d | not | partially | not |
| fig5g | not | partially | reproduced |
| fig5-ko-wd-weaker | not | not | not |
| fig6a | not | not | not |
| figs2c | reproduced | reproduced | partially |
| figs2e | reproduced | partially | reproduced |

- Only **fig5-ko-wd-weaker** and **fig6a** give the same outcome in all three.
- For **fig3e, fig4c, fig5d and figs2e**, this run is the odd one out. I still agree with these proposals, because the outcome must follow the run of record. A reader should not take them as settled.
- **table1-threshold-lower-ko-wd-p21** survives the noise, but 6 of 20 variants change it, including four of the five other sort settings.

## Points to correct

None of these changes an outcome.

1. **`measured` for table1-threshold-lower-ko-wd-p21.** The record gives reading (a), 439.7 and 311.4. The second is out of tolerance (limit 316.35), so it contradicts "reproduced". The outcome rests on reading (b), 453.3 and 346.7, which should be recorded or named.
2. **"The sort now gives the same units on every processor."** This is stated as fact in the ten reasons, the README and cells 0 and 194. Cell 25 tests one recording, 600 deflections, the main sort only, and one emulated older processor. The result there is exact, but the sentence should say what was tested.
3. **README run time.** It says about 55 minutes; cell 195 prints 62.3.

## Claims file

I compared the quotes and Table 1 values for these claims with the paper's text and found no misreading. The limits from rounds 1 and 2 still stand: the units are not the paper's, so "not reproduced" here does not show that a finding of the paper fails.
