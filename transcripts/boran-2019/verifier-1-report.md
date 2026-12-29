## A. Outcomes

These are my own readings of the notebook outputs. "Provisional" means a problem in part B could change the outcome.

| Claim | Outcome | Reason |
|---|---|---|
| behavior-accuracy-set-size | reproduced | IN 90.3, OUT 93.1, set sizes 98.4/90.5/85.1%. F(2,72) = 37.28 is inside 40.25 ± 4.03, P = 0.0002. There are 37 sessions, not 36. |
| behavior-capacity | reproduced | Reading (c) gives K = 6.67 (6.8 ± 0.68). The other three readings (5.53, 6.01, 4.71) miss. |
| behavior-rt-workload | reproduced | 1676 trials; slope 47.0 ms (i) and 48.7 ms (ii); P = 0.0002. |
| behavior-rt-correct-incorrect | reproduced | 1.361 against 1.894 s, P = 0.0005. The paired reading agrees. |
| electrode-labels-gin | reproduced | 502 of 502 contacts match, with identical labels and 0 mm coordinate difference. |
| neurons-recorded | partially_reproduced | All four exact counts fail (1487 total; 640/421/398). The per-session mean over sessions with units is 51.3 (paper 51). |
| spike-sorting-quality | partially_reproduced | Rate 2.57 Hz and ISI 1.75% are within tolerance. SNR 5.34 is outside 3.28 ± 1.56 in both readings, so the "all three" rule fails. |
| fig2b-maintenance-neurons-hippocampus | reproduced | Hippocampus 20.0% (a) or 20.5% (b), the highest area. Chi-square 45.6 or 47.9; count above null at P = 0.001. |
| fig2c-load-dependent-maintenance-neurons | reproduced | Unpaired selection with t test: 22 neurons, P = 0.001; entorhinal P = 0.32, amygdala P = 0.12. In the other three selection/test combinations amygdala is also significant. |
| fig3e-probe-neurons-entorhinal | reproduced | Window (b), unpaired: entorhinal highest, 44 neurons, chi-square P = 0.0002, above null. Chi-square is 13.8, not 23.2. |
| fig3-probe-onset-not-movement | reproduced (literal, fragile) | Holds only for probe neurons selected with window (a): 7.72 against 6.04 Hz, P = 0.0005. See B10. |
| fig3-probe-neurons-few-task-specific | partially_reproduced | IN/OUT count is 8 in one reading (b/paired, 0–2 s). Workload count is 4 to 8 everywhere, never 0 to 2. |
| fig4a-dpca-workload-separation | not_reproduced (provisional) | 32.2% and 64.3% against 44.7% and 79%. Set sizes 6 and 8 do not separate from shuffled data (P = 0.68). See B2, B3, B4. |
| fig4b-speed-lowest-maintenance | partially_reproduced (provisional) | Maintenance is lowest (P = 0.0005), but retrieval is highest, not encoding. See B2. |
| fig4c-distance-largest-maintenance | reproduced (weak) | 2000 runs: 7.67 against 7.49, P = 0.0005, largest period. With 200 runs, P = 0.74 (a) and 0.04 (b). |
| fig4d-encoding-decodes-correct | not_reproduced | Hippocampus 51.4%, P = 0.47. The Gaussian and unnormalized variants also fail. |
| fig4e-maintenance-decodes-workload | reproduced | Hippocampus 81.4%, corrected P = 0.048. Entorhinal 0.53, amygdala 1. |
| fig4e-workload-decoding-leave-one-subject-out | reproduced | 71.6 to 81.4% (a); 71.4 to 81.8% (b). |
| fig4e-maintenance-neurons-carry-workload | reproduced | Maintenance neurons only: 81.8% (+0.5 points, corrected P = 0.048). Without them: 71.6%. |
| fig4e-no-decoding-6-vs-8 | reproduced | 57.7%, P = 0.16. |
| fig4f-retrieval-decodes-response | not_reproduced | No single area is significant (raw P 0.14 to 0.22). All neurons reach 80%, below the 81% bound, and corrected P passes in only 1 of 8 runs. |
| figs3d-hippocampus-loadings | reproduced | Hippocampus is above entorhinal at 197 to 200 of 200 ranks and above amygdala at 200. The "first three ranks" exception in the statement is not seen. |
| fig5-subject1-eeg-power-workload | partially_reproduced (provisional) | Subject 1 holds at Pz and Fz in every reading. Two to four other subjects show increases, but at electrodes the criterion does not name (B5). |
| fig5-subject1-hippocampal-power-workload | reproduced | PHL 7.5–9.5 Hz, P = 0.033. All trials: 7.5–10 Hz, P = 0.010. One reading gives 0.061 and then 0.046 on a rerun. |
| fig5-subject1-neurons-workload | partially_reproduced | Significant clusters cover encoding and maintenance, but there are 14 or 15 neurons, not 5. |
| fig5-subject1-plv-hippocampus-pz | partially_reproduced | PHL–Pz passes the maintenance, workload, topography and Fz tests. The maximal pair is PHL–O2 or PHL–F7, not Pz. |
| fig6-plv-all-subjects | partially_reproduced | 9 of 9 are significant, but no reading has both median band limits in tolerance. |
| tables1-plv-per-subject | not_reproduced | 0 of 9 match in every reading. |
| fig6-plv-workload-eight-of-nine | partially_reproduced | 5, 7, 5 and 8 subjects count. The reading with 8 has medians 10.75 to 11.0 Hz and a range up to 34 Hz. |
| fig6-plv-maintenance-over-encoding | not_reproduced | 4 to 6 of 9 in all eight combinations. |
| fig6-power-unchanged-individual-band | partially_reproduced | iEEG holds in all four readings (5 to 8 of 9). EEG holds in one (6 of 9) and fails in three (4 of 9). The criterion has no partial outcome and does not say how to combine readings. |
| fig6i-plv-posterior-gradient | not_reproduced | 31 pairs, not 34. R² is at most 0.045, and both tests have P > 0.13. |
| fig6i-no-left-right-difference | reproduced | P = 0.33 to 0.78. |
| soz-plv-no-difference | reproduced | All 16 tests have P ≥ 0.12. Power is low for the nine-pair reading (4 against 5). |
| hfo-rates-unaffected | blocked (methods_underspecified) | See the archive check below. |
| sfc-maintenance-over-encoding | partially_reproduced (provisional) | LFP: maintenance is above encoding in 26 or 27 of 27 bins. The iEEG part fails (up to 41% of neurons), and N is 73, not 94. See B1. |

