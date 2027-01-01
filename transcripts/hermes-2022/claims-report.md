I wrote `claims/hermes-2022.yaml` with 41 claims. I did not open the dataset or its files, and nothing was committed.

**Text read**
- **Main text:** the version of record from PubMed Central (PMC9783469), including Methods and legends.
- **Supplement:** Appendix S1 (PDF), Supplemental Figures 1 to 6.
- **Code:** `vistalab/BrainBeat` at commit 7de86c2.

**Counts**

| Item | Claims |
|---|---|
| With a quote | 40 |
| With an `inferred` note (heart rates printed in Supplemental Figure 4B) | 1 |
| With statistics (ECG to PPG delay, two confidence intervals) | 1 |
| With a criterion | 41 |
| With expected values | 11 |

**Checker**
- Against the main text alone it reports 6 problems. All are supplement content: three quotes (`suppfig2`, `suppfig3`, `suppfig5c`) and three confidence-interval bounds.
- With my hand transcription of those supplement legends added, it reports 0 problems. The transcription is not kept.

**Details left open, with the readings named**
- **"Around the same time" as the PPG peak:** within 0.1 s (0.1 cycle for region averages), or within 20% of the cycle.
- **Components entering the second SVD:** the first two (text), or three (what the code does).
- **Relative RMSE range:** five first sessions, or all six datasets.
- **Region assignment in the group maps:** by eye or from segmentations for the reliability map; segmentations carried to MNI or native-space medians for the timing maps.
- **The 20% of cycle and 200 ms separations:** which voxels are subtracted, or the spread over all voxels.
- **Anterior cingulate label:** left caudal only (code), or caudal and rostral on both sides.
- **Arterial amplitude:** mean of subjects' amplitudes (legend), or amplitude of the mean curve (code). "Reliably" is six of six or five of six datasets.
- **Resting-state averages:** the finished average the code loads, or a recomputed one. The amplitude window also has two readings.
- **Supplemental Figure 5A:** percentage of all voxels (axis label), or a ratio to run 2 or to the full run 1 (code).
- **Signal equation:** no T1 or T2* values are given, so gray matter, blood and CSF values are all run.
- **Other open points:** the "low subject" in Figure 4d, the voxel selection in Supplemental Figure 4B, the carotid curve's timing, and the noise and modulation comparisons.

**Limits set by this file**
The paper reports almost no tests, so some decision rules are mine and are labelled as such. Examples are the count rules, Dice overlap, the 10th to 90th percentiles, and the respiration limits.

**Text, figure and code disagreements**
- The text says left insula for Figure 9a, but the code plots the right. The claim follows the text.
- The Methods say over 70% of variance and the Results over 68%. The claim uses 68%.
- The ECG delay is printed in ms, but the figure axis is in seconds. The claim uses seconds.

**Missing**
- There is no PDF of the main text, so main Figures 1 to 9 were not seen and no values come from them. Values for Supplemental Figures 3D, 5A and 5C were read by eye.
- Movies S1 and S2 were not supplied; no claim rests on them.
- The carotid flow values, the resting-state preprocessing and the signal-equation calculation are in neither the paper nor the code.
