# Verifier report, round 1: Gao et al. 2016, ds000213 snapshot 00002

The claims file holds 25 claims. My outcomes are all blocked: 10 data_missing and 15 metadata_insufficient. There was no attempt record or `docs/` folder in my materials.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| table1-bmi | blocked: data_missing | `participants.tsv` has only `participant_id`, `gender` and `group` (cell 7). I confirmed this through the API. |
| table1-npsf | blocked: data_missing | No questionnaire scores in any file. |
| table1-restrained-eating | blocked: data_missing | Same. |
| table1-appearance-comparison | blocked: data_missing | Same. |
| table1-no-other-differences | blocked: data_missing | No age, DEBQ or STAI-T scores, so none of the four variables can be tested. |
| stimuli-ratings | blocked: data_missing | The ratings by the 15 outside raters are not deposited. |
| wholebrain-perceptive-both-groups | blocked: metadata_insufficient | The events file does not match the images (cells 11, 13, 14), so fat and thin maps cannot be formed. The "not reproduced" counts in cell 20 are not evidence. Bodies against control can be examined only by inferring labels (B1). |
| wholebrain-affective-both-groups | blocked: metadata_insufficient | Same. |
| wholebrain-mpfc-by-group | blocked: metadata_insufficient | Needs separate fat and thin maps. |
| fig2-average-weight-thin-over-fat | blocked: metadata_insufficient | Needs fat and thin labels, which no file gives. |
| fig2-overweight-fat-over-thin | blocked: metadata_insufficient | Same. |
| roi-acc-group-effect | blocked: metadata_insufficient | The full criterion needs the direction in each condition. The main-effect F itself does not need fat and thin separated (B1). Cell 24 gives F = 7.98, p = 0.009 on the left and F = 3.67, p = 0.067 on the right, with O-W below A-W. |
| roi-eba-interaction | blocked: metadata_insufficient | The interaction is a group difference in fat minus thin, which cannot be computed. |
| roi-fba-interaction | blocked: metadata_insufficient | Same. |
| roi-right-ipl-interaction | blocked: metadata_insufficient | Same. |
| roi-dlpfc-interaction | blocked: metadata_insufficient | Same. |
| roi-left-amygdala-interaction | blocked: metadata_insufficient | Same. |
| roi-left-mpfc-interaction | blocked: metadata_insufficient | Same. |
| simple-average-weight-thin-over-fat | blocked: metadata_insufficient | Needs fat against thin. |
| simple-overweight-fat-over-thin | blocked: metadata_insufficient | Same. |
| overweight-amygdala-dlpfc-trend | blocked: metadata_insufficient | Same. The "partially reproduced" combinations in cell 22 use labels that do not fit the images. |
| table2-amygdala-mediation | blocked: data_missing | No NPS-F or BMI. Fat minus thin is also unavailable, so the reading with group in place of BMI cannot be run for step 1 either. |
| table2-dlpfc-no-mediation | blocked: data_missing | Same. |
| fig5-npsf-correlations | blocked: data_missing | No NPS-F. |
| no-other-npsf-correlations | blocked: data_missing | No NPS-F. |

**What I checked in the archive**
- Snapshots 00001 and 00002 are the only ones. Snapshot 00002 has 118 files.
- Each participant has only a T1 and a bold image. There are no per-participant events files.
- The other files are the top-level text files, the `mriqc` outputs and the datalad configuration.
- The README and CHANGES files mention no schedule problem, and no file holds phenotype data.

**Why I accept the timing mismatch**
- The 20 s cycle explains 0.882 of the shared EBA signal, against 0.300 for the events file and 0.255 for the paper's schedule (cell 13).
- It also holds across split halves (r = 0.91 and 0.89), and the plot in cell 15 shows it clearly.
- The 20 s cycle has 28 free amplitudes against 18, which favours it. In my simulation, smooth noise gave 28 blocks a mean share of about 0.52 and a 99th percentile of about 0.71. The observed 0.88 is above that.

**Extra support the notebook does not mention**
- Take the 28 cycles of cell 15 in order and set the last aside. The first 27 form nine consecutive triplets, and each contains exactly one weak cycle.
- By chance, with 9 weak cycles among 27, this has a probability of about 0.004.
- It fits 9 blocks per condition in counterbalanced triplets, and 27 × 20 s + 20 s = 560 s.
- The deposited run therefore looks like a different design from the 18-block one in the paper.
- The events file's order cannot be mapped onto it. Its control blocks are numbers 2, 4, 6, 9, 12 and 14, while the weak cycles are 2, 5, 9, 10, 15, 16, 20, 23 and 27.

