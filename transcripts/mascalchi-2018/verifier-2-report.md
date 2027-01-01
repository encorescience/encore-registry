**Verifier report, round 2: mascalchi-2018**

I checked the printed outputs, figures, `sca2.py`, claims file, README, attempt record and paper text. I did not re-run anything. Cell numbers are indices in the present notebook, counted from 0.

## 1. Outcomes and assumptions

I agree with all 16 outcomes in the attempt record.

| Claim | Outcome | Agree | Basis |
|---|---|---|---|
| `baseline-bc-diffusivity-medians` | partially_reproduced | yes | 3/3 tests, 0/6 values (cell 22) |
| `baseline-bc-fa-median` | reproduced | yes | 0.192 and 0.142 (cell 25) |
| `baseline-bc-mo-median` | reproduced | yes | Corrected p 0.009, 0.002, 0.023 (cell 28) |
| `baseline-bc-diffusivity-peak-locations` | reproduced, assumed | yes, under M5 c | Main reading is partial in families a and c (cell 31) |
| `baseline-bc-fa-peak-location` | reproduced | yes | 0.152 and 0.121 (cell 34) |
| `baseline-bc-fa-peak-height` | reproduced | yes | 0.145 and 0.185 (cell 37) |
| `baseline-bc-diffusivity-mo-peak-heights` | partially_reproduced | yes | 4/4 tests, 2/8 values (cell 40) |
| `baseline-bc-mo-peak-location-same` | reproduced | yes | 0.917 in both groups (cell 43) |
| `baseline-cerebrum-no-difference` | reproduced | yes | 0/15 significant everywhere (cell 46) |
| `fig3b-mo-negative-values` | reproduced | yes | 12/12 bins (cell 49) |
| `followup-same-pattern` | reproduced | yes | 14/14 metrics (cell 52) |
| `rate-bc-md-median` | partially_reproduced, assumed | yes | Test holds in every deciding reading, values not both in tolerance (cell 55) |
| `rate-other-metrics-no-difference` | not_reproduced, assumed | yes | RD significant in every deciding reading and family (cell 60) |
| `srm-bc-md-median` | reproduced, assumed | yes, under M5 c | 1.17 and 1.25; main reading 1.34 and 1.43 (cell 63) |
| `rate-clinical-no-correlation` | blocked, data_missing | yes | No clinical columns (cell 13) |
| `srm-md-between-clinical-scales` | blocked, data_missing | yes | No clinical scores (cell 13) |

**Assumptions**
- **Voxels with no value left out (M5 c).** This is stated, marked post hoc and applied by one rule. It is reasonable, because the claims file reports Figure 3b as empty at 0 for MD and RD.
- **Unedited SynthSeg labels stand in for hand-edited ones.** This is stated and is the only practical substitute. It is weak for the longitudinal claims, and the record says so.

**Claims file.** I found no misreading of the paper's text or Table 1. I cannot check its reading of the figures.

## 2. Sentences the outputs do not support

**Bearing on a conclusion**

1. **The lowest CSF cut is left out of the account of the AD and RD rates.**
   - Summary (cell 70): "the extra changes of AD and RD mostly lose their significance".
   - README: "the extra differences in the rates of AD and RD mostly go".
   - Record, `rate-other-metrics-no-difference`: "Without CSF-like voxels RD is not significant in any family". This holds for the middle and highest cuts only, and the note does not say so. Cell 61 does say "middle cut".
   - At cut 0.25 (cell 56), RD stays significant in all three families under M5 a (0.024, 0.012, 0.037) and in a and b under M5 c (0.040, 0.019). AD stays significant in b.
   - So at the cut where the MD rate would be reproduced, this claim is still not reproduced under M5 a in every family. No conclusion says this.
   - "Not evidence against the paper" remains fair, because the masks are unedited. The supporting text must include this cut.

2. **The CSF variants are described as if they removed only CSF.**
   - Cell 23: "The excess therefore goes with CSF inside the automatic labels".
   - Cell 56 shows that the middle cut removes 38% of the patients' region against 10% of the controls', and the highest cut removes 49% against 17%. The cut is an intensity threshold on T1, so it may also remove atrophied or partial-volume tissue.
   - These shares appear in no conclusion. They matter because the middle cut is the one said to make the MD rate test fail.

**Not bearing on an outcome**

