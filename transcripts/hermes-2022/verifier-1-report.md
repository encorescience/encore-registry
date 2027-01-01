## A. Outcomes

The claims file has 41 claims, and the notebook's table lists the same 41. My outcomes are 29 reproduced, 8 partially reproduced, 2 not reproduced and 2 blocked.

"Main" means the third-order filter and the code's heartbeat axis. (i) and (ii) mean two or three components per subject in the second SVD.

| Claim id | My outcome | Reason |
|---|---|---|
| fig2a-reliable-voxels | reproduced | 6 of 6 scans have R2>50 voxels in veins, ventricles/CSF and zone 1. Jittered beats give 0–55 voxels against 4213–9389 (cell 10). |
| fig2bc-sinus-minimum | reproduced | R2 is 98.8 and 94.8. Both are minima at +0.05 s, which meets readings (a) and (b) (cell 13). |
| fig2de-csf-maximum | not_reproduced | The criterion needs both voxels to be maxima. The lateral ventricle is a "minimum" by [SIGN], and the subarachnoid maximum at 0.20 s meets only reading (b) (cell 15). This is fragile, see B2. |
| fig2fgh-arteries-early-minimum | reproduced | All three are reliable minima. Measured from the sinus minima (b) they lead by 0.10–0.20 s. Measured from the PPG peak (a), ACA is at 0.05 s and fails (cell 17). The criterion accepts either, see B3. |
| fig2i-distant-gray-matter-small | reproduced | R2 is 0 and amplitude 0.55%, against a smallest value of 2.21% in the other seven voxels (cell 19). |
| fig2j-group-reliability-map | reproduced | All four structures hold many voxels with mean R2>30 (3168, 10851, 8752 and 6059). The map agrees by eye (cell 21). |
| fig3d-anterior-cingulate-minimum | reproduced | Minimum at −0.106 cycle under both label readings. It is negative in every version (cell 26). |
| fig3d-sagittal-sinus-minimum | reproduced | Minimum at +0.051 cycle. The midline variant gives +0.020 (cell 28). |
| fig3d-ventricle-maximum | partially_reproduced | The main curve is a maximum at −0.106, so it meets (b) and just misses (a). The sign rests on 0.037 against 0.036, and it flips to "minimum" in the other three versions (cell 30). |
| fig3d-shapes-consistent | partially_reproduced | 15 of 18 in main, 16 with label reading (b), 17 with the code's filter. All fall in the 15–17 band (cell 32). |
| fig3d-opposite-carotid-flow | blocked (data_missing) | The flow curve is not in the paper text or as a data file in the archive. Only the time of the cingulate fall is available (−0.25 to −0.19 cycle). |
| fig4d-decrease-with-distance | reproduced | Zone 1 is largest and zone 4 is below it for all three arteries, under both readings (cell 37). |
| fig4d-decrease-across-subjects | reproduced | Zone 1 exceeds zone 4 in 6 of 6 scans for each artery (cell 39). |
| fig4d-one-low-subject | reproduced | S2 is lowest in zone 1 for ACA, PCA and MCA in all versions (cell 41). |
| fig4c-early-minima-three-arteries | reproduced | Minima at −0.106, −0.122 and −0.106. Correlations are 0.91–0.98 (cell 43). |
| fig5a-components-consistent | partially_reproduced | (i) gives 95.7% and (ii) gives 67.4%, and the criterion needs both above 70%. Reading (ii) is close to unpassable, see B1. In substance the claim holds: mean absolute correlations are 0.91 and 0.87 (cell 49). |
| fig5b-two-components-variance | reproduced | The lowest subject is 69.3%, above the 61.2% limit and above 68% (cell 51). |
| fig5d-model-beats-retest | reproduced | 45.1–83.1% (i) and 45.4–85.7% (ii). Both ends are within tolerance (cell 53). |
| fig6a-arterial-minima-earlier | reproduced | Signs are as claimed under (i), (ii), (a) and (b) on the criterion's axis. Margins are small (ACC −0.004 in ii/a), and it fails on the true axis for (ii)/(a) (cell 56). |
| fig6a-artery-vein-separation | partially_reproduced | The sinus is always later. The largest difference is 12.3% (insula, own space), inside 10–30 but not 18–22 (cell 58). |
| fig6b-ventricle-maxima-earlier | reproduced | Ventricles are below 0 and subarachnoid above 0 in all six-scan code-axis readings. The margin is as small as −0.001 (ii/a) (cell 60). |
| fig6b-csf-separation | not_reproduced | Six scans give 3.1–3.4% (a) and 9.4–9.97% (b), all below 10. The five-subject variant gives 10.39%, so this is borderline (cell 62). |
| fig7ab-individual-minima | reproduced | Arteries are earlier in 5 of 5 subjects under every component reading (cell 65). |
| fig7c-arteries-200ms-earlier | partially_reproduced | Reading (b) gives 192 and 129 ms (i), and 211 and 129 ms (ii). Subject 2 misses 180–220, but both lie in 100–300. Reading (a) gives 58–65 ms for subject 2 (cell 67). |
| fig8-individual-maxima | reproduced | Ventricles are earlier in 5 of 5 subjects (cell 69). |
| fig8-individual-differences | partially_reproduced | Under (b), late overlap is lower throughout. Under (a), it is lower by 0.004 in (i) and higher in (ii) (cell 71). |
| suppfig4b-two-weight-groups | reproduced | 56.6–87.6% of voxels lie in the two quadrants in every scan. The signs are at least 99% as expected (cell 74). |
| suppfig4b-heart-rates | reproduced | All six are within 0.4 bpm (cell 76). |
| fig9a-resting-insula-minimum | reproduced | The mean curve is a minimum at −0.145 under reading (a), the only one runnable. Only 3 of 5 subjects are minima (cell 80), see B6. |
| fig9b-resting-ventricle-maximum | reproduced | Maximum at −0.025 in the mean curve, and in every variant (cell 82). |
| fig9d-resting-decrease-with-distance | reproduced | Holds for all three arteries in both windows, and in 5 of 5 subjects (cell 84). |
| fig9-resting-noisier | blocked (data_missing) | Both readings are needed, and (a) needs the resting-state series with PPG. Reading (b) points the claimed way, weakly. |
| fig9-sms-larger-modulation | reproduced | SMS is larger in all regions with the code's statistics. It fails in MCA zone 1 and right insula when both use the same statistic (cell 86), see B5. |
| signal-equation-t1-sensitivity | partially_reproduced | Relative sensitivity holds for every tissue. Absolute T1 sensitivity fails for blood and CSF. The T2* ratio is 0.42, which is hardly "slightly" (cell 90). |
| waveform-not-sinusoidal | reproduced | The fall is 2.4 times steeper than the rise. It takes 0.20 and 0.31 cycle, against rises of 0.82 and 0.69 (cell 45). |
| suppfig1-fewer-false-peaks | reproduced | Scanner SD is 0.193–0.252 s against 0.087–0.126 s. It has 10, 23 and 25 short intervals against 0 (cell 93). "Misses some" is not supported, see B9. |
| suppfig2-ecg-ppg-delay | partially_reproduced | Main gives 0.1529 and 0.1937 s, outside 0.001 s but within 10%, with interval width 0.0026 s. The code's filter gives 0.1580 and 0.2009 s, a full match (cell 95). |
| suppfig3-heart-rate-variability | reproduced | All six are within 10% with both filters (cell 97). |
| suppfig5a-fewer-reliable-voxels | reproduced | It rises at every step. Readings (b) and (c) are within tolerance. Reading (a), the axis label's own, is not (cell 100). |
| suppfig5c-spatial-pattern-correlation | reproduced | All five values are within tolerance with both filters (cell 102). |
| suppfig6-respiration-stable | reproduced | Halves are within 16.5% and CV is at most 0.21 in all six scans (cell 104). |

