I read the notebooks' stored outputs and did not re-run them or download the dataset. The claims file has 52 claims: the notebooks test 39 and block 13. My outcomes for the 39 are **29 reproduced, 8 partially reproduced and 2 not reproduced**. I agree with all 13 blocks.

## A. Outcomes

Cell numbers refer to `reproduce_solyga_2021.ipynb`; "D" marks `decode_solyga_2021.ipynb`.

| Claim | My outcome | Reason |
|---|---|---|
| fig1f-laser-suppresses-offset | reproduced | [15] Counts are 336 and 2249, as in the paper. Other cells are lower with the laser for both ramps and windows (p ≤ 1e-267), in 28 of 28 sessions. It also holds without the biased selection. |
| fig1h-odi-laser-offset | reproduced | [22] Mean 0.235 (paper 0.23 ± 0.06), p = 0.00097. |
| fig1l-odi-laser-control | reproduced | [26] p = 0.19. |
| fig1j-control-neural | **not_reproduced** | [17] Counts match. In the preferred 0–200 ms window at the 0.01 ms ramp, FS p = 0.0185 and RS p = 3.4e-7. The 6–56 ms window also has p < 0.05. Effects are small (−0.2 to −0.3/s), and RS cells already differ before the laser (p = 8e-8). |
| fig1n-sustained-laser-neural | reproduced | [19] Counts are 269 and 1414. Other cells are suppressed for both ramps (p ≤ 1e-209), in 20 of 20 sessions. |
| fig1p-odi-laser-sustained | reproduced | [30] p = 0.81. |
| fig2s2g-onset-suppression | **partially_reproduced** | [83] A preceding onset suppresses (AAF ratio 0.43, p = 1e-25). After a preceding offset at 50 ms the onset is also lower than the 2000 ms reference (ratio 0.76, p = 6e-10; MGB 0.66). Only the AAF comparison matched for 550 ms between onsets is non-significant (p = 0.055). |
| fig2e-odi-ramps-end | reproduced | [34] Mean −0.012, p = 0.99. |
| fig2d-odi-ramps-start | reproduced (by sign only) | [36] +0.304 at trial 20 against −0.013 at trial 300. Trial 10 has no defined session. No time point reaches p < 0.05, and 12 of 25 sessions are above 0 at trial 20. |
| fig2i-odi-laser-offset-fast | reproduced | [24] Mean 0.250, p = 0.008. |
| fig2m-odi-laser-control-fast | reproduced | [28] p = 0.46. |
| fig2r-odi-laser-sustained-fast | reproduced | [32] p = 0.76. |
| fig3b-decoding-above-shuffled | reproduced | [D15] About 67% against 54%, p < 1e-8 for all five seeds. |
| fig3c-offset-late-decode-better | **partially_reproduced** | [D11] Both late comparisons always hold. Both offset comparisons hold in only 1 of 5 seeds. One to three of the five means are within tolerance, and late is always outside (79–80 against 76.7). The authors' deposited accuracies do give the printed statistics. |
| fig3c-offset-onset-similar | reproduced | [D13] p from 0.61 to 1 in all seeds; difference +2.0 to +3.2 points. |
| fig4s1-nine-clusters | **not_reproduced** | [40] The two lowest Davies-Bouldin values are at 2 and 3 clusters, for both windows and all five seeds. |
| fig4b-onset-offset-aaf-mgb | **partially_reproduced** | [42] AAF is 83.2%. MGB is 40.2% against 33.0 ± 3.3. The new k-means gives AAF about 60% and MGB 26–33%, which is also partial. |
| fig4b-other-classes | **partially_reproduced** | [44] 7 of 8 values are within tolerance on the authors' indexes. MGB onset-only is 33.0% against 40.1%. |
| fig5e-aaf-projecting-mgb-cells | reproduced | [47] 9, 1 and 1 of 11 cells (81.8, 9.1 and 9.1%). The plotted PSTHs support the assignment by eye. See B3. |
| fig6b-mgb-duration | reproduced | [52] rho = 0.0546 (limit 0.055), p = 0.0191, as printed. |
| fig6e-aaf-duration | reproduced | [50] rho = 0.245; 500 against 50 ms Dunn p = 4e-34. |
| fig6cf-p2t-distributions | **partially_reproduced** | [58] AAF has two peaks, but the lowest bin is centred at 0.459 ms, outside 0.495–0.605. Smoothed minima are 0.48–0.505. MGB has one main peak. |
| fig6g-duration-layers | reproduced | [54] rho 0.257 and 0.242, with 87 and 198 cells. |
| fig6h-duration-fs-rs | reproduced | [56] rho 0.293 and 0.242, with 28 and 257 cells. |
| fig7c-mgb-tone-offset | reproduced | [61] p = 0.0079 and 0.0037, identical to the paper. |
| fig7c-mgb-no-noise-offset | reproduced | [63] p = 1, mean difference +0.96/s. |
| fig7d-aaf-tone-noise-offset | reproduced | [65] All p < 1e-9; tone is larger than noise. |
| fig7e-noise-sustained-l4 | reproduced | [67] p = 0.0003 on the code's measure; every reading is p < 0.01. |
| fig7f-noise-offset-layers | reproduced | [69] p = 0.72; the code's measure gives 0.297 (paper 0.30). |
| fig7s1-fs-larger-faster-tone | reproduced | [71] Rate p = 0.0056 and latency p = 5e-5; the other interval reading agrees. |
| fig7s1-fs-rs-similar-noise | reproduced | [73] All p ≥ 0.67. |
| fig7i-offset-onset-ratio | reproduced | [75] p = 0.021, with 28 and 246 cells. |
| fig7j-rate-before-offset | reproduced | [77] RS p = 2e-20, FS p = 0.0006. |
| fig7-noise-rebound | **partially_reproduced** | [79] The full sequence is present, but the first rebound's maximum is at 272–288 ms, not 180–220. The criterion does not name this case; a strict reader could say not_reproduced. |
| fig7s2-noise-no-duration-increase | **partially_reproduced** | [81] No reading puts either rho within tolerance. Three of four readings show no positive correlation. The most literal one (every value, all intervals) gives AAF rho +0.022, p = 0.027, which would be not_reproduced. |
| fig8g-mgb-components | reproduced | [85] p = 0.0022, 4e-12 and 1e-13. |
| fig8h-aaf-components | reproduced | [87] All p ≤ 2e-23. |
| fig8gh-component-order | reproduced | [89] All four orderings hold. MGB 9 kHz against 14 kHz is weak (6.98 against 6.58, Dunn p = 1, highest in 83% of bootstraps). |
| fig8-single-neuron-components | **partially_reproduced** | [91] Both parts hold only with the deposited SD (AAF 58.8% respond to all three). With the SD over 5 ms bins or trials, AAF falls to 32.7% or 9.9%. MGB "one or two" outnumbers "three" throughout, but the largest MGB group responds to none. |
| fig1s1-a1-no-offset | blocked, data_missing | No A1 unit is in the archive. The AAF half holds (16.9 against 3.3/s, [37]). |
| fig1s2-hit-above-chance, fig1s2-learning, fig1s3-hit-rate-laser-offset, fig1s3-hit-rate-controls, fig1s4-reaction-time-laser, fig1s4-reaction-time-ramps | blocked, data_missing | [12] Behaviour files hold only ODI series: no licks, trials, hit rates or reaction times. |
| fig2ab-fast-ramp-larger-offset | blocked, data_missing | The passive ramp recordings and the 169-cell set are absent. The task half can be tested only on other cells, and there it holds (13.0 against 5.5/s, [37]). |
| fig2s1-ramp-effect-in-mgb, fig2s2e-splatter-best-frequency, fig2s2f-ramp-correlation | blocked, data_missing | No passive recording with varied fall-ramps. In the task cells, 0.01 against 10 ms gives rho 0.64–0.69, but the legend's comparison is with 1 ms. |
| fig4s2-anatomical-clusters | blocked, metadata_insufficient | [11] MGB channels run 1–32 (the paper maps 64 sites), and there is no experiment identifier. |
| fig8s1-offset-tuning-width | blocked, data_missing | Best frequencies are present, but no tuning fields or bandwidths. |

