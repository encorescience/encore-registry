**A. Outcomes by claim**

The claims file has 25 claims. The notebook tests 12 of them and treats 13 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| passive-properties | not_reproduced | Only Rin is within tolerance (1.211 ± 0.172 GΩ; cell 21). Cm is 11.56 pF; Rs is 19.9 MΩ under reading (a) and 31.6 MΩ under (b); fVC is 0.48–1.51 under every reading and formula. That is 1 of 4, and partial needs 2. Dropping the two leaky cells (a variant) gives 0 of 4, though each misses narrowly (Cm 7.25, Rin 1.415). |
| spike-shape | reproduced | Reading (b), n = 9: half-width 0.913 ms and amplitude 35.13 mV, both within tolerance. Reading (a), n = 8: 0.909 ms and 37.71 mV (cell 25). |
| supp-table45-features | partially_reproduced | At most 6 of 9 values are within tolerance under any reading (cell 35). Three always fail: spontaneous Vm (−44.1), 16 pA half-width (0.78 ms, or NaN from eFEL) and 16 pA frequency (91.3 Hz). |
| spontaneous-firing | partially_reproduced | The 10 s mean, 25.07 Hz, is within 24.2 ± 2.1. Two of the 9 cells (2.6 and 53.2 Hz) fall outside 14.4–39.6 Hz (cell 27). |
| fig2b-isi-peak | not_reproduced | The three readings give 93.8, 80.0 and 18.5 ms, all outside 45.4 ± 3.5. The pooled histogram has several maxima (cell 29). |
| fig2c-no-amplitude-threshold-correlation | reproduced | Pearson per cell: p = 0.065 under (a), n = 8, and p = 0.60 under (b). This is fragile: Spearman under (a) gives p = 0.037, and within every cell r runs from −0.42 to −0.88 (cell 31). |
| fig3a-sag-rebound | reproduced | Sag in 5 of 5 cells and rebound in 5 of 5. The pre-step window is the 228 ms the sweeps hold, not the criterion's 1 s. Rebound is 4 of 5 against each cell's gap-free rate, which still passes (cell 37). |
| fig3b-sag-delay-isi | partially_reproduced | Under (s1) the sag is 6.59 mV, outside 10.3 ± 2.0. Delay (18.85 ms) and first ISI (20.80 ms) are within. Neither correlation is significant (p = 0.31 and 0.52; cell 39). |
| fig3d-fi-slope | not_reproduced | The slope is 3.75–3.76 Hz/pA under all four readings, against 2.79 ± 0.28, although R² > 0.9 (cell 41). |
| fig3d-pause-increases | reproduced | Spearman ρ = 0.53 (p = 0.006) under (a) and 0.51 (p = 0.009) under (b). The 20 pA pause (698 ms) is longer than the spontaneous ISI (80 ms) (cell 43). |
| fig4-epsc-facilitation-depression | partially_reproduced | Facilitation and depression hold at every frequency under both base readings. The floor fails under (a) and the ranking fails under (b) (cell 45). The pass under (a) and the size of the mean facilitation come from noise-level denominators (problem 1). Without Subject15, ranking and floor both fail, so the outcome is still partial. |
| fig6b-burst-delay | not_reproduced (weak) | On the single 10-pulse sweep the three readings give delays of 12.2, 20 and 20 ms, all outside 50 ± 20 (cell 47). The result rests on one sweep and on a −30 mV threshold. At the claims file's −20 mV, no spikes are detected at all. |
| fig6a-burst-frequency-increase | blocked (data_missing) | I agree. The archive's file list has one 10-pulse, 100 Hz EPSP sweep, so the paired test cannot run. For that one cell, reading (b) gives +147.7%, which is within 154.5 ± 40.5. Readings (a) and (c) give about +350%. |
| fig4b-model-stp-fit, model-matches-pacemaking, model-matches-hyperpolarization, model-matches-fi, supp-table45-model-amplitude | blocked (data_missing) | I checked the archive's file list through the EBRAINS API. It has 74 objects: ABF files, a descriptor and a licence. There are no model outputs. |
| morphology, fig5c-gain-curves, fig6cd-sc-gain-sigmoid, fig7-nmda-gaba-regulation, fig8-sc-low-pass-pc, fig8-sc-sc-band-pass, fig8-pause-and-delay | blocked (data_missing) | The file list has no reconstructions or circuit models, so no part of these claims can be tested from the archive. |

**Where the claims file misreads the paper.** For fig6b, the criterion assumes a PSTH over sweeps and averages over cells. The Fig. 6B legend says the histogram shows "the time course of the SC burst shown in A", which is a single example cell. Testing one cell is therefore consistent with the paper.

**B. Problems**