**Blocked claims, checked through the API (499 files)**
- **fig3d-opposite-carotid-flow:** there is no flow curve data file. The archive holds `derivatives/figures/Figure3D_allsubs.eps` and `.png`, which I did not open. The cingulate half is testable and is shown.
- **fig9-resting-noisier:** `derivatives/rs_fmri` holds only averages, label maps and time axes. There is no BOLD series, PPG, or odd/even split.
  - Reading (a) is therefore impossible.
  - Reading (b) gives insula 0.135 against 0.083 (six scans) or 0.097 (five). Ventricles give 0.144 against 0.120 or 0.142.

## B. Problems

1. **[affects a conclusion] fig5a, reading (ii); claims file, and cell 49.**
   - With three orthonormal components per subject, two canonical components can explain only about two thirds of the variance, even for identical subjects.
   - I ran `canonical` on five synthetic subjects with identical waveforms. It gave 68.9% for three components and 100% for two.
   - The observed 67.4% is therefore near the ceiling, and the 70% limit is not a fair test there. The notebook does not say so. A failure under (ii) is not evidence against the claim.

2. **[affects a conclusion] [SIGN] on measured curves; cells 11, 15, 30, 32.**
   - The rule compares two single-sample slopes and has no margin.
   - The subject 1 ventricle voxel is called a minimum on 3.307 against 3.207. Its highest point is at 0.00 s, with a clear peak there in the plot.
   - The mean ventricle curve is decided by 0.037 against 0.036.
   - The paper names no rule for these figures, so the failures in fig2de and fig3d-ventricle-maximum should be reported as dependent on the rule.

3. **[affects a conclusion] fig2fgh, claims file reading (b).**
   - The paper says "earlier compared to the PPG peak". Reading (b), earlier than the sinus minima, is not what the sentence says.
   - Under the literal reading, ACA at 0.05 s misses 0.09–0.22 s and the outcome would be partially reproduced. The conclusion should say this.