**Archive check for the blocked claim.** The API lists 37 NWB assets (107 GB), all with `ElectricalSeries`. The notebook's own output shows 2 kHz iEEG for every session, so data are not the obstacle. The missing piece is the detector of reference 27, a published paper the claims file says was not read. With that detector, both comparisons in the criterion could be run on the stored 8 s trials. Nothing can be tested without choosing a detector.

## B. Problems

1. **[affects a conclusion]** The spike-field test is biased towards maintenance (`ppc2`, `spike_phases_setup`; SFC notebook cell 9).
   - `ppc2` drops a spike if its window leaves the trial at any frequency, including 1 Hz. On synthetic data, encoding keeps 75% of time points at 3 cycles and 25% at 5 cycles. Maintenance keeps 100% and 75%.
   - With identical rate and coupling in both periods, I got 82% against 58% significant at 3 cycles, and 70% against 25% at 5 cycles. That is the direction of the claim.
   - The function is also not P-hat-2. It pools spike pairs across trials, which is P-hat-1. On unequal trial counts it returned 0.441, equal to my reference PPC1; PPC2 was 0.365.
2. **[affects a conclusion]** The dPCA smoothing pads with zeros at the trial edges (main cell 78, regions_b cell 23, `np.convolve(..., mode="same")`).
   - A flat rate falls to 52% at the first and last bins.
   - For constant-rate noise neurons, this raised fixation speed from 0.76 to 1.75, while maintenance stayed near 0.7. It also raised the variance explained by three components from 9% to 17%.
   - "Maintenance slower than fixation" in fig4b, and the fig4a variances, cannot be trusted. Retrieval (0 to 1 s) being faster than encoding is less exposed.
3. **[affects a conclusion]** The dPCA kernel width is an assumption tested at one value (cell 78, SD 167 ms).
   - The paper says only "a window of 1000 ms with a Gaussian kernel".
   - On a synthetic population, explained variance (3 and 15 components) went from 40/60% at SD 167 ms to 48/71% at 250 ms and 60/89% at FWHM 1000 ms. The paper's 44.7/79% could depend on this choice.
4. **[affects a conclusion]** The fig4a angle test is degenerate (cell 78, `angles`).
   - It uses the second and third components by variance, and one of them is always a time component. That gives 0/180/180 by construction.
   - Fig. S3b says dPC2 and dPC3 are both stimulus-dependent, so the first two set-size components should be used.
   - The criterion's cross-validated lambda was also replaced by a fixed 1e-2.