## B. Problems

1. **[affects a conclusion] Cells 24 and 25: the ACC group effect is dismissed too broadly.**
   - Cell 25 says the claim "needs fat and thin apart". The main effect of group is computed on (Fat-Control + Thin-Control)/2 (`mixed_anova`). If the strong blocks are equal numbers of fat and thin, that is about strong minus weak.
   - Only the "in both conditions" direction needs the labels.
   - The labels come from EBA, so the ACC test is not circular in the way the EBA result is.
   - Cell 24 ran one combination only: nonlinear, processing (a), percent signal change, 10 mm radius. The criterion calls for every combination of radius and processing.
   - That one combination does not meet even the "partial" level, because the right ACC has p = 0.067.
   - This does not change my "blocked" outcome, since the labels are inferred. The stated reason should be narrowed and the other readings shown.

2. **[does not affect a conclusion] Cells 15 and 16: the design is under-described.** The notebook reports 18 strong and 10 weak cycles but misses the triplet structure, which is its best evidence for which blocks are controls and for a different design.

3. **[does not affect a conclusion] Cell 24: the final cycle at 548 s is modelled as a control block.** It is probably rest. "Weak" therefore mixes scrambled images with rest.

4. **[does not affect a conclusion] Cells 13 and 16: explained shares are compared without allowing for 28 against 18 free parameters.** The noise level is not stated. The period and start were also chosen on all participants before the split-half check. The effect is too large for either to matter.

5. **[does not affect a conclusion] Cell 16: "All 26 participants share one time course" is weak for two people.** sub-03 has r = 0.21, p = 0.034, and sub-19 has r = 0.19, p = 0.031, with no correction for 26 tests. A shared strong/weak pattern also does not show that the fat and thin order was the same for everyone. That is a further reason the labels cannot be recovered.

6. **[does not affect a conclusion] Cell 17: five participants exceed 1 mm or 1 degree, and the notebook does not discuss it.**
   - They are sub-03, sub-09, sub-16, sub-19 and sub-28. sub-09 reaches 2.83 mm and 3.25 degrees.
   - The paper says everyone over 1 mm was excluded. Either the motion estimate differs or the deposited sample is not the final one.
   - No analysis without them is shown, which would matter for any future test.

7. **[does not affect a conclusion] Cell 20: FDR is computed over voxels with signal in all 26 participants.** That is 63,564 of 69,765 voxels (nonlinear), while the module's docstring says "over the brain mask".

8. **[does not affect a conclusion] Cells 20 and 22: the "criterion gives" tables look like outcomes.** The text says they are not, and that caveat must stay with them wherever they are quoted.

9. **[does not affect a conclusion] Cell 9: the sidecar's task text is not mentioned.** `task-socialcomparison_bold.json` tells participants to compare with "the woman/man you see", while the paper used only female bodies. This is another sign that the deposited metadata may describe a different version of the task.

**Code checks that passed**
- On synthetic data, `mixed_anova` matched a sum-of-squares ANOVA, and `fit` recovered known betas under both processing readings.
- `realign` recovered known motion to within about 0.04 mm.
- `group_map` kept nothing on null data and kept an implanted cluster exactly.
- By reading, `simple_effect`, the Talairach conversion, the ROI centres, the S1 and S2 Table peaks and the grading rules match the claims file.
- Results derive from the loaded data, and the author's own choices are stated as assumptions and are reasonable. There is no training/test leakage beyond B4.

**Claims file:** I found no misreading of the paper that changes a test.

## C. What I could not check

- **The timing result from the images themselves.** I did not download any images. Saving the 280-value shared EBA course and each participant's course as text would allow an independent refit.
- **Whether each participant has the same weak cycles.** A table of the 28 amplitudes per participant would show this.
- **The ACC group effect under the other readings.** Strong-minus-weak group F and p for both ACC spheres is needed under every combination of radius, processing, normalisation and scaling, with and without the last cycle and the five high-motion participants.
- **Bodies against control under the affective and MPFC criteria for the other readings.** Cell 24 shows one reading only.
- **Registration quality beyond one slice.** Cell 5 shows a single axial slice per participant. Slices through the amygdala and fusiform would help, since signal loss there is likely.
- **`register` and `normalise` end to end.** I read them but did not run them on images.
- **The author's outcomes against the attempt record.** The record was not in my materials. The status table in cell 0 agrees with my outcomes on all 25 claims.
