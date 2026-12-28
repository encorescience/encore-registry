**Verifier report: Behar et al. 2018 on physiozoo 1.0.0, round 1**

The claims file has 24 claims. The notebook tests 20 and treats 4 as blocked. No attempt record was among my materials, so these counts come from the claims file and the notebook's per-claim cells.

### A. Outcomes

| claim id | outcome | reason |
|---|---|---|
| table1-animal-databases | reproduced | Cell 13, reading (a) on RR intervals: all counts are exact and every length, median and bound is within tolerance (dog 360–896, rabbit 210–301, mouse 87–156 ms; lengths 5635, 12673 and 12487 s). |
| table1-human-database | partially_reproduced | Records (18), length (1574976 s), median (781 against 766) and upper bound (1180 against 1117) are within tolerance. The lower bound is 547 against 359 ms, and 359 ms is at the 0.0th percentile (cell 15). |
| supp-window-counts | reproduced | 17, 34 and 65 windows, and no per-record count differs from Tables S1–S3 (cells 4 and 17). |
| human-bands | not_reproduced | At any threshold on the grid, 0 of 48 combinations put all three cutoffs within tolerance (cell 24). The closest is 0.047, 0.138, 0.502 Hz. This outcome rests partly on problems 1 and 3. |
| dog-bands | partially_reproduced | One combination (scipy/cubic/mean-removed/hist/weighted/thr-b) gives 0.065 and 0.252 Hz within tolerance, but f_HFup is 0.348 (cell 28). It rests on 26 peaks. |
| mouse-bands | partially_reproduced | Five combinations get f_LF-HF and f_HFup within tolerance (for example 1.323 and 3.273 Hz). f_VLF-LF is never within tolerance (cell 30). |
| rabbit-bands | reproduced | matlab/cubic/mean-removed/em/unweighted/thr-a gives 0.082, 0.314, 1.058 Hz, all within tolerance (cell 32). It is fragile: 1 of 60 combinations, it relies on mean removal (a variant in the claims file), and the same combination misses the human cutoffs. |
| table2-gaussian-parameters | not_reproduced | 0 combinations have all 6 values of any one mammal within tolerance (cell 34). |
| table3-power-ratio | partially_reproduced | The HF ordering holds for the primary combination under readings a, b and c (human 12.2 and dog 13.5 against rabbit 8.0 and mouse 7.9 under reading a). 0 rows have all 12 values within tolerance (cell 36). |
| hrm-range | reproduced | 76.8 and 550.5 bpm (cell 38). |
| fig3a-vlf-lf-hr-power-law | not_reproduced | 0 of 112 rows match, even on the exponent alone. The primary gives 0.0349·HR^0.047 (cell 40), driven by problem 1. |
| fig3b-lf-hf-hr-power-law | not_reproduced | On the primary cutoffs: 0.0046·HR^0.842, so the exponent misses. 7 of 112 rows match both values, but they come from combinations whose own cutoffs do not reproduce the band claims. This is my judgement on what "the cutoffs found here" means. |
| fig3c-hfup-hr-power-law | partially_reproduced | Primary: exponent 0.888 is within tolerance, coefficient 0.0102 is not (needs 0.0115–0.0141). 9 of 112 rows match both, with the same caveat as fig3b. |
| fig3d-f-gaussian-means-hr | not_reproduced | 0 of 56 combinations get even the three exponents within tolerance (cell 42). |
| figs2-hf-peak-hr | not_reproduced | HF gives 0.0241·HR^0.523 under reading (a) and 0.0757·HR^0.275 under (b). VLF is also correlated (r 0.65 and 0.59) under both correlation readings (cell 44). Only the primary combination was run. |
| figs3-hr-bm-allometry | blocked (data_missing) | Needs body masses from Noujaim et al. 2004. The paper does not print them. I checked the archive: none of its 376 files holds mass or weight data; there are only ECG, peaks, quality files, RECORDS, ANNOTATORS and a file list. No part is testable. |
| fig4a-c-cutoffs-bm-allometry | blocked (data_missing) | Same as figs3. |
| fig4d-f-gaussian-means-bm-allometry | blocked (data_missing) | Same as figs3. |
| quarter-power-allometry | blocked (data_missing) | Depends on the two claims above. |
| hf-mean-in-respiratory-range | reproduced | Primary HF means are 0.462, 0.565 and 2.457 Hz, all inside the ranges. 24 of 56 combinations put all three inside (cell 46). |
| mouse-lf-hf-separation | reproduced | Under the primary, the mouse has the least overlap (0.000) and the largest separation (5.52) of the four mammals. This holds in 34 and 37 of 56 combinations (cell 48). |
| rat-band-prediction | not_reproduced | Primary predicts 0.046, 0.628, 1.82 Hz, so f_VLF-LF misses. 0 of 56 combinations get all three (cell 50). |
| mouse-window-length | not_reproduced | 0 of 52 combinations (cell 52). The closest is 0.185 and 1.577 Hz. |
| figs4-hf-shift-with-size | reproduced | Human < dog < rabbit < mouse under both readings (0.215 < 0.358 < 0.655 < 2.395 Hz), cell 54. |