**Archive check.** Dryad's API lists one published version (154016) with one file, `Data.zip`. Its SHA-256 matches the notebook's. The authors' README describes no field that would unblock a claim.

## B. Problems

1. **[affects a conclusion]** D9–D11, fig3c-offset-late-decode-better. The criterion names several open readings: laser-off trials, 1 s tones only, and repeated trial subsampling. Only the authors' matrices with trial reordering were run, and the notebook does not say the others were skipped or impossible. `peakAmp` holds separate short hit and miss trials, so some subsampling might have been possible.
2. **[affects a conclusion]** Cell 91, fig8-single-neuron-components. The outcome depends on which SD is used. The deposited SD is over 1 ms bins, while the paper bins spontaneous activity at 5 ms and the borrowed Figure 5 rule also uses 5 ms bins. The favourable row should not be presented as the main one.
3. **[does not affect a conclusion]** Cell 47 and `tone_class`. The class rule and its 3 SD threshold are the author's own.
   - The 82/9/9 split holds at 3 to 4 SD, but not at 2, 2.5 or 5 SD, so it turns on one cell (column 2636).
   - The rule is called an assumption only in the helper's docstring; the notebook should say so.
   - On synthetic PSTHs the rule classified all three patterns correctly at 3 SD.
4. **[does not affect a conclusion]** Cell 83, fig2s2g-onset-suppression. At a 50 ms gap the previous offset response is still running (15.7/s just before the tone) and spills into the onset window. This raises the measured onset rate, so the suppression after an offset is probably underestimated.
5. **[does not affect a conclusion]** D9 `kept`. The session filter is weak because the 10 repetitions reuse the same trials. On pure noise (200 simulated sessions, 40 trials × 80 cells) it kept 23.5%. It keeps 53–54 sessions here against the paper's 48.
6. **[does not affect a conclusion]** `decode` and `cv_accuracy`. C is chosen on the folds that give the accuracy, and z-scoring uses all trials. This follows the authors' code. Shuffled accuracy is therefore about 54–56%, not 50%, so real accuracies should be compared with that.
7. **[does not affect a conclusion]** D7. Eleven pairs of sessions share the same units, so the 59 sessions are not independent. The variant using each set once still gives two of the four comparisons.
8. **[does not affect a conclusion]** Cells 50 and 52. The Dunn p-values disagree strongly with the paper's (MGB 500 against 50 ms: 0.0004 here, 0.91 printed). Neither the Friedman nor the Kruskal-Wallis version recovers them. This should be stated beside the "reproduced" outcomes.
9. **[does not affect a conclusion]** Cell 85. Dunn's test is corrected for six comparisons. The paper's 0.0011 matches a correction for three (0.00217 / 2).
10. **[does not affect a conclusion]** Cell 42. The paper's MGB shares (40.1% onset-only, 33.0% onset-offset) are almost exactly the reverse of the deposited ones (33.0% and 40.2%). The text probably swaps them. The notebook prints both sets without pointing this out.
11. **[does not affect a conclusion]** Cell 54 and the claims file. Both say the code splits layers at 350 µm. The Figure 6 script actually uses `< 350` and `> 350`, which drops the 43 cells at 350 µm. Only the Figure 7 script uses `>= 350`, which gives the paper's 198.
12. **[does not affect a conclusion]** Cells 15–19 and 50–91. Tests treat cells as independent although many share a session. Per-session results are shown only for the task data. For fig1j, only RS at 0.01 ms survives over sessions (p = 0.011).
13. **[does not affect a conclusion]** `offset_latency`. The 100 ms search window is borrowed from the rise/fall-time study, and this is said only in the docstring.

**Claims file against the paper.** Apart from item 11, I found no misreading in the passages I checked.

**Helper checks.** On synthetic input, `offset_window` weights bins correctly, `friedman_dunn` has a 4.1% false-positive rate, and `offset_latency` returned 32.5 ms for a spike at 30 ms (the bin centre).

## C. What I could not check

- **Protocol and archive page:** `docs/protocol.md` and `docs/archives/` were not in my directory. I worked from your instructions and Dryad's public API.
- **Code citations:** I checked these against the authors' `Code.zip`, downloaded from Zenodo (md5 matches the claims file).
- **Other decoder readings:** the fields and trial counts of `peakAmp` for each window file would show whether the skipped readings could be run.
- **The authors' 48 sessions:** the kept sessions and per-session accuracies beside `DecoderAccuracy.mat` would show whether the gap comes from session selection or from trial draws.
- **fig5e:** I judged the classes from the plotted PSTHs only. The meaning of the undocumented field `firstSpikeCluster` was not examined; printing it for the 11 cells would help.
- **fig2s2g:** spikes in the 50 ms before the second onset, subtracted per cell, would separate real suppression from offset spill-over.
- **Session effects in Figures 6–8:** no file identifies the animal or recording, so these cannot be tested.
