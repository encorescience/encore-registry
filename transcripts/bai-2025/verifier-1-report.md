## A. Outcomes

For the microstate claims I took the reading the paper best supports: filter before ICA, 61 electrodes, grand mean maps, 65 participants, no correction. I then required most of the five seeds to agree. All microstate outcomes rest on the notebook's automatic cleaning. All except `methods-explained-variance` also depend on class labels that `fig2a` does not support.

| Claim | Outcome | Reason |
|---|---|---|
| `table1-participants` | reproduced | All five values hold exactly: 71, 20.00, 47.89%, 5.05 and 7.51 (cell 17). |
| `fig1a-kss-increase` | reproduced | 4.67 and 6.70, t = -5.72, n = 33, the same as the paper. |
| `fig1b-rt-increase` | reproduced | 317.8 and 359.0 ms, t = -7.31, both means in tolerance. It holds in all three trial-file readings. Only 30 of 38 pairs exist. |
| `table1-rt-variability-increase` | reproduced | 57.9 and 80.3, t = -4.72, both in tolerance (n = 30). With no trial exclusion the values are 98 and 209, so the paper's numbers require lapses to be left out. |
| `table1-lapses-unchanged` | reproduced | p = 0.967 from the table and p = 0.573 from the trial files. |
| `fig1c-positive-affect-decrease` | reproduced | t = 2.49, p = 0.018 (BH 0.018 and 0.021). Means of 27.96 or 27.54 and 23.19 are in tolerance. Only 37 of 68 pairs are usable. |
| `fig1c-negative-affect-unchanged` | not_reproduced | NA rises, t = -2.97, p = 0.005, n = 37. This is weak evidence against the paper: 31 of 68 SD scores are overwritten, and a mean of 13.09 in those rows would restore the paper's value. Blocked (data_missing) would also be defensible. |
| `methods-data-quality-equal` | blocked (data_missing) | See the archive check below. |
| `methods-explained-variance` | not_reproduced | With names corrected, both parts fail under every reading run. Four classes give 61 to 66% (SC) and 61 to 67% (SD); the rise is 5.3 to 5.5 (SC) and 4.9 to 5.5 (SD), above the bounds of 4.73 and 4.62. With names as stored, the level part holds, which would be partial (problems 1 and 2). |
| `fig2a-canonical-topographies` | not_reproduced | SC maps match A, B, C, C and SD maps match C, B, C, D. A conflict appears in both conditions in all 15 clusterings (cell 34). |
| `fig2b-duration-b-decrease` | not_reproduced | t = 0.02, p = 0.98. No seed is significant in the paper's direction, and two are significant in the opposite direction. |
| `fig2b-duration-c-increase` | reproduced (fragile) | t = -2.56, p = 0.013, BH 0.026 and 0.038. It holds in 3 of 5 seeds and 18 of 48 readings, and in no seed with names as stored. |
| `fig2c-occurrence-c-increase` | not_reproduced | t = +1.45, the wrong direction. No grand-map reading or seed supports it. |
| `fig2c-occurrence-a-decrease` | not_reproduced | t = 1.85, p = 0.070. It holds in 2 of 5 seeds, but in 5 of 5 among the 51 participants whose names needed no correction. |
| `fig2c-occurrence-b-decrease` | reproduced | t = 4.27, p = 7e-5, which survives BH. It holds in 5 of 5 seeds and 36 of 48 readings, the most robust microstate change. |
| `occurrence-d-no-increase` | reproduced | t = 1.30, p = 0.20. It holds in 48 of 48 readings, but fails in 3 of 5 seeds with names as stored. |
| `results-coverage-a-decrease` | not_reproduced | t = 0.89, p = 0.38; 2 of 5 seeds. |
| `results-coverage-b-decrease` | reproduced (seed-dependent) | t = 3.89, p = 2e-4, which survives BH. It holds in 3 of 5 seeds; the other two reverse sign without reaching significance. |
| `results-coverage-c-increase` | not_reproduced | t = -1.82, p = 0.073; 0 of 5 seeds. It holds in half of the condition-map readings. |
| `fig3a-kss-occurrence-b` | not_reproduced | r = -0.02, p = 0.90, n = 29; 0 of 5 seeds. The CI (-0.39 to 0.34) only just excludes -0.40. |
| `fig3b-kss-occurrence-c-none` | reproduced | r = 0.24, p = 0.21; 5 of 5 seeds. |
| `fig3c-rt-duration-b` | not_reproduced | r = 0.00, p = 0.99, n = 28; 0 of 48 readings. The CI reaches ±0.37, so power is low. |
| `fig3d-rt-duration-c-none` | reproduced (weak) | r = -0.27, p = 0.16. Two of five seeds give p < 0.03. |
| `kss-only-occurrence-b` | reproduced (on absence only) | The smallest p among A, C and D is 0.21; 5 of 5 seeds. The positive half, `fig3a`, fails, so "only B" is not supported as a whole. |
| `mood-change-no-correlation` | partially_reproduced | The first seed gives no hit (smallest p = 0.064). Three of five seeds and 8 of 12 grand-map readings give a significant test that does not involve class B with PA. n = 36. On the first seed alone it would be reproduced. |
| `fig4a-pa-duration-b-sd` | not_reproduced | r = 0.10, p = 0.55, n = 36; 0 of 48 readings. The CI (-0.23 to 0.42) includes 0.38. |
| `fig4b-pa-duration-b-sc-none` | reproduced | r = -0.06, p = 0.61, n = 65; 48 of 48 readings. |
| `results-pa-coverage-b-sd` | not_reproduced | r = 0.18, p = 0.30, n = 36; 0 of 5 seeds. The CI includes 0.32. |
| `figs1-theta-cz-increase` | reproduced | SD is above SC at every frequency from 4 to 8 Hz (1.24 to 1.70 dB) and from 2 to 40 Hz, in all six readings. |
| `figs2-theta-increase` | reproduced | Over participants t = -6.97; over electrodes t = -32.96. The printed -26.23 is close only to the electrode reading, so the paper probably used electrodes as its pairs. |

