**Verifier report: Neto et al. 2016 (doi:10.1152/jn.00103.2016), CRCNS spe-2, round 1**

The claims file has 20 claims. The notebook treats 4 as blocked and tests 16. I read the notebook outputs with Python and tested the helper functions on synthetic inputs. I also listed the archive's files through S3, which downloads no data. Before the table, one finding of substance: one claim (beyond-150-no-spike) fails its criterion. Another (fig4d-easy-detection) passes only under an adjacency reading the notebook added outside the claims file.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| calib-zeroing-repeatability | blocked (data_missing) | I listed the archive: `spe-2/live` holds 34 pair tar.gz files, DataSummary.xlsx, the data description (.docx/.pdf), checksums and filelist. `spe-2/orig` holds only an old description. Each pair archive has 6 members (cell 12). The description mentions only the craniotomy "zeroing" point, not calibration data. |
| calib-misalignment | blocked (data_missing) | Same: none of the 15-position measurements are in the archive. |
| calib-3mm-target-error | blocked (data_missing) | Same. |
| test-pulse-nearest | blocked (data_missing) | There is no test-pulse recording in the file list. The paired ADC traces could have been scanned for 25 mV, 20 Hz steps, but this was not done (see C). |
| sample-counts | reproduced | Cell 17: 22 neurons within 200 um (23 ± 2.3). 34 configurations in all (reading b, 35 ± 3.5). 3 beyond 200 um. 11 dates with a pair within 200 um (11 ± 1.1). Counting all 14 dates would fail (see B6). Insertions and tracks cannot be tested. |
| fig2-example-pair | reproduced | Cell 27: 51.0 um; 442 spikes; 0.958 Hz. Juxtacellular P2P is 4.02 mV under reading (a) and 4.20 mV under (b), with positive before negative. Largest JTA is on channel 18 (36.3 uV); the computed closest channel is 9. |
| negative-first-juxta-pairs | reproduced | Cell 29: both named pairs are negative-first; the other 32 are all positive-first. Their P2P is 1.37 and 0.41 mV, against a median of 3.31 mV for the others. |
| table1-p2p-amplitudes | reproduced | Cell 22: 34 of 34 rows match under the main filter, so 34 of 35 counting the row missing from the data set (threshold 32). |
| table1-distances | reproduced | Cell 24: 33 of 34 within 10.5 um, so 33 of 35 (threshold 32). The miss is 2015_09_03_Pair6.1; cell 25 shows it comes from Table 1's own pipette Z. |
| table1-juxta-spike-counts | reproduced | Cell 20: 34 of 34 exact, so 34 of 35. |
| fig3-distance-major-factor | reproduced | Cell 31: Spearman rho = -0.769, p = 1e-7, n = 34 (all rows); rho = -0.713, p = 7e-6, n = 31 (within 200 um). Reading (b) and the one-value-per-neuron variant also hold. |
| large-spikes-within-50um | reproduced | Cell 32, reading (a), P2P > 50 uV: 4 configurations, all under 50 um, farthest 47.6 um (48 ± 4.8). Reading (b) fails (50.8 um), but the criterion needs only one reading. |
| amplitude-range-50-150um | reproduced | Cell 33: 38.17 and 5.00 uV with the 5,000 Hz filter for the 128-channel pairs. With 14,250 Hz the minimum is 7.11 uV and the claim fails; the 5,000 Hz reading is supported by Table 1 (see B10). |
| beyond-150-no-spike | not_reproduced | Cell 35: 2014_11_13_Pair3.0 (171.9 um) fails both readings: (a) 6.56 uV and (b) 5.65 uV. It is not within 10.5 um of 150 um, so the partial rule cannot apply. 2015_09_09_Pair6.0 shows a clear 23 uV spike in the cell 36 plot. |
| fig4d-easy-detection | reproduced (only under reading c) | Cell 38, reading "code": channel 18 is largest at 384 (386 ± 38.6), with 348 spikes. Under the claims file's readings (a) and (b), channel 13 has 388 against channel 18's 387, so the channel condition fails and the strict rule gives not_reproduced. See B1. |
| fig4e-hard-detection | reproduced | Cell 38, readings (a) and (b): channel 9 has 36 (35 ± 3.5), fraction 0.240 (0.23 ± 0.023), 150 spikes. Channel 9 ties for largest with 4 other channels. Under reading (c), channel 9 has exactly 35 but is not the largest (channel 22 has 36). |
| fig5c-propagation-velocity | reproduced (marginal) | Cell 41, reading (a) with the notebook's subsample tie-break: 0.498 m/s, 0.003 inside the 0.495 lower bound. Tied site pairs at sample resolution give 0.377 to 0.635 m/s (median 0.492, outside). Reading (b) gives 1.387 m/s. |
| fig5e-localized-signature | reproduced | Cell 43: (a) 9 of 128 channels (7%) are above half the maximum; (b) the largest neighbour ratio is 2.30. Reading (b) is reinterpreted (B3). |
| fig6-depth-range | partially_reproduced | Cell 45: one row is out of range, 2015_09_03_Pair6.0 at 4853.2 um. Cell 46 shows this equals -ZJuxta of Pair6.1, so it is likely a typing error. The rest lie from 822.1 to 1815.3 um, and both probe types are present. |
| sensitive-neurons-per-site | reproduced | Cell 48: 10.47 and 15.71 neurons, both within tolerance. |

