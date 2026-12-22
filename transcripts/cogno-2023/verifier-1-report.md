**A. Outcomes**

46 claims are in `cogno-2023.yaml`. The notebooks test 43. None is marked blocked; edf8bc, edf9b and edf12 have no cell at all. Only 7 of the paper's 15 oscillatory MEC sessions are recovered, so every claim built on those 15 sessions is judged on 7.

| claim | outcome | reason |
|---|---|---|
| cells-and-sessions | partially_reproduced | Session counts match exactly (27/25/19; mec cell 16). Cells: 3,274 in 7 sessions, 420–501 per session, against 6,231 and 207–520. The 484-cell example count was matched by choosing the session that gives it (B2, B3). |
| fig1b-example-primary-frequency | not_reproduced | Session 01-30, reading (a): 73.8% below 0.01 Hz but only 4.5% in 0.006–0.008 Hz; reading (b): 55.4% (cell 34). Session 01-29 (probably the real example) also fails on the first fraction: 88% (a), 81% (b). |
| fig1-oscillatory-cells-calcium | not_reproduced | W = 20 s: 2,314 of 3,274 cells (70.7%) against 91%; scaled to 6,231 cells this is 4,404, outside 5,691 ± 569. The fraction falls with W, as required. Reading (b) was not run. |
| fig1-primary-frequency-below-0p1 | not_reproduced | No cell at 0.1 Hz or above. Per-session maxima are 0.023–0.033 Hz against 0.0324–0.0627 Hz; only 1 of 7 sessions is inside (cell 38). |
| fig1ef-neuropixels-oscillatory-units | not_reproduced | 711 of 1,517 units (47%) against 683 of 879 (78%). The unit count is far off (B4). In 104638 only 17.7% oscillate, with the median peak at the lowest frequency bin. |
| fig2b-pca-sequences | not_reproduced | Recorded 0.91 and temporal shuffles 0 both pass. Circular shuffles score 0.82–1.0 under all 5 seeds and both readings (cell 40); the criterion requires below 0.72. |
| edf4a-lag-vs-correlation-sorting | not_reproduced | R² = 0.000 (p = 0.88) and 0.001 (p = 0.56) under readings (a) and (b), in session 01-30 only (cell 42). |
| edf4e-sortings-stable | partially_reproduced | All 7 sessions are above the cutoff in all three comparisons. The (ii) vs (iii) range is 0.11–0.60, outside the tolerance at both ends. Only 7 of 15 sessions. |
| edf5d-oscillation-score | not_reproduced | 7 sessions (Methods) or 8 (code) score ≥ 0.72; 12 or 10 fall between 0.27 and 0.72, so the scores are not bimodal. Mouse 59914 has no oscillatory session under the Methods reading. Without the mean-removal assumption every score is 0 (cell 11). |
| fig2f-neuropixels-sequences | not_reproduced | No reading reaches 0.72 in either session; the maxima are 0.64 and 0.55 (np cell 10). |
| fig2g-sequences | partially_reproduced | Durations pass (shortest 23 s, longest 507 s). 200 sequences in 7 sessions against 421 ± 42; per session 28.6 against 28.1. |
| edf9d-oscillation-bin-size | not_reproduced | Methods reading: minimum 4.6 s, maximum 17.6 s, mean 12.0 s against 3, 17 and 8.5 s. Example (01-30) 10.6 s against 15.12 s; session 01-29 gives exactly 15.12 s (cell 18). |
| fig2h-isi | not_reproduced | Main reading: 193 ISIs, 91.7% zero, longest 98 s. No reading meets all three numbers; code/window has longest 481 s but 77% zero (cell 24). |
| edf6c-event-rate-flat | partially_reproduced | Change of the session means is 8.8–12.6%, with 0 significant pairs. Per-session changes reach 21–41%. With 7 sessions no pair *can* reach the Bonferroni threshold (B7). |
| edf6f-duration-fixed-within-session | not_reproduced | Approach 1 gives p = 0.098 (0.09–0.10 across seeds; all readings p > 0.05). Approach 2 gives p = 0.013 (cell 30). |
| edf6g-duration-vs-cells | partially_reproduced | No correlation under the window readings (ρ = −0.005, p = 0.95). The SD readings give ρ ≈ 0.3, p < 0.001. Only 7 distinct cell counts. |
| edf6i-uninterrupted-epochs | partially_reproduced | The largest run is 23 only under code/window (35–37 under the other readings). Each mouse has an epoch over 120 s, but there are 3 oscillatory mice, not 4. |
| fig3a-locking-example | reproduced | 432 (smoothed phase) or 434 (raw) of 484 locked, within 458 ± 46; MI above bias in 484 of 484 cells (raw phase). Session 01-29 also gives 458 locked (cell 50 per-session %). |
| fig3b-locking-all | partially_reproduced | 84.7–86.0% locked, median 89–90% per session, signed-rank p = 0.016, all on 7 sessions. The count was compared only after scaling to 6,231 cells (B17). |
| edf7b-preferred-phases-cover | partially_reproduced | All 7 sessions cover the cycle under both phase readings. The claim is about all 15. |
| edf7c-h-ratio | partially_reproduced | Recorded above shuffled in 7 of 7; p = 0.00175 (the smallest p possible with n = 7). |
| edf7d-locking-relative-frequency | partially_reproduced | Example session: Z = 6.53, p = 6.6e-11 (paper 6.63). Across sessions: 7 of 7, p ≤ 0.009, under all 4 readings. Only 7 sessions. |
| edf7e-relative-frequency-quartiles | not_reproduced | Quartiles 0.16 / 1.18 under reading (a) and 0.81 / 1.42 under (b), against 0.52 / 1.08. |
| edf7h-participation-not-frequency | partially_reproduced | No difference with the primary frequency from reading (b) (p = 0.12 and 0.95). With reading (a) and the descending PI, the example session differs (p = 9e-4 and 7e-9). |
| fig3d-participation | reproduced | Descending sort: example range 0.29–0.86 (1 cell ≤ 0.36, 248 cells ≥ 0.72); session medians 0.52–0.74. |
| fig3fg-no-travelling-waves | partially_reproduced | All r between −0.03 and 0.03. Main reading: 16 of 200 significant, binomial p = 0.044, which is above chance. The code variant gives 15 (p = 0.078). The absolute-difference reading gives 37–41 (p < 1e-11). |
| edf8a-session-anatomy | partially_reproduced | Signed differences: phase 0 of 7, PI 1 of 7, largest \|r\| within tolerance. Absolute differences: phase 2 of 7, PI 3 of 7; seeds vary. |
| edf8bc-local-phase-similarity | blocked (other) | Not run, and no reason given. ROI centres (`stat.npy` `med`) are present and already loaded, so it is testable. |
| edf8f-centre-of-mass | reproduced | 2 of 200 below the cutoff (binomial p = 1), so not above chance. Note this is far *below* the 5% chance level (about 10 expected), unlike the paper's 21 of 421. |
| edf9b-pi-plateau | blocked (other) | Not run, and no reason given. It needs only the binary matrix and the PCA sorting, both present. |
| edf9gh-transitions | partially_reproduced | Forward transitions exceed backward and the shuffle in 7 of 7; Friedman p = 0.83. Only 7 sessions. |
| edf9i-sequential-activation | partially_reproduced | Recorded 0.65 is within tolerance. Shuffled 0.234 and ratio 2.80 are outside 0.27 ± 0.027 and 2.3 ± 0.23. k = 3–9 all p < 0.05 only when the 10→1 wrap is counted. |
| edf9j-sequence-score | not_reproduced | Oscillatory sessions 7 of 7; non-oscillatory 12 of 20 against 5 of 12. |
| fig4b-running-immobility | partially_reproduced | Running higher in 6 of 7 sessions, p = 0.047; running median 0.97 is within tolerance. Immobility median 0.91 (against 0.69 ± 0.069) and fraction of time in sequences 0.93 (against 0.73) are out (B5). |
| fig4c-immobility-epochs | partially_reproduced | Every length bin beats the shuffle (p ≤ 2e-4). Longest covered bout 302 s (232–284) and bouts over 25 s 52 (39.6–48.4) are out of tolerance. |
| fig4d-laps-per-sequence | partially_reproduced | 0.07 to 83.6 laps (0 completed laps) is within range. Median laps per session 802 against 624 ± 62; 7 sessions. |
| edf2a-behaviour-description | not_reproduced | Median speed 5.5 cm/s (against 0), 2 sessions with median 0 (against 4), running median 19.8 (against 7.8), bouts 1,100 / 1,102 (against 1,289 / 1,286). |
| edf2d-speed-distribution | not_reproduced | Medians differ by 11.0%, above the claim's 10% (cell 91); session bins 182,582 against 238,505 ± 23,851. |
| edf2f-speed-at-onset | reproduced | p = 0.99 (n = 197) and p = 0.65 (n = 17, against the paper's 70). |
| onset-in-running | not_reproduced | Ratios 0.33–0.40, the opposite direction from 3.1 and 2.8; only 15 onsets in total. |
| fig5g-no-sequences-pas-vis | partially_reproduced | Methods reading: no PaS or VIS session reaches 0.72, but PaS has score 0 in 9 sessions against 24 ± 2.4. Code reading: 3 PaS sessions reach 0.72. Neither reading reproduces edf5d, as the criterion requires. |
| fig5ab-pas-vis-single-cell-oscillations | reproduced | PaS 36.4%, VIS 91.0%, both binomial p ≈ 0, on the first session of each mouse (7 of 44 sessions). |
| edf11gh-pas-vis-sequence-score | not_reproduced | PaS 9 of 25 (against 7), VIS 7 of 19 (against 1). PaS fails at k = 6–7; VIS is significant at k = 3–5. |
| edf11j-vis-more-synchronous | partially_reproduced | Synchrony is higher in VIS (Z = 5.63, p = 1.8e-8). Co-activity is lower in VIS (Z = −2.48). |
| edf11l-speed-correlation | reproduced | VIS > PaS p = 1e-77; VIS > MEC p = 6e-62. MEC vs PaS goes the opposite way from the paper (reported only). Cell counts differ (PaS 7,753, VIS 7,846). |
| edf12-model-template | blocked (other) | The claim's data are elsewhere (model_final.m on GitHub); the notebooks have no cell for it. |

**B. Problems**

1. **[affects a conclusion]** mec cells 9, 11 and 40, `population_peak` / `score_from_hist` / `xcorr_peak_lags`: the session classification fails, and everything downstream runs on 7 of 15 sessions.
   - The score depends entirely on the author's per-window mean removal: without it every score is 0.
   - Circularly shuffled data score as high as recorded data, which suggests this implementation measures each cell's own periodicity rather than coordination across cells.
   - `xcorr_peak_lags` always subtracts the mean. That is not a pure rescaling, so it can move the argmax. The claim asks for the normalization to be run both ways; the uncentred (or 4×-downsampled, Neuropixels-style) version was never run.
2. **[affects a conclusion]** mec cells 0 and 14: the example session is probably misidentified. It was picked as the session that has 484 cells under the author's own SNR reading.
   - The paper (Methods, Autocorrelations, last paragraph) says the example session's cells peak at 0.0066 and 0.0075 Hz. Session 60584 2019-01-29 has 43% of cells in 0.006–0.008 Hz, an oscillation bin of 15.12 s (the Extended Data Fig. 9g value) and 458 locked cells. Session 01-30 has 4.5% and 10.6 s.
   - This affects fig1b, edf4a, fig2b, edf9d, the example-session parts of edf7d, edf7h and fig3fg, and the W rows of fig1.
3. **[affects a conclusion]** `osc.snr` / `select_cells`: the SNR > 4 selection is barely applied.
   - Cells with no noise point are kept (NaN SNR), and these are most cells in many sessions (e.g. 444 of 570 in 59911 2017-09-29; cell 3 `no_noise`).
   - SNR reading (a) is never shown, and the reading actually used was chosen because it reproduces 484.
4. **[affects a conclusion]** np cells 4–6, `mec_units`: 102335 uses all 1,030 MEC-probe units (good + MUA) where the paper uses 410, and 104638 uses 487 good units where the paper has 469. The notebook does not reconcile either count.
   - The paper says 102335 had fewer than 250 good units; the dataset has 361 on the MEC probe.
   - Only reading (a) of the primary frequency was run, and the peaks sit at the lowest frequency bin (0.0010 Hz).
5. **[affects a conclusion]** `identify_sequences`: the Methods rule "points of sustained activity were disregarded" is not implemented. Phase plateaus stay inside sequences, so sequences cover 82–100% of each session against the paper's 73%.
   - This inflates zero ISIs, the longest epochs and the immobility coverage.
   - It also starves the onset analyses (17 onsets, against the paper's 70).
   - Affected: fig2h, edf6i, edf6f, fig4b, fig4c, edf2f, onset-in-running.
6. **[affects a conclusion]** Readings the claims file requires were not run:
   - reading (b) of the primary frequency in fig1-oscillatory-cells-calcium (cell 36), fig1-primary-frequency-below-0p1 (cell 38) and fig1ef (np cell 8);
   - the per-sequence lap-counter reading in fig4d (cell 87, totals only);
   - the cross-correlation normalization in edf5d (see B1).
7. **[affects a conclusion]** Statistics at n = 7 (cells 28, 50, 54, 58):
   - a two-sided rank-sum on 7 against 7 cannot go below p = 0.00175, which is above the Bonferroni threshold of 0.0011, so edf6c's "no significant pair" holds by construction;
   - the across-session absence tests in edf7h have little power;
   - a signed-rank test with n = 7 has a floor of p = 0.0156.
8. **[affects a conclusion]** edf8bc and edf9b have no cell and no stated reason, although their data are loaded.
9. **[affects a conclusion]** cell 70, edf8a: the "signed" PI difference takes its sign from the order of cell indices, so it is arbitrary and the test has almost no power. The absolute reading gives 3 of 7 significant sessions.
   - The criterion's "2 or fewer" was derived for n = 15. At n = 7, 2 significant sessions has a point probability of 0.041.
10. **[affects a conclusion]** Claims file, edf11j: its reading of co-activity as the mean fraction of active cells per bin is close to fixed by the per-cell mean + 1.5 SD binarization (PaS 0.063, VIS 0.060), so it can hardly measure synchrony. The criterion's own wording admits this reading is not from the paper.
11. **[does not affect a conclusion]** cell 50: the locked count is compared with 5,841 only after scaling 3,274 cells up to 6,231. That scaling is the author's construction.
12. **[does not affect a conclusion]** cell 46: the locking null draws event bins with replacement (conservative), while the unused `osc.locking_test` draws without replacement. Cell 48 uses 200 MI-bias shuffles instead of 1,000.
13. **[does not affect a conclusion]** cell 83: the no-threshold variant counts running as speed > 0.5 cm/s; the Methods use > 0.
14. **[does not affect a conclusion]** cell 81: the clock-alignment check finds best lags of −14 to −29 s in the 60584 sessions, but with weak correlations. The data descriptor says tracking is triggered at imaging start, so the assumption stands.
15. **[does not affect a conclusion]** pas_vis cell 16: the MEC set for edf11l is 7 sessions, not the paper's 10. The VIS result is robust to this.

Synthetic checks (my runs):
- `epoch_shuffle_test` behaves as intended: 5% false positives on Poisson trains, 100% detection of a 0.0075 Hz modulation.
- On Poisson trains, reading (a) always peaks at the lowest frequency bin, 0.0009 Hz. That explains the low relative-frequency quartiles in edf7e.
- `identify_sequences` recovers 10 of 10 clean cycles. But a slowly drifting noisy phase gives 92% of time "in sequences" under both rules.

**C. What I could not check, and the output that would have let me**

- **Where 59914 and the other mid-score sessions fail:** per-session pass/fail for the population peak and for each of the 11 distance bins, plus scores computed with the uncentred cross-correlation.
- **Whether the example-session problem matters:** every example-session result rerun on 60584 2019-01-29.
- **The SNR selection:** cell counts under SNR reading (a), and with NaN-SNR cells excluded, for the oscillatory sessions.
- **The Neuropixels unit set:** unit counts per shank and quality, any contamination metric in the NWB units table, and how 410 could be arrived at.
- **Sequence identification:** the fraction of sequence time spent on phase plateaus, and sequence and ISI statistics with plateaus removed.
- **The missing readings:** the W = 20 s counts and per-session maximum frequencies under reading (b); per-sequence laps from the lap counter.
- **Archive check:** I queried the archive's file list: 837 files, 71 Suite2p sessions (one `Fall.mat` each, `stat.npy` present where the `.npy` files exist) and 2 NWB files. Nothing in it blocks edf8bc or edf9b. edf12 needs only the GitHub model code. The dataset holds no SNR values and no list of which Neuropixels units the paper used.