3. **Record, `baseline-bc-diffusivity-medians`:** "The outcome is the same under every reading and variant."
   - This is true of the two variants in cell 22. It is not shown for cut 0.75.
   - At that cut the printed medians (MD 0.802 / 1.013, AD 1.032 / 1.228, RD 0.702 / 0.920; cell 56) all appear to be in tolerance. RD in SCA2 sits exactly at the limit. That could make the claim reproduced.
   - The tests at this cut are not printed. The sentence should name the variants it covers.

4. **Record, verification text:** "the change not divided by the years gives the same tests."
   - This is true for MD and RD. It is false for AD under M5 c (cell 56): corrected p is 0.062 and 0.098 per year in families a and c, against 0.030 and 0.047 for the undivided change.
   - Cell 58 makes the statement for MD only, which is correct.

5. **Record, `baseline-cerebrum-no-difference`:** "The largest differences are small, for example an MD median of 0.858 in SCA2 and 0.829 in controls."
   - The MD median is not the largest difference. MD peak height is 0.106 against 0.129, about 17% lower (cell 46).

6. **Peak locations, cell 32 and the record.**
   - They describe M5 a as partial in families a and c. They do not mention that reading M2 (air noise) gives not_reproduced in family c, with 0/3 tests (cell 31).
   - It does not change the outcome under the M5 c rule, but it is the worst deciding result and should be stated.

7. **Record, `srm-bc-md-median`:** "the ends move by 0.05 or less over the five seeds".
   - This holds relative to the first seed. Across all five seeds the upper end in the main reading runs from 2.34 to 2.41, a spread of 0.07 (cell 63).

8. **Record, verification text:** "The reasons for four claims include shortened versions of points from the report's list of problems."
   - The reasons for the two blocked claims also include text from my archive check, so six reasons were extended, not four.

All other conclusion sentences, Summary bullets, README statements and notes agree with the outputs, apart from facts not printed there. Those facts are the 10 GB of memory, the Dice overlap with official SynthSeg and the dates of choices.

**My round-1 reasons.** They are stated in my words, with light condensing and merging that the record discloses. The meaning is unchanged. The old cell numbers and values are explained.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, M5 switch | Resolved. The rule comes before the tests, is called post hoc, and cell 66 shows both readings. |
| B2, masks drive the rates | Mostly resolved. Three cuts are printed and "not robust" is stated. Items 1 and 2 above remain. |
| B3, SRM is weak evidence | Resolved (cells 63, 64). |
| B4, visits differ | Resolved (cells 8, 57). The group difference in mean change survives removal of no-value voxels. |
| B5, exclusions for AD and RD | Resolved (cells 56, 61). |
| B6, intervals | Resolved as a finding. The effect on rates is tested, but see item 4. |
| B7, SynthSeg port not validated | Reported as done outside the notebook (Dice 0.985 to 0.990 on three scans). I cannot check it from my materials. |
| B8, p < 0.001 | Resolved in every claim cell that tests a difference and in the Summary. |
| B9, wide tolerances | Unchanged, correctly. |

My questions in section C on the patient with its peak at 0 (sub-SCA203), the outlines of all sessions and the timing of choices are answered. The timing rests on the author's word.

**What remains that bears on a conclusion**
- State the cut 0.25 result for RD and AD in the record, Summary and README.
- State the share of voxels each cut removes, and soften "CSF" to "CSF-like, possibly also tissue".
- The MD rate cannot be settled without the paper's edited masks. It would be reproduced, partial or not reproduced depending on the cut, and under M5 c it is 0.0001 from its tolerance limit. The record already says this.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it. The outputs show no duplicated, misfiled or mislabelled data: there are 100 distinct checksums, and the most similar pair of b0 images is one subject's two visits, at r = 0.835 (cell 6).

I also looked at the finding closest to that level, number 2 (the two visits are not equivalent). `major` is right, because the difference is visible in the signal values and headers. Two corrections are needed:
- **Evidence cell.** Its named cell (17) shows only the zeros and repetition times. The CSF signal ratio and the "24 of 25 subjects" are in cell 8, which should also be cited.
- **Not uniform by visit.** The zero share in the central block reaches 13.9% in at least one second-visit scan, and is as low as 0.1% in a first-visit scan (cell 17). The finding gives medians only and should say this.