### B. Problems

1. **[affects a conclusion]** Cell 38, `neto.adjacency("code")`. fig4d passes only under a third adjacency reading taken from the authors' prb generator. That reading is not in the claims file, and the claims file says the repository holds no probe files. Under readings (a) and (b), channel 18 is second by one event, so the outcome swings between reproduced and not_reproduced on noise. I could not check the implementation against the repository.
2. **[affects a conclusion]** Cell 41. The fig5c pass depends on parabolic subsample interpolation, which is the author's choice. The result sits at the edge of the tolerance, and the tied pairs at sample resolution span the whole range. The least-squares figure of 0.550 m/s is not a criterion reading and should not be cited as support.
3. **[affects a conclusion, potentially]** Cell 43. The criterion's reading (b) says "some pair within that group" differs by a factor of 2 or more. Read literally, this cannot happen: if both sites are above half the maximum, their ratio is below 2. The notebook instead counts pairs with at least one site in the group. That reading is sensible, but under the literal one only (a) holds, which gives partially_reproduced. The flaw is in the claims file. Channel 127 is also in the "small group" with channels 66 and 77–84, and its position on the map is never shown.
4. **[does not affect a conclusion]** Cell 35 and the claims criterion. The fixed 5 uV threshold ignores each pair's noise floor. For example, 2014_02_14_Pair1.0 measures 8.5 uV in the shifted control against 6.5 uV at the spikes. Even so, the cell 36 plot for 2014_11_13_Pair3.0 shows a small biphasic deflection at 0 ms, so the failure looks real.
5. **[does not affect a conclusion]** Cells 7–9, reference points. The marker thresholds were set by hand. I checked the drawings in cell 6 and the assignments are correct. For 2013_12_20, the drawing marks the tip but the notebook uses site 17 (442.7 um). Site 22 gives exactly 451.4 um, as cell 51 shows. Both are within tolerance.
6. **[does not affect a conclusion]** Cell 17. The paper says "Eleven animals were used to record all the pairs", but the data have 14 dates. The count of 11 matches only when restricted to dates with a pair within 200 um, and only because the data set lacks 2014_10_10_Pair2.0 (Table 1 gives 12, still within tolerance). Counting animals by date may be wrong.
7. **[does not affect a conclusion]** `find_peaks`. For negative thresholds it keeps the least negative local minimum in a chained group (np.argmax), copied from the authors' code. My synthetic test confirmed this. The spike counts still match exactly.
8. **[does not affect a conclusion]** Cell 0. DataSummary is used as Table 1. The claim that the two are identical is never shown in the notebook. I compared the supplementary Table_1.xlsx with the values the notebook prints for distance, P2P, depth, thresholds and spike counts, and they agree. Its 35th row is 2014_10_10_Pair2.0.
9. **[does not affect a conclusion]** Cell 14. A single 50 ms shift is weak as a noise floor for pairs with few spikes; 2014_03_26_Pair2.1 has 16 spikes and a control of 43.8 uV.
10. **[does not affect a conclusion]** M2 filter. The 5,000 Hz reading for the 128-channel pairs is supported: its median difference from Table 1 is 0.06 uV, against 0.74 uV at 14,250 Hz. The 14,250 Hz variant was reported throughout.

On the helpers in general: in synthetic tests, the JTA linearity shortcut (difference 3e-14), the P2P window (samples 34–93), `_stream_snippets` across chunk boundaries (exact match, edge spikes dropped correctly) and `peth_zero_bin` (a [-15, +15) sample bin) all behaved correctly.

### C. What I could not check, and what output would have let me

- **Reading (c) adjacency:** whether it matches `klustakwik_prb_generator.py`. Printing the generated graph next to the repository's prb output, or quoting the generator's source, would settle it.
- **fig5c sites:** which sites are Fig. 5C's blue and red traces. A per-site printout of subsample negative-peak times on a probe-map layout would allow comparison with the figure.
- **fig5e, channel 127:** where it sits on the map. Printing the group's (u, z) positions would show it.
- **test-pulse-nearest:** whether any ADC trace contains 25 mV, 20 Hz test pulses, for example at the start of a recording. An autocorrelation or step search on each ADC channel at 50 ms would have tested this cheaply.
- **DataSummary against Table 1:** a row-by-row printed comparison of all columns.
- **fig4d/e stability:** how the 0 ms counts depend on SpikeDetekt's remaining defaults. Counts on channels 13 and 18 under a different SD estimate or extraction window would show whether "largest channel" is stable.