**Archive check for the blocked claim**
- I listed all files of snapshots 1.0.0 to 1.0.8. None has derivatives, an exclusion list or a rejection record.
- I read all 142 eyes-open `.set` headers. Only sub-06 SC carries author processing.
- That file still has its full 300 s, and its history lists no bad-segment rejection or interpolation.
- No part of the claim can be tested, so blocked is correct.

## B. Problems

1. **[affects a conclusion] Names as stored are treated only as a variant (cells 33, 37, 38, 77).**
   - The correction itself is well supported: the fit rises from 0.14 or less to 0.62 or more.
   - The authors may well have analysed the wrong names. With stored names, grand-map explained variance is 51.1 and 58.7%, which has the paper's SC < SD gap (54.6 and 60.4%). Corrected names give 61.1 and 61.1%.
   - Duration B then reproduces in 3 of 5 seeds, while duration C fails in all five.
   - The variant was run for one cleaning only. For the change and correlation claims it was also run for grand maps only. Conclusions should separate "does not hold in corrected data" from "cannot be obtained from the deposited files".

2. **[affects a conclusion] `methods-explained-variance` was not run under all allowed readings (cell 77).**
   - Only `filter_first`, 61 electrodes and 65 participants were run. `ica_first`, `likely`, FCz restored and all 71 participants are missing.
   - The margins are small: SC is 61.2 against a limit of 60.06, and the SD rise is 4.9 against 4.62. Another cleaning could give a partial outcome.

3. **[affects a conclusion] The group maps have two competing solutions (cells 34, 37; `mean_maps`, `kmeans`).**
   - Seeds 0, 3 and 4 differ from seeds 1 and 2. This flips duration C, occurrence A, coverage A, coverage B and the mood claim.
   - The notebook shows this openly but does not print the fit score that would show which solution is better. A single-seed "main" result should not be stated without this caveat.

