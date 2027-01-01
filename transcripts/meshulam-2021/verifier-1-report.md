## A. Outcomes

My outcomes for the 29 claims: 14 reproduced, 7 partially_reproduced, 8 not_reproduced, 0 blocked. Unless stated otherwise, exam claims use the students' question times moved by −10 TRs (B2), and lecture claims use the runs as deposited (B1).

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-exam-gains | reproduced | Cell 19: t = −12.65, median 53.1, s.d. 17.06, range 21.9–76.0, p = 1e-10, and all 20 students gain. The pretest zeros come from the paper, because the archive has no pretest file. |
| exam-response-length | reproduced | Cell 21: four pool and length combinations pass, for example students from 10 s after onset (30.95 s, s.d. 24.69). |
| expert-exam-scores | reproduced | Cell 23: median 85.4, s.d. (n) 14.16, range 68.75–100, 6 low answers. It would fail with n − 1 (16.35); see B4. |
| fig2b-alignment-map | not_reproduced | Cell 57: early auditory is below the map mean (0.086 against 0.106). Early auditory and posterior STG hold no top-10% voxels. This fails readings (a) and (b), with 20 or 19 students and with the warp. |
| table2-lectures-roi | partially_reproduced | Cell 25: 4 of 7 ROIs pass FDR and 2 of 7 r values are in tolerance. ACC, posterior STG and early visual miss (FDR p 0.063–0.076). |
| table2-lectures-amygdala | reproduced (borderline) | Cell 27: r = 0.43, FDR p = 0.054 under the claim's seed, 0.048–0.062 over five seeds. With the first 12 s cut it is clearly null (r = −0.03). See B3. |
| table2-lectures-hippocampus-highest | not_reproduced | Cell 29: early auditory is highest (0.66) and the hippocampus third (0.54). It is not first in any variant. |
| fig2d-lectures-searchlight | not_reproduced | Cell 59: no voxel survives FDR in any reading, seed or variant. The smallest FDR p is 0.075, with 10,000 shuffles and the warp. |
| supptable1-shorter-bins | partially_reproduced | Cell 31: all listed r values are positive and mean r falls (0.472, then 0.387 and 0.356). Only 2 of 5 and 2 of 3 marked ROIs are significant, and most r values are out of tolerance. |
| supptable1-temporal-isc | partially_reproduced | Cell 33: all 7 listed ROIs are significant, but only 5 of 7 r values are in tolerance. |
| suppfig1b-hippocampus-accumulation | reproduced (fragile) | Cell 35: the index is 5 at p < 0.05 in 4 of 5 seeds (10 in the other), and r grows from 0.39 to 0.54. With the first 12 s cut the index is 17, which would be not_reproduced. See B1. |
| suppfig1a-prediction-index-map | reproduced | Cell 61: the angular gyrus holds 70 early and 24 late voxels (20 students). All seeds and readings agree. |
| table3-recaps-roi | partially_reproduced | Cell 37: 7 of 8 ROIs are significant with five experts and 8 of 8 with four. Only 1–2 of 8 r values are in tolerance, and posterior STG is 0.57 against 0.25. |
| table3-exam-roi | partially_reproduced | Cell 39: 8 of 8 significant, 5 of 8 in tolerance. |
| fig3cd-class-expert-searchlight | reproduced | Cell 63: 75% of searchlights survive in the recaps and 89% in the exam. All default mode masks and the cortex outside them are covered, under both recap readings. |
| supptable2-exam-length-control | not_reproduced | Cell 41: all 8 are significant, but mean r falls (0.532 against 0.549). The criterion needs a rise even for a partial match. |
| table2-same-question-class | partially_reproduced | Cell 43: 3 of 4 significant. The hippocampus fails (r = 0.07, FDR p = 0.17). |
| same-question-class-visual | not_reproduced | Cell 45: r = 0.070, uncorrected p = 0.132. Only the warp variant passes (r = 0.106, p = 0.049). |
| table2-same-question-experts | partially_reproduced | Cell 47: 3 of 3 significant. Posterior STG is out of tolerance (0.232 against 0.17). |
| table2-exam-nonsignificant-rois | reproduced | Cell 53: 0 of 12 cells are significant under all five seeds, in readings (a) and (b). |
| fig4d-same-question-searchlight | reproduced | Cell 65: both maps have voxels in all four medial regions in every seed. The expert map is sparse (2.6% of searchlights; 1 voxel in the left ACC mask, 47 under reading (b)). |
| suppfig2ab-same-question-length-control | reproduced | Cell 67, residual reading (a): both maps keep anterior and posterior medial voxels, and the spatial r with the originals is 0.97. Reading (b) gives none. |
| table2-knowledge-class | reproduced | Cell 49, reading (b): 4 of 4 significant and 4 of 4 in tolerance under five seeds. Reading (a) alone is partial, and at −9 TRs neither reading reproduces. |
| table2-knowledge-experts-null | not_reproduced | Cell 51: angular gyrus, ACC, posterior STG and precuneus are significant when tested as the Methods write it. The code's variant is null in all ROIs. |
| suppfig3-knowledge-experts-searchlight-null | not_reproduced | Cell 73: 1160 voxels survive under the claim's seed, but one of five seeds gives 0. The code's variant gives none. |
| fig5c-knowledge-class-searchlight | reproduced | Cell 69: 5046 voxels under (a) and 4433 under (b), in both medial regions, matching the same-question map. |
| suppfig2c-knowledge-length-control | reproduced | Cell 71, residual reading (a): voxels survive in both medial regions under both templates, with spatial r 0.98. |
| fig6a-class-intersection | not_reproduced | Cell 75: the intersection is empty because the lecture map is empty. The other three maps share 2356–2970 voxels, in all three regions. |
| fig6b-same-question-intersection | reproduced | Cell 77: 575 voxels, in all three regions under both region readings. The fig6a intersection is empty, so the overlap with it is 0. |