4. **[affects a conclusion] fig7c, reading (b); `red_blue`, cell 67.**
   - Splitting voxels at time zero guarantees a positive "lead", whatever the anatomy. No null value is given.
   - The anatomical reading (a) gives subject 2 only 58–65 ms. The partial outcome rests entirely on the circular reading.

5. **[affects a conclusion] fig9-sms-larger-modulation; cell 86.**
   - The deciding comparison sets a mean over voxels (SMS) against a median (rest).
   - With means in both, MCA is 0.944 against 1.187 and right insula 0.53 against 0.662. With medians in both, the same two regions fail.
   - "Reproduced" follows the criterion but is not robust to a like-for-like comparison.

6. **[affects a conclusion] fig9a; cell 80.**
   - The sign rests on 0.0384 against 0.0345 in noisy curves. Restricting to −0.5 to 0.5 cycle flips it to a maximum.
   - Two of five subjects are maxima by the rule. The plotted mean does show a trough near −0.1, so the claim is plausible but weakly tested.

7. **[affects a conclusion] fig8-individual-differences; `dice`, cell 71.**
   - Reading (b) confines early maxima to the ventricles and lets late maxima fall anywhere else. Higher early overlap is then expected from region size alone.
   - No chance overlap or size matching is given. Reading (a), which lacks this bias, shows no consistent difference.

8. **[does not affect a conclusion] "True axis" variants; `to_cycle(axis="true")` with `nanmean`, cells 24, 35, 45.**
   - Scans with long heartbeats enter the mean partway along the axis, which creates steps. [SIGN] then reads those steps as slopes.
   - A synthetic test gave steps of about 0.25 at the entry points when the scans had different offsets.
   - Slopes, and signs based on them, from true-axis mean curves are unreliable. Per-scan values are unaffected.

9. **[does not affect a conclusion] suppfig1; cell 93.** The scanner series has no intervals above 150% of the period in any span. The "misses some" part of the statement is therefore unsupported, although the criterion is met.

10. **[does not affect a conclusion] Alignment check; cells 6 and 7.**
    - In five of six scans the count of reliable voxels is higher at a −1 s shift than at 0. The text does not mention this.
    - The ECG is cited as support for small offsets, but it tests only ECG against PPG, not either against the scan.
    - The match to the deposited R2 maps shows the authors' alignment was followed, not that it is right.

11. **[does not affect a conclusion] Group time maps; `group`, cell 54.**
    - Mean times combine scans where a voxel is a minimum with scans where it is a maximum. Any voxel unfitted in one scan is dropped.
    - Only 678 sinus voxels remain of 3168 with R2>30. This matches `bb07` (plain `mean`), so it is the paper's method, but it may compress the MNI separations. The loss is not explained.

12. **[does not affect a conclusion] Near-zero group times; cells 56 and 60.** Several deciding medians (−0.004, −0.001) are smaller than the 0.016-cycle grid step. The signs for (ii)/(a) should be called indistinguishable from zero.

13. **[does not affect a conclusion] Unsupported statement; cell 33.** It says the archive's copy of Figure 3d has no flow trace, but no output shows this.

**Checked with no fault found**
- **Synthetic tests:** `response` recovered a known minimum at −0.10 s. `spoiled` matches the printed sensitivities. `peaks` placed known beats within 0.01 s.
- **Cross-validation:** `TRAIN` excludes the test subject, including both sessions of subject 1.
- **Against the linked code:** I compared `bb03`, `bb05`, `bb06`, `bb07`, `bb08`, `bb09` and `physioGet` on the points that matter. These were three components stored, the [SIGN] rule, the zero-voxel rule, amplitude windows, the median in `bb09`, and `buttord`. The notebook follows them.

## C. What I could not check

- **`docs/protocol.md` and `docs/archives/`** were not in the directory. I worked from your instructions and the claims file.
- **Recomputation from raw data** was not allowed. I rely on cell 6, where the code-filter R2 maps match the deposited ones within 0.002 in all ten scans.
- **Main Figures 1–9** were not supplied, so I could not compare curve shapes or the flow trace. Displaying the archive's `Figure3D_allsubs.png` and `Figure2_…LateralVentricle1.png` in the notebook would settle B13 and help with B2.
- **Uncertainty of [SIGN].** A bootstrap over heartbeats for the steepest fall and rise would show whether the ventricle signs are distinguishable.
- **fig5a reading (ii).** Printing the maximum attainable share, or a three-component share, would make it interpretable.
- **fig8 and fig7c(b).** A chance overlap matched for region size, and a null for the before/after split, would be needed.
- **Group maps.** Counts of voxels lost to missing fits and to slope sign, and the separation using only scans with the matching sign, would show whether the 3–9% MNI values are compressed.
- **Resting-state averages.** Their smoothing and interpolation are undocumented, so the fig9 amplitudes cannot be verified.
