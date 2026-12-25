**Counts from the files.** The claims file has 44 claims, and the attempt record has an outcome for each: 11 reproduced, 10 partially reproduced, 15 not reproduced, 8 blocked. The README and Summary tables match the record row by row, and the notes match the notebook's conclusions word for word. Cell indices are those of this notebook, counted from 0.

## 1. Outcomes and assumptions

**I agree with all 44 stated outcomes.** This includes `fig3-extrapolated-threshold`, now tested and not reproduced (11.4 and 9.2 V/cm against 7 ± 0.7, cell 68). I found no misreading of the paper in the claims file that changes an outcome.

**The assumptions marked `assumed: true` are stated and reasonable.** They are:
- the 1-ms running mean for finding action potentials (APs)
- O3 (b), O4 (b) and O7 (b)
- stated volts taken as delivered
- the camera level left in F
- the centroid within 128 pixels
- the last long pause read as the vehicle change
- AP height over SD as the noise measure

Using the whole 16 × 16 frame departs from the claims file's best-supported O1 (a). It is now declared as a departure and is justified by cell 8.

**One flag is missing.** `fig4-full-charge-within-3us` should be `assumed: true`. Its criterion gives "partially reproduced" if reading (b), the mean of the elongated parallel group, holds. Cell 143 says (b) "cannot be tested". "Not reproduced" therefore rests on adopting reading (a). The note mentions (b), but the flag does not reflect it.

## 2. Sentences against the printed outputs

Nearly all the numbers match. These sentences are not supported, or say more than the outputs do:

1. **README:** "The notebook's summary lists each outcome that hangs on one choice." It does not. The table in cell 177 leaves out:
   - `figs1-effects-same-as-fluovolt`, which becomes reproduced under O4 (a), because `figs1-culminates` does (cells 84 and 90).
   - `figs1-noisier-than-fluovolt`, which is not reproduced under the criterion's own reading (b), the SD alone, in every row (cell 87).
   - `figs1-near-threshold-delayed-aps`, which fails with the Otsu outline and O3 (a), and with single frames (cell 78).
   - `figs2-ttx-abolishes-aps`, which is partial with the Otsu outline and with single frames (cell 104).
   - `figs2-depolarization-reversible`, which is reproduced with single frames, on 4 sessions (cell 101).

2. **Cell 176** prints `readings_agree True` for `figs1-noisier-than-fluovolt`. The code judges only reading (a), and reading (b) disagrees, as the claim's own deviations say.

3. **README:** "with it subtracted, the claims on Figures 6B and 6C would be reproduced". This holds only for the adopted ROI, scaling and regression.
   - With the level subtracted, 6B is reproduced in 1 of 4 readings (cell 151) and 6C in 3 of 24, which differ only in LOESS span (cell 154).
   - The 6B conclusion (cell 152) says this. The 6C conclusion (cell 155) does not. It also omits that 21 of 24 readings give "not reproduced" with or without the level.

4. **Cell 135 and the note of `fig4-pooled-time-constants`:** "standard errors two to three times the paper's". This is wrong for one of the four. Charging at the cathode pole has an SEM of 0.04 against the paper's 0.08, which is half (cell 134).

5. **README, "Checks that passed":** "The reference region of the strobe recordings does not react to the pulse."
   - The check is largely circular. `make_rois` selects the reference tiles because their RATIO, taken from the same images, is within 1% of the field's median.
   - The more independent check, during sine waves, shows a small reaction of −1.5 ± 0.6% per kV/cm (cell 119). The Summary gives it and the README does not.

6. **README, "Checks that failed":** "The files give no delivered amplitudes". This is too broad. The text of 001273 gives measured amplitudes, 25 V for 40 V and 62 V for 80 V (cell 16).

7. **Cell 15:** "All also say that the amplitude delivered was smaller". The excerpt printed for 001030 has no such statement, and 001271 and 001272 say only that it "may be smaller" (cell 16). The deviations of the 001272 claims repeat the stronger wording.

