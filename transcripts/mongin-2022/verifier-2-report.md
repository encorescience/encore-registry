# Verifier report, round 2: mongin-2022-01

Cell numbers are those of the notebook supplied for this round. `docs/protocol.md` was not among the files.

## 1. Outcomes and assumptions

The claims file has 20 claims and the attempt record has 20 outcomes: 18 reproduced and 2 partially reproduced. **I agree with all 20.**

| Claim | Stated outcome | Agree | Deciding output |
|---|---|---|---|
| sex-table-link | reproduced | yes | Cell 20: 18 of 18 rows equal; 12 M, 6 F |
| table1-cohort | reproduced | yes | Cell 23: every median within tolerance under the code's reading |
| cleaning-fractions | partially reproduced | yes | Cell 26: 0.0211, 0.0231 and 0.650%; only step 1 is within tolerance |
| rr-count | reproduced | yes | Cell 29: 2726 |
| detrending-r2 | reproduced | yes | Cell 32: 0.975 (HR), 0.9165 (RR) |
| sdrr-points | reproduced | yes | Cell 37: 22 |
| table2-model1-best | reproduced | yes | Cell 40: model 1 lowest in both fits; 12 of 12 values within 10% |
| fig3-hr-aligns | reproduced | yes | Cell 43: the figure shows the three patterns |
| model1-pooled-coefficients | reproduced | yes | Cell 46: 1324.9 ms and 19.60 |
| table3-tau-vo2max | reproduced | yes | Cell 51: r = -0.598, p = 0.0087 (absolute VO2max) |
| table3-tau-map | reproduced | yes | Cell 54: r = -0.620, p = 0.0060 |
| table3-tau-pvt1 | reproduced | yes | Cell 57: r = -0.527, p = 0.0245 |
| table3-tau-pvt2 | reproduced | yes | Cell 60: r = -0.470, p = 0.0488 (code's windows only) |
| table3-tau-peakhr | reproduced | yes | Cell 63: r = -0.027, p = 0.9138 |
| table3-tau-hrr | reproduced | yes | Cell 66: r = 0.505, p = 0.0325 (code's windows only) |
| table3-b-no-linear | reproduced | yes | Cell 69: 0 of 6 significant |
| b-rank-correlation | partially reproduced | yes | Cell 72: all four positive with p < 0.05; PVT2 at 0.544 is below 0.576 |
| males-tau-correlations | reproduced, `assumed: true` | yes | Cell 76: holds in 4 of 32 combinations |
| fig4-sensitivity-order0 | reproduced | yes | Cell 80: 26 of 26 negative, 23 significant |
| s1fig-other-orders | reproduced | yes | Cell 82: order 2 has the fewest for every index |

**Assumptions**
- **males-tau-correlations** is the only outcome marked `assumed: true`. The assumption is that the analysis by sex covers tau with the four Methods indices.
  - It is stated in cell 77, the summary, the README and the record.
  - It is reasonable: the Methods do name those four indices ("namely VO 2 max, maximum aerobic power, power at ventilator thresholds").
  - The other reading and its opposite result are shown.
- **table3-tau-pvt2 and table3-tau-hrr** depend on leaving out recovery windows. I accept that they are not marked as assumed. The choice is in the authors' code, the criterion allows either reading, and the limit is stated wherever the result is summarised.

**Claims file:** I found no misreading of the paper that changes a test.

## 2. Sentences checked against the printed outputs

The numbers in the conclusions, summary, README and record notes match the outputs, apart from the points below. None changes an outcome.

**Not supported by the printed outputs**

1. **Cell 81:** "The published figure marks r of about -0.48 as p < 0.05, which needs all 18 participants, so its fits did not fail that way."
   - No cell prints this.
   - I calculate the critical |r| as 0.468 for n = 18 and 0.482 for n = 17. A value read by eye as "about -0.48" cannot separate the two.
   - The sentence should be removed or softened.

2. **Record, response on fig4-sensitivity-order0:** "Neither the bound nor the failures account for the offset from the figure".
   - Cell 80 prints only counts for the fits without the bound, not the r values that would show whether the offset remains.
   - The R run with failed fits dropped gives 22 significant sizes, which is the figure's own count. That does not rule failures out.
   - "The reason was not found", as cell 81 and the notes say, is the supported wording.

3. **Cells 35 and 81, and the notes on detrending-r2 and fig4-sensitivity-order0:** the results of running R outside the notebook.
   - These are the same smoothing in 18 of 18 participants, R2 within 0.00001, 931 of 2646 failed fits, and 22 significant.
   - They are openly labelled as run outside the notebook, but no output was supplied, so I cannot confirm them.
   - Cell 35's "so the rewriting does not explain the quartiles" rests entirely on that run.

**Wording that goes slightly too far**

4. **README:** "RR against the time column on every beat". Cell 3 checks 50896 of 50896 beats that have both values. The 1148 blank beats and each test's first beat could not be checked this way.

5. **Cell 5:** "No test is a copy of another". Cell 3 compares only the first 200 RR values of each test. That is good evidence, but the check should be described as it is.

6. **Finding on RR resolution, and cell 15:** "At high heart rate SDRR is about as large as this step."
   - Cell 12, which the finding names, does not print SDRR.
   - The statement is plausible: the cell 43 figure shows about 2 to 9 ms above 170 beats/min, and the fit plus its residual gives about 4 ms at 180.

7. **Finding on the VO2 shift:** "It changes ... no conclusion."
   - Cells 40, 46 and 51 show this for the three models, the pooled coefficients and the pooled tau correlations.
   - The correlations of b, the analysis by sex and Table 1 were not run on the authors' copy. An effect is unlikely, since r for VO2max moves only from -0.598 to -0.599.

8. **Record, fig4 deviation:** "376 of the 5292 fits of the whole sensitivity study". The 5292 include the author's variant with windows from the first beat. On the code's windows it is 184 of 2646 (cell 79).

9. **Cell 52 and the note on table3-tau-vo2max:** "no p is below 0.31" for VO2max per kg. This is true of the main run only. With blank beats dropped, cell 51 prints p = 0.1729, which is still not significant.

10. **Cell 41 and the note on table2-model1-best:** "by 296 or more". The printed value is 295.8.

**My round-1 reasons in the record**
- They are given in my own words, lightly joined and shortened, with the right outcomes and agreement for all 20 claims.
- Three omissions are worth noting:
  - **detrending-r2:** my remark that the near-exact match of Table 2, the pooled coefficients and Table 3 strongly supports the Python rewrite.
  - **cleaning-fractions:** the results of stopping after 2 or 3 passes. The record's own notes give them.
  - **fig4-sensitivity-order0:** the examples at sizes 5 and 99. The size 5 example is in the record's notes, and both are in cell 81.
- The description of what I reviewed is accurate. The record correctly warns that my round-1 cell numbers belong to the earlier notebook.

## 3. Round-1 points

| Round-1 problem | Status |
|---|---|
| 1. Absolute VO2max only; body weight | **Resolved.** Partial correlations are printed (cells 51, 54, 57, 60, 66) and the limit is in the summary, the README and a finding |
| 2. PVT2 and HRR need recovery windows left out; dependence on single participants | **Resolved.** Stated in cells 61, 67 and 84; the README gives the window limit |
| 3. Narrow reading for the analysis by sex | **Resolved.** Marked as assumed; 4 of 32 combinations, the lower male coefficients and 12/6 against 10/8 are all given |
| 4. Participant 17's 185 W step | **Resolved.** Cells 17, 23, 54 and 76 |
| 5. Step 3 mismatch in cleaning | **Disclosed, still unexplained** |
| 6. Use of the authors' copy | **Resolved.** Cell 10 is corrected and cell 51 adds the tau correlations |
| 7. Offset from Figure 4; fits at the bound | **Partly resolved.** The effect of the bound on the counts is shown; the offset is unexplained (see section 2, items 1 and 2) |
| 8. Unstated choice on counting breaths | **Resolved.** Cells 17 and 18: 40.86 either way |
| 9. No test of the doremi rewrite | **Largely resolved.** Cell 33 recovers 60 and 120 s as 60.10 and 120.28 s; the comparison with the R package is reported but not shown |
| 10. Tolerances in the claims file | **No action needed.** They belong to the claims file |

**What remains that bears on a conclusion**
- **No outcome is in doubt.**
- **Fitness or body size:** the data do not separate them. This limits what the tau correlations mean, and it is properly stated.
- **Analysis by sex:** this depends on a question only the authors can answer, namely which correlations it covered.
- **fig4-sensitivity-order0:** this passes with a small margin when fits at the bound are left out (20 significant, with 20 needed). This is stated.

## 4. Findings rated critical

**No finding is rated `critical`.** The record has 14 findings. Seven are about the data (2 major, 5 minor), and seven are about the paper and carry no severity.

I would not raise any to critical. The one that comes close is the **VO2 shift** (finding 2, rated major, cell 9).
- Cell 9 shows VO2 later by 2.99, 19.01, 5.02 and 10.01 s in participants 1, 2, 3 and 16, and identical VO2 values in the other 14.
- Signals on different clocks would normally be critical, and nothing in the dataset warns a user.
- However, the outputs show only that the two copies disagree, not that the deposited one is wrong. The effect shown is limited to model 3's fit.
- I would keep `major`, and raise it to `critical` if the authors confirm that the deposited alignment is the wrong one.

I agree with the other data ratings:
- **No sex column:** major, because it blocks the analysis by sex from the dataset alone.
- **Blank RR, VO2 unit, RR resolution, rest duration and RR gaps:** minor, because each is evident from the values or easy to work around.