No claim is treated as blocked. I queried the archive's API: the snapshot, README, changelog, participants table and timing file agree with what the notebook prints. The file list has no pretest scores and no recorded response length.

## B. Problems

1. **[affects a conclusion] The first 12 s of each video (cells 14, 24, 25, 35).**
   - The Methods and M3 omit the first 12 s. The README says only that fillers were trimmed.
   - The deposited runs total 196.8 min against 197 min of stimuli, which suggests the 12 s are still there. The notebook still makes "as deposited" the main result.
   - The cut flips suppfig1b (index 5 to 17). It also moves the amygdala from r = 0.43 to −0.03.
   - The cut was not run for fig2b, fig2d, suppfig1a, the recaps (table3-recaps-roi, fig3c) or fig6a. The searchlight outcomes are therefore untested under the reading closest to the Methods.

2. **[affects a conclusion] The −10 TR shift of the students' exam times (cells 9–11).**
   - This is the author's own correction and is not in the paper. Every positive exam claim fails without it. It is stated openly, and I judge it reasonable.
   - The run-length gap is 10 TRs, and the visual response peaks at +3 TRs in both groups only after the shift. All 19 students match the experts better at −10 than at 0. The archive's changelog also records an earlier temporal-offset fix, for the experts' recap runs.
   - The pattern match itself peaks at −9, not −10, and individual students range from −7 to −12.
   - Matching students to experts is not fully independent of the class-to-expert claims (table3-exam-roi, supptable2, fig3d). The run-length and visual evidence are.
   - The −9 variant was run for ROIs only. There it changes table2-knowledge-class.

3. **[affects a conclusion] Amygdala lecture test at the threshold (cells 25, 27).** The same data and test give FDR p = 0.037 in cell 25 and 0.054 in cell 27, differing only in seed. A parametric approximation from the printed r values gives about 0.048. With 1000 shuffles the outcome depends on the seed. The bins-without-Fisher and warp variants are below 0.05.

4. **[affects a conclusion] Criterion changed after testing (cell 22).**
   - The notebook says the expert s.d. criterion was changed from n − 1 to n after the claim was first tested. The claims file's `checks` list does not record this.
   - The arithmetic argument holds. I enumerated the possible score sets: 14.2 is reachable with n, while n − 1 gives 14.1 or 14.5 at the nearest.
   - The outcome depends on the change, so it should be disclosed in the claims file.

5. **[affects a conclusion] suppfig3 depends on the seed (cell 73).** Survivors are 1160, 1087, 1149, 1096 and 0. More shuffles were run for fig2d but not here.

6. **[does not affect a conclusion] Expert knowledge-structure nulls (cells 51, 73).** The claims file's reading of the Methods is faithful. The code's different comparison gives nulls in the ROIs and the map, as the paper reports. The two not_reproduced outcomes therefore concern the method as written, and any summary should say so.

7. **[does not affect a conclusion] Recap timing (cell 7).** Student s118 matches best at −4 TRs, and s105, s110 and s112 at ±1. Cell 8 nevertheless says the videos share a clock. No sensitivity run was made. The significance is strong, but individual r values could move.

8. **[does not affect a conclusion] Substitute preprocessing (`preproc.py`).**
   - It replaces FSL and AFNI with custom motion correction, mutual-information registration and a demons warp. This is stated and reasonable, but it was not compared with FSL on any run.
   - It could explain part of the r mismatches and the empty fig2d map.
   - The slice order follows the sidecars rather than the paper's FSL setting, also stated.

9. **[does not affect a conclusion] Averaging without Fisher's z (`knowledge_one`, reading (b)).** The other students' matrices are averaged raw, although M6 asks for Fisher's z, and this is not stated. In a simulation the effect on mean r was at most 0.002. The angular gyrus passes tolerance by about that much (0.155 against a bound of 0.153).

10. **[does not affect a conclusion] Warp variant incomplete (cells 63–77).** It was run for lecture maps and ROIs, not for recap or exam maps. The "with warp" rows of fig6a mix a warped lecture map with affine maps.

11. **[does not affect a conclusion] Lenient region rule (M9).** One surviving voxel counts as a region. The notebook reports counts and shares as required, and the expert map's anterior medial result is thin.

**Helper checks.** On synthetic data these matched brute-force versions to about 1e-7 or better:
- alignment-to-class
- FDR
- both residual functions
- the searchlight, including its mask-only option
- the first three knowledge-structure measures

The three permutation tests gave 4.6–5.4% false positives at p < 0.05. I found no train/test leakage and no hard-coded results; the typed-in paper values are used only for comparison.

## C. What I could not check

- **Whether the 12 s are still in the runs.** An onset-locked early visual and auditory time course for the first 15 TRs of each run would help. So would the lecture run lengths printed in the authors' notebooks, set against the deposited ones.
- **Searchlight and recap results with the 12 s cut.** Rerunning cells 37, 57, 59, 61, 63 and 75 with `drop=6` would settle them.
- **Stable borderline p values.** 10,000 or more shuffles for the lecture ROIs, the hippocampus index and suppfig3 would settle them.
- **Registration quality per participant.** The notebook gives only summary correlations (T1 to template 0.49–0.60; lowest session 0.73). Overlays for the worst cases, or one run compared with FSL, would help.
- **Exam maps at −9 TRs or with each student's own shift.** These were not run.
- **What the authors' code does.** The code repository was not among my materials. I took the notebook's and the claims file's statements about it on trust, including the 446 and 642 TR run lengths.