8. **Cell 138:** "The maximum change (p = 0.18) … do not differ". This is true for the 17 experiments. With all 22 sets dFmax also differs (p = 0.017, cell 137), which the conclusion does not say. The outcome is unaffected.

9. **Cell 147:** "the charging time constants differ by at most 1.4-fold". This is correct but selective. Discharging differs by up to 2.0-fold (1.13 against 0.56 us, cell 146), and the criterion also has a reading that uses discharging.

**Round-1 reasons.** The record states them faithfully, in my words or close condensations. The one disagreement, on `fig3-extrapolated-threshold`, is recorded as `agrees: false`. My wrong count of 16/18 is kept and corrected to 15/17, which cell 175 supports.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 stated volts | Resolved. The threshold claims are conditional on them, with the shares needed (cells 41, 50, 68, 160). |
| B2 extrapolated threshold | Resolved. |
| B3 camera level | Resolved in the analysis, since every reading is run both ways. The wording in item 3 above remains. |
| B4 tiny groups | Resolved by disclosure. |
| B5 fragile outcomes | Partly resolved. The table is incomplete (items 1 and 2). |
| B6 centroid and polarity | Resolved (10 to 13 of 13 for limits of 64 to 224 pixels, cell 129). |
| B7 whole frame | Resolved, declared as a departure. |
| B8 22 sets, 40 V only | Resolved. No Figure 4 outcome changes. |
| B9 cell C8 | Resolved. The images and measures are shown, and the block stands. |
| B10 bleaching correction | Resolved (11/14, 79%, cell 101). |
| B11 O4 fallback | Resolved (59 of 623 sessions; it decides one, cell 36). |
| B12 vehicle change | Resolved (4/6 under both variants, cell 110). |
| B13 fit limit, B14 labelling | Resolved. |
| Section C: original neuron names | Resolved. No outcome changes (cell 175). |
| Section C: reference region | Only partly resolved (item 5). |

**What remains that bears on a conclusion:**
- the missing rows in the fragile-outcomes table, and the `readings_agree` entry for `figs1-noisier-than-fluovolt`
- the 6C conclusion and the README line on 6B and 6C, which should say how few readings pass
- the `assumed` flag on `fig4-full-charge-within-3us`

None of these changes an outcome. The delivered field, the camera-level treatment and the identity of C7 and C8 cannot be settled from the files.

## 4. Findings rated `critical`

Two findings are rated `critical`. Neither gives `versions` or `fixed_in`, so there is no version claim to check.

**Finding 1 (001034 is a copy of 001032).**
- **Shown:** yes, in the cell it names (`finding-duplicate-dataset`, cell 10). All 178 of 178 recordings have identical pixel values, start times and stimuli, and only the subject names differ. Cell 4 shows the 14 subjects.
- **Not shown by that cell:** that the real part 3 is "not in the archive". The cell shows only that 001034 does not hold it.
- **Rating:** `critical` is right. Pooling the parts counts 14 neurons twice, and nothing in the files says so.

**Finding 2 (sessions filed under the wrong subject).**
- **Shown for 13_1 and 14_1:** yes, in the cell it names (`finding-neuron-labels`, cell 12).
  - The first 14_1 session (23:33) matches the nine later 13_1 sessions at 0.99.
  - It matches the earlier 13_1 sessions at 0.49 to 0.50 and the later 14_1 sessions at 0.47.
- **Weaker for 5_1:** the evidence is one correlation of 0.42, with no matching cell elsewhere and no image printed. The same cell gives 0.49 for 12_4 of 001035, whose label the notebook keeps "by its brightness and framing" (cell 11). The 5_1 part should be worded as probable, or its images shown.
- **001034 affected too:** this follows from cell 10, not cell 12.
- **Rating:** `critical` is right for 13_1 and 14_1, as data are filed under the wrong subject with nothing to show it. In this analysis the effect is small, since no outcome tested in cell 175 changes with the original names.

I would not raise any other finding to `critical`.
