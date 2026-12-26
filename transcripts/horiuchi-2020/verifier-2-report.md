# Verifier report, round 2: horiuchi-2020-01

Cell numbers are 0-based indices in the round-2 notebook. The claims file and the attempt record both hold 18 claims: 8 reproduced, 5 partially reproduced, 1 not reproduced, 4 blocked.

## 1. Outcomes and assumptions

I agree with all 18 outcomes.

| Claim | Outcome | Agree | `assumed` flag and comment |
|---|---|---|---|
| fig1-sensor-specifications | partially_reproduced | yes | Not flagged. The criterion has no "partial" rule, so this grade is a judgment. Only the verification entry says so; cell 15 and the claim's notes should too. |
| suppfig1a-ph-sensitivity | not_reproduced | yes | Not flagged, fine. The limits (another recording, half the combinations) are stated. |
| suppfig1b-defective-pixels | blocked | yes | – |
| suppfig1c-ph-levels-distinct | partially_reproduced | yes | Stated and reasonable, but its last sentence is too strong (section 2, item 2). |
| suppfig1d-inter-pixel-variation | reproduced | yes | None needed. |
| suppfig2-insertion-depth | blocked | yes | – |
| suppfig3-histology-v1 | reproduced | yes, weak | Stated, with its basis. Reasonable. |
| fig2c-direction-specific-patterns | reproduced | yes, weak | Stated. The rule is weak, and the text says so. |
| fig2d-no-change-in-saline | reproduced | yes | Stated. The limit is lenient, and the text says so. |
| fig3-more-large-changes-in-brain | reproduced | yes | Stated and reasonable. |
| fig3a-direction-of-shift | partially_reproduced | yes | Stated. The less favorable readings are disclosed. |
| fig3b-no-shift-in-saline | reproduced | yes | Stated. It does not discriminate, and the text says so. |
| fig4-more-pixels-beyond-threshold | reproduced | yes | Stated and reasonable. |
| fig5a-significant-pixels-differ-by-direction | blocked | yes | – |
| fig5b-anova-brain-vs-saline | reproduced | yes | None needed. |
| fig5c-pooled-brain-vs-saline | partially_reproduced | yes | None needed. |
| suppfig4a-three-response-types | blocked | yes | – |
| suppfig4b-time-constants | partially_reproduced | yes, weak | Stated. The notes say that amplitudes of either sign would give "not reproduced". |

**Where the claims file misreads the paper or falls short (reported, not corrected)**
- **suppfig1d:** it says the ± at pH 4.01 "cannot be an SD or an SEM". Cell 23 shows that it is the SD over 12 sensors (0.0117). Two sensors, at 0.0407 and 0.0497, lie beyond the drawn axis. The outcome is unaffected.
- **suppfig4b:** this is an omission, not a misreading. The listed equations leave out a·exp(bt) + c·exp(dt), which the helper itself calls "MATLAB's two-term exponential model". The paper did its analysis in MATLAB.

## 2. Sentences the outputs do not support

**Bearing on how a conclusion reads**

1. **Cell 59 and the suppfig4b notes: the two plain exponentials.** Cell 59 says: "A sum of two plain exponentials fitted up to the peak gives 0.13 to 0.38 s, and slow constants of 4 to 15 s." The notes say the same.
   - Cell 56 prints the slow constants as **negative** (-8.52, -15.07, -5.59 and -4.14 s), which that cell defines as growth. The text drops the sign.
   - The same form fitted to the stimulus end gives T1 of 0.844, 2.157, 2.273 and 2.530 s. Three of these four are above 1 s. Neither text reports them.

2. **suppfig1c deviation.** It says: "Leaving out pixels that read high as well … would change the outcome to reproduced."
   - Cell 20 shows this only for cuts of 0.03 and 0.05 V.
   - The ranges still overlap with a two-sided cut of 0.1 V, and with the 2.89% furthest from the median left out.

3. **Cell 60 (Summary) and the Fig. 5c finding.** The Summary says: "The p < 0.001 of Fig. 5c appears only with directions as replicates." The finding says it "is not reached with … experiments and directions, as the values".
   - Cell 52 prints Welch p = 3e-06 for 72 against 24.
   - Both sentences hold only for Student's test and should say so. Cell 53 and the claim's notes are correct.
   - Welch on 72 against 24 is therefore a second possible origin of the printed p, beside the 8 against 8 test.

4. **Cell 59: the paper's equation.** It says: "So the paper probably fitted a form with a constant."
   - The outputs show only that this form is compatible with the printed values and the from-zero form is not.
   - The two-term exponential, fitted to the peak, also gives constants of the printed order. "May have" is what the outputs support.

**Minor**

5. **Cell 21:** "largest p 5.7e-12 or lower in every version". Cell 20 prints 9.54e-12 for the 0.1 V two-sided variant. The p < 0.001 conclusion is unaffected.