The paper states no chance level for any selection.

### B. Problems

1. **[affects a conclusion]** `zoo.fit_gmm`: with `reg_covar=1e-8`, the fit on peak frequencies that lie on the PSD frequency grid collapses into a zero-width component on the first non-zero bin. Human VLF comes out at 0.012 Hz with sd 0.000; mouse VLF at 0.025 Hz with sd 0.000 (cell 34). In the primary sweep (cell 24), f_VLF-LF jumps from 0.095 to 0.0123 at threshold 0.566, and reading (a) picks exactly that threshold. The notebook never flags this. It drives the human and mouse f_VLF-LF, the Table 2 VLF values, fig3a, the G_VLF law, the rat VLF prediction, and the threshold that is carried to the other mammals. On synthetic grid-valued data the fit behaves, so the cause is the pile of peaks sitting on bin 1.
2. **[affects a conclusion]** `zoo._band` returns 0 when a band holds fewer than 2 bins. The human VLF band [0.0033, 0.0123] holds one bin, so Table 3 shows VLF at 0.0% for human and mouse (cell 36). In cell 44, the reading-(a) VLF dominant peak for every human window is that single bin, so the VLF "correlation" with HR is an artefact of comparing between mammals.
3. **[affects a conclusion]** `THRESHOLDS` runs from 0.05 to 30 per Hz. Without mean removal, the median normalised density at 0.1 Hz is 0.0174 per Hz (cell 22), so the lowest threshold already discards most peaks. The raw combinations pick the grid edge (0.05), keep few peaks, and mostly give no fit for rabbit and mouse (cell 20). The claims file's main reading, "no detrending", was therefore never effectively tested. Reading (b) also hits the top edge (30) in places.
4. **[affects a conclusion]** The primary combination uses mean removal, which the claims file names as a variant. The stated reason (82% of the integral sits in the 0 Hz bin) is sound and matches field practice. Still, every match for rabbit, dog and mouse depends on it, and it may be what creates the bin-1 peaks behind problem 1.
5. **[affects a conclusion]** The `zoo.py` docstring promises a variant normalised by the sum of the bins (`peaks(per_bin=True)`); it is never run. The frequency step and f_max differ between mammals (0.012 against 0.0247 Hz; 2.8 against 11.5 Hz). So how a threshold set on humans carries over to dog, rabbit and mouse depends on this open reading.
6. **[affects a conclusion]** `rr_nn(exclude=...)` is never used, so the class-"C" noise segments stay in. Inside the single window each of Dog_04, Dog_17 and Dog_03 has, gaps of 25.8, 13.8 and 11.2 s are spline-interpolated. The paper says large noise segments were excluded. This bears on the dog bands.
7. **[affects a conclusion]** figs2, table3, figs4 and the power laws' "primary" are evaluated on the primary combination only, and figs2 only there. The figs2 criterion allows any combination. The pooled regression is also 97.6% human windows (4620 of 4736).
8. **[does not affect a conclusion]** The single matches across 48 to 112 combinations (rabbit 1 of 60; dog 2-of-3 in 1 of 75; fig3b 7 of 112; fig3c 9 of 112) are what a broad search turns up. The criteria allow them, but they are not robust.
9. **[does not affect a conclusion]** The human 95% lower bound of 359 ms is not a percentile of the nsrdb RR intervals at all (cell 15). The notebook correctly uses Table 1's values for f_max, as the claims file directs.
10. **[does not affect a conclusion]** The "fine" Welch reading is an addition beyond the claims file. It is reasonably supported by the Methods ("lowest frequency we can resolve … 1/(60∗5)").
11. **[does not affect a conclusion]** Matching Mouse_01–08 to Mouse_19–26 by record length is exact (cell 8). The `nn_filter`, `windows` and `crossing` functions and the PSD normalisation pass synthetic tests: the outlier is flagged, the window counts match Tables S1–S3, the crossings are symmetric, and a 0.25 Hz sine gives a peak at 0.251 Hz with integral 1.

### C. What I could not check

- **Whether the bin-1 peaks come from mean removal.** A count of detected peaks at `f[1]` per mammal, with and without mean removal, plus a histogram of peak frequencies below 0.05 Hz, would settle it.
- **Whether a non-degenerate fit changes the human, VLF and Table 2 results.** Needed: cutoffs and sweeps rerun with `reg_covar` near df²/12 (or jittered peak frequencies).
- **The no-detrending reading.** Needed: a threshold sweep reaching down to about 1e-4 per Hz without mean removal.
- **The other normalisation.** Needed: results with peaks normalised by the sum of the bins (`per_bin=True`).
- **The dog bands without the noise gaps.** Needed: dog band results with the class-C segments excluded (`exclude=`), or with windows that contain gaps of several seconds dropped.
- **figs2 beyond the primary.** Needed: figs2 run for every combination, with per-mammal r as well as pooled.
- **A consistent decision for the power-law claims (fig3a–c, fig3d–f, rat).** Needed: one stated rule for which combination's cutoffs count, which the notebook leaves implicit.
- **The body-mass claims.** No output from this dataset can unblock them; they need the Noujaim et al. (2004) masses.