5. **[affects a conclusion]** The fig5 EEG test for subjects 2 to 9 uses the wrong electrodes (cell 50). The criterion names the table S1 electrodes (F3, F3, F3, P3, O1, O1, O1, O1). The notebook uses its own maximal-PLV electrodes, almost none of which match. Cell 42 shows that all the table S1 electrodes are deposited.
6. **[affects a conclusion]** The SFC notebook keeps only hippocampal neurons (cell 5). The criterion says "maintenance neurons of fig2b", and fig. S6b says "all maintenance neurons" (N = 94). This may explain the 73.
7. **[affects a conclusion]** Hippocampal iEEG channels are chosen by electrode name (AH/PH), while units use the tip label (`_load_signals`).
   - Cell 7 shows hippocampal tips on 05 AL, 06 AR, 06 ECL and 08 AR, and a fusiform tip on 02 AHR.
   - Swapping these would give 34 channels, the paper's count. That is suggestive, not proven. Every PLV claim depends on this set, and no label-based reading was run.
8. **[affects a conclusion]** The PLV taper handling is open, but the alternative was run only for pair selection (cell 40). Per-taper PLV gives Pz at 10.5 Hz for subject 1 and O1 at 7.5 Hz for subject 7, both exactly table S1, although its PLV values are far lower. It was not carried into the workload, encoding, power or gradient claims.
9. **[does not affect a conclusion]** The PLV tests are close to uninformative at the subject level, and no chance rate is printed.
   - On unrelated noise (40 trials), 70% of single pairs had a "significant" bin in 4–30 Hz. The workload test was positive in 45% of runs for a 7.5 Hz band.
   - "9 of 9 significant" is therefore expected by chance. Several selected bands sit at 29 to 38 Hz, outside theta-alpha.
10. **[affects a conclusion]** fig3-probe-onset depends on circular selection (cell 32).
    - It holds only for neurons chosen for high firing 0 to 1 s after the probe.
    - With the fig3e reading that reproduced (window b, unpaired), P = 0.33 for window (a), and the button-aligned peak is higher for window (b) (P = 0.014).
    - Only 55 to 59% of button-aligned windows are covered in the 0 to 1 s reading.
11. **[does not affect a conclusion]** The unit shortfall is not explained (cell 22).
    - The 28 left-out FuG units plus 421 make 449, exactly the paper's entorhinal count.
    - The remaining gap is 36 hippocampal and 3 amygdala units, 39 in total. That would fit one missing sorted session.
    - A reading with FuG as entorhinal was not run for any region claim.
12. **[does not affect a conclusion]** Decoding used 100 runs and 250 null runs instead of 500 and 500. The smallest corrected P is 0.0478, so a single null exceedance removes significance. The notebook states this.
13. **[affects a conclusion]** fig4f was run only with z-scored features. The unnormalized reading is missing, and the all-neuron median (80%) is one point below tolerance. The area failures make a full reproduction unlikely.
14. **[does not affect a conclusion]** The fig3e null uses 500 repetitions, not 1000, and t-distribution P values (98.7% agreement).
15. **Claims file, reported and not corrected:**
    - **[affects a conclusion]** It defines the individual band as the significant PLV bins (Results). Methods, Phase-locking value, gives that name to the workload-difference band and says further analysis used it. This should be an open reading for the encoding, power and gradient claims.
    - **[does not affect a conclusion]** fig2c lists 15 ± 1.5% as expected but never judges it. The reproducing reading gives 17.9%.
    - **[does not affect a conclusion]** figs3d does not judge the first-three-ranks exception.

**Checks that passed.** The decoder sits at chance without signal (0.53) and with scrambled labels (0.51), and scales on training data only. `perm_t` had a 5.8% false-positive rate, and the one-direction `cluster_test` 2.3%.

## C. What I could not check

- **Real effect of B1.** Add the number of spikes kept per period, true PPC2, and the results with spikes excluded per frequency and counts matched.
- **Real effect of B2 to B4.** Add fig4a to fig4c with edge-corrected smoothing, at least two kernel widths, and angles from the first two set-size components.
- **Table S1 pairs.** Add the PLV spectrum, workload test and encoding test at the paper's own electrode and hemisphere, and the EEG power test at those electrodes.
- **Channel set.** Add the tip label of every depth electrode, including those without units, and the PLV claims with label-based channels.
- **SFC population.** Add the count of maintenance neurons with at least 100 spikes over all areas.
- **Missing units.** Archive metadata confirm that 8 of the 37 files list no `Units`. I did not check whether the G-Node files hold units for those sessions; a per-session count from them would settle it.
- **SNR.** The paper does not define the noise SD, so I cannot say whether 5.34 reflects the data or the definition.
- **Not re-run.** I did not run the notebooks or open any NWB file. Real-data numbers come from the saved outputs, and the helper tests used synthetic data only.