6. **Cells 28, 32, 38 and the fig2c and fig3 notes:** rows 25 to 110 are described as "without the aberrant end rows".
   - Cell 7 lists rows 27 and 29 as aberrant, and both are inside that range.
   - Rows 44 to 111 and 59 to 111 are clean and give the same 8 of 8.

7. **Aberrant-pixels finding:** "They decide the sign of the mean pH change for two directions (0 and 315 degrees)."
   - The cell it names (7) shows no signs; they are in cell 40.
   - Two directions is right for rows 25 to 110. In rows 44 to 111 and 59 to 111 the mean at 135 degrees changes sign too.

8. **Cell 12 and the suppfig4a notes:** "medians per mouse" and "one median trace per mouse".
   - No label in cell 3 says what statistic the per-mouse traces are.
   - The legend's median is taken over animals.

9. **Cell 24 and the suppfig1d deviation:** the SDs given "must leave out aberrant pixels". This is inferred from one sensor map that is not shown to be one of the 12. "Probably" would be right.

10. **fig3a deviation:** interval (b) "is widened by the same pixels". The interval comes from the saline map, whose aberrant rows are 1, 3 and 24 (cell 7). They do not include the mouse map's tip rows.

I checked all other sentences in the "Result" conclusions, the Summary, the README and the notes, and found none that the outputs contradict. The README's outcome table matches the attempt record.

**One caveat is missing outside the notebook.** Cell 59 notes that far more pixels pass in Supplementary Fig. 4a than independent noise would allow. The README, the Summary and the selection finding leave this out.
- By my calculation, the fitted noise model would pass about 0.8% of pixels if noise is independent between pixels and trials. The figure shows about 87%.
- The shape argument stands, but the caveat should go with it.

**My round-1 reasons in the attempt record.** They are stated faithfully, close to verbatim, for all 18 claims, with the relevant problem numbers merged in. The condensed suppfig4b entry leaves out two details: only 13 of 16 fits stay below 1 s with free signs, and a late time zero biases the fast constant downward. The first is in the claim's notes. I could not check the responses that cite `questions/horiuchi-2020.yaml` or the transcript path, as neither was supplied.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. fig5a counts | Resolved (cells 12 and 34) |
| 2. fig5c pooling | Resolved in cell 53 and the notes; the Summary and finding still need item 3 above |
| 3. Sensitivity limits | Resolved (cell 18) |
| 4. "Sub-second" result nearly empty | Resolved (cell 59) |
| 5. Time zero | Resolved (cell 57, zero shifted by one and two frames) |
| 6. Printed constants not excluded | Resolved (cell 57, residual ratios 1.00 to 1.15 with a constant) |
| 7. Selection effect | Resolved (cell 58 and a finding). I checked that the expected-trace formula is sound for Gaussian noise. |
| 8. Map correlations and end rows | Resolved (cell 32) |
| 9. Single saline map | Resolved (cell 38) |
| 10. Lenient 5% limit | Resolved (cell 35) |
| 11. Fig. 4 group effect | Resolved (cell 47) |
| 12. Histology | Resolved (cells 26 and 27) |
| 13. ± in the claims file | Handled: the notebook is right, and the claims file is unchanged pending a reader |
| 14. Supp. Fig. 4a against Fig. 5b | Resolved (cell 35 and a finding) |
| Unchecked: workbook offsets | Resolved (cell 3, headers and first values) |
| Unchecked: baseline subtraction | Resolved (cell 56, within 0.33e-4) |
| Unchecked: brain rows without the tip | Resolved (cell 40) |

**What remains and bears on a conclusion**
- **suppfig4b:** report the sign of the slow constants and the stimulus-end fits of the two-term exponential. The outcome stays partial, because the criterion does not list that equation.
- **suppfig1c:** limit the "would change the outcome" sentence to the 0.03 and 0.05 V cuts.
- **fig5c:** add "Student's" to the Summary and the finding.
- **fig1:** say that the partial grade is a judgment.

None of these changes an outcome.

**Optional, for histology:** the Methods describe a 1.0 mm microknife incision made before insertion. That is close to the 1.10 mm tract, and is another possible reason for the short length that the text does not mention.

## 4. Critical findings

No finding in the attempt record is rated `critical`, and I would not raise any to it. No finding gives `versions` or `fixed_in`.

The three `major` findings are the nearest candidates:

- **Finding 1, frame rate (cell 5):** the output shows 87 frames between the edges, 348 frames in all and 43.5 frames/s. The deposited values are not wrong; the rate is missing. `major` is right.
- **Finding 2, data not deposited (cell 11):** the output supports it. `major` is right.
- **Finding 3, "awake" in the title (cell 10):** the output shows the title and the absence of any mention of anesthesia. The label is wrong and only the paper reveals it, but no value is misfiled and no analysis here changes. `major` is defensible, and `critical` would be too high.