4. **[affects a conclusion] Labels A to D are ambiguous (cell 34).**
   - `match` forces a one-to-one assignment even where the best matches conflict. SC map D correlates 0.91 with template C and 0.76 with D.
   - In the figure, SC "D" looks like SD "C". Condition-map results therefore compare different topographies under one label, and their large t values (such as -6.32 for duration C) should not count as support.

5. **[affects a conclusion] PANAS after deprivation is corrupted for sub-39 to sub-69 (cells 7, 19).**
   - Leaving these rows out is right. The same values are in snapshot 1.0.0, so no version repairs them.
   - The affected claims are `fig1c` (both), `fig4a`, `results-pa-coverage-b-sd` and `mood-change-no-correlation`. They are tested on about half the sample, and the missing rows are one contiguous block, not a random half.

6. **[does not affect a conclusion] The main reading was not fixed blind (cell 36).** The notebook discloses this. The choices are the ones the claims file favours, and all readings are shown.

7. **[does not affect a conclusion] An author-processed recording was missed (cells 12, 14).**
   - sub-06 SC is described only as "already high-pass filtered". Its header history shows a 0.2 to 45 Hz filter, average reference, extended runica and component removal, with 61 electrodes and no FCz.
   - It is therefore cleaned twice here. It is also the only direct evidence on P3, and it supports filter before ICA, extended infomax and no FCz. The notebook should cite it.

8. **[does not affect a conclusion] An unstated exclusion rule (cell 33).** The score for the six excluded participants adds 1 when the layout fit is below 0.5. That alone removes sub-47 (score 1.1); otherwise sub-46 would go. Cell 32 says only "most artifact". The 71-participant reading is shown.

9. **[does not affect a conclusion] The automatic cleaning is more lenient than the authors' (cell 4).** It keeps 282 and 285 s against 225 and 231 s, and interpolates 1.03 and 0.75 electrodes against 2.38 and 2.44. This is stated and is a reasonable assumption, but no stricter variant was run, so its effect is unknown.

10. **[does not affect a conclusion] PVT table and trial files disagree in 18 of 67 cases (cell 9).** Both sources were run for `fig1b`, the RT variability and lapses claims, `fig3c` and `fig3d`, and the outcomes agree.

11. **[does not affect a conclusion] The lapse-count variant of `fig3c` is significant (cell 63).** It gives r = -0.43, p = 0.021. The claims file says RT decides, but this should be mentioned.

**Checks that passed**
- `backfit` gave identical results to my own port of `AssignMStates.m` and `QuantifyMSDynamics.m` on synthetic data with gaps.
- `mean_maps` recovered known maps (0.999), and `kmeans` recovered them at 0.91 to 0.99.
- Spline interpolation was accurate (r = 0.9999), and all electrode orders are valid permutations.
- The Koenig template and the dataset share one coordinate frame.
- The theta bins match the dataset's script.
- No numbers are hard-coded except the paper's own. There is no train/test step, so leakage does not apply.
- I found no misreading of the paper in the claims file that changes an outcome.

## C. What I could not check

- **Which group solution is better.** Printing the `mean_maps` score for each seed and condition would show it.
- **Whether explained variance could reach a partial outcome.** This needs the cell 77 table for the other cleanings, FCz restored and 71 participants.
- **What the authors' likely pipeline gives.** This needs names as stored under condition, own and template maps, and under the other cleanings.
- **Whether label conflicts drive the disagreement between readings.** Printing the label match for each of the 48 readings beside its outcome would show it.
- **Sensitivity to stricter cleaning.** A run tuned to keep about 225 to 231 s would show it.
- **Effect of sub-06 SC.** A run without it, or without cleaning it again, would show it.
- **Real-data steps.** I did not re-run ICA, ICLabel, bad-channel detection or the relabelling on recordings. A per-recording list of interpolated electrodes and removed components would allow spot checks.
- **Paper Figures 1 to 4.** The images were not supplied, so I could not compare the authors' maps or bar heights.