1. **[affects a conclusion]** `epsc_amplitudes` and cell 45 (fig4).
   - The mean curves are dominated by cells whose first EPSC is near the noise level. Subject15's first EPSC is 2.8 pA at 200 Hz and 9.6 pA at 100 Hz, against a noise SD of 3.6 pA. Subject08's is 6.0 pA under base (b) at 50 Hz.
   - This produces ratios up to 86 and negative values. The (a) ranking "True" (22.3 > 5.1 > 3.2) depends on Subject15.
   - Without Subject15, mean facilitation is about 1.3–1.7, the floor fails at 100 and 200 Hz, and the ranking fails.
   - Subject06 ("artefact-dominated", ±4.8 nA) shows flat ratios near 1 and −4.57 at the last pulse. That is artefact, not EPSC, yet it is in the main analysis.
   - The outcome is still partial, but "strong facilitation" is not supported.
2. **[may affect a conclusion]** `stim_times` and `epsc_amplitudes`.
   - On a synthetic square artefact, `stim_times` returned the trailing edge, 9 samples late. Base reading (a) then averaged over the artefact and gave 1462 pA where the true value was about 80 pA.
   - In the real data, detected onsets sit 0.26–0.44 ms after the epoch, and some vary by 0.2 ms (EPSP stimuli at 178.3 and 228.3 ms).
   - The 1 ms blanking also cut the peak of a synthetic EPSC peaking at 0.67 ms (76 measured against 81).
   - Neither problem is checked against the real traces.
3. **[does not affect a conclusion]** `second_peaks` (cell 29). Adjacent maxima at 39.5 and 41.5 ms are counted as separate peaks, so the single-peak test fails on bin noise. The values fail anyway.
4. **[does not affect a conclusion]** Cell 29, and cell 27's variant. The variant keeping only the 7 cells inside the 14.4–39.6 Hz range uses another claim's range to select cells after the fact. It brings fig2b readings (a) and (b) within tolerance (42.4 and 43.7 ms), so it must not count towards the outcome.
5. **[does not affect a conclusion]** Cell 47.
   - The −30 mV threshold is the author's departure from the claims file. It is stated, and it is needed because no spike crosses −20 mV.
   - The sweep's spikes peak at −16 to −25 mV, while the same cell's gap-free spikes reach about +6 mV. This suggests a degraded recording.
6. **[does not affect a conclusion]** `passive` and cell 21.
   - Cm depends on the window: 11.6 pF with the 10–20 ms steady state, 14.2 pF with the steady state at the end of the pulse. Subject12 (Rin 59 MΩ, holding current −329 pA) is in the main set.
   - The 10 ms charge window truncates slow components with τ up to 6.4 ms.
   - Fast τ values of 0.04–0.05 ms are at or below the 0.05 ms sample interval.
   - On a synthetic transient, `passive` recovered τ, Rin and Rs, with Cm 3% low (6.79 vs 7.0 pF).
   - Neither window reproduces, so the outcome stands.
7. **[does not affect a conclusion]** Cell 23 and `SPIKE_THRESHOLD`. Mean spike peaks are −8 mV in Subject01 and −11 mV in Subject16, so spikes peaking below −20 mV are missed. How many is never measured.
8. **[does not affect a conclusion]** `efel_features`. eFEL returns NaN half-width for all five 16 pA steps and NaN amplitude for Subject03-B, with no explanation. eFEL interpolates by default, so 4 kHz sampling alone does not obviously explain it. The eFEL version is not printed.
9. **[does not affect a conclusion]** Cell 8. The holding current of the gap-free files is never checked against the criterion's 0 pA; only the CC step files are checked. The two range outliers are Subject05 (2.6 Hz) and Subject07 (53 Hz).
10. **[does not affect a conclusion]** Cell 35. "Within either" pools quantities across readings, but full reproduction requires one reading. The partial verdict is unchanged.
11. **[does not affect a conclusion]** Cell 45. Subject14's traces at the same frequency (the 200 Hz files 007, 016 and 032, recorded 15:30–15:38) are averaged without checking that they were recorded under the same condition.

**C. What I could not check, and which output would have let me**

- **EPSC artefact handling:** a plot of each EPSC trace with the detected stimulus times, base windows and peak windows overlaid, and each cell's first-EPSC amplitude against its noise level.
- **fig4 without the unreliable cells:** the fig4 summary recomputed under a signal-to-noise rule stated in advance.
- **Gap-free holding current:** the DAC holding level of each gap-free file.
- **Missed spikes:** gap-free spike counts at −30 mV, or with a dV/dt rule, set beside the −20 mV counts.
- **eFEL:** its version, and the reason for each NaN.
- **Passive fits:** the averaged IV transients with their fits, and the ABF header fields showing whether whole-cell or series-resistance compensation was on.
- **Data descriptor:** I did not download it beyond the lines the notebook prints.
- **ModelDB 2018019:** the notebook's statement that it holds one morphology and one parameter set is unverified, since I was limited to the EBRAINS API. If true, the model-matches-fi slope (2.13 Hz/pA) and similar claims could be partly tested for a single model by running its simulation.
