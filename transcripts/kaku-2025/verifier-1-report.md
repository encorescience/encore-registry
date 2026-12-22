**Verifier report: Kaku, Liu et al. 2025 on DANDI:001619 (0.251027.1953), round 1**

The claims file has 48 claims. The archive API confirms 335 `behavior+core` NWB files from 31 VGAT-ChR2 mice in 173 sessions. The variables are BehavioralTimeSeries, ProcessingModule and Units. There is no optogenetics, video, cue or rat data.

### A. Outcomes

| claim | my outcome | reason |
|---|---|---|
| code-dataset-link | reproduced | Cell 19: every input path is present, and 20,109 units pass get_good_units (−0.9% of 20,300). |
| fig1d-lick-breath-frequencies | partially_reproduced | Cell 25, reading (b): licking 6.07 Hz (3.77–8.40) and breathing 4.19 Hz are within tolerance, but the breathing range 2.41–6.39 is outside it. Under reading (a) the licking mean is 26.96 Hz, inflated by tongue-detection flicker (#4). |
| fig1f-inspiration-between-licks | not_reproduced | Cell 27: 26.41% of inspirations inside bouts fall within a protrusion, above the 5% limit, and no session has none. No chance level is given (#5). |
| fig1g-lick-delayed-before-slow-breath | partially_reproduced | Cell 29: across sessions the mean is +21.7 ms, p = 0.00061, n = 70. 4 of 20 mice have a mean ≤ 0 (by mice, p = 0.19). |
| fig1f-licking-mode-switch | not_reproduced | Cell 31: the inter-breath interval rises in 116 of 117 sessions, but the latency medians (132.6, 91.8, 81.6, 108.8 ms) differ by 62%, against the 20% limit. |
| fig1i-breath-delayed-before-slow-lick | reproduced | Cell 33: across sessions +10.2 ms, p = 1.4e-9 (by mice p = 0.00076). |
| ed1-unidirectional-models-fail | blocked (other) | Not run "in the time of this run". The inputs are derived from data the notebook already has, so this was testable. |
| ed2-rats-similar | blocked (data_missing) | The archive has no rat data. |
| ed1bc-licks-pause-at-swallows | not_reproduced | Cell 35: the 0–100 ms lick probability is higher after swallows (0.0308 vs 0.0212) and lower in only 4 of 90 sessions. The pooled histogram shows a pause from −80 to +20 ms instead (#6, #3). |
| fig1k-rhythms-follow-swallow-at-fixed-latency | reproduced | Cell 38: the latency difference is smaller than the cycle −1 difference for licks and breaths under both O5(a) and O5(b). |
| fig1l-lick-interval-preserved | not_reproduced | Cell 39: under O5(a) Δ(1,−1) = +120.5 ms, p ≈ 0. |
| fig1l-lick-cycle-prolonged | reproduced | Cell 40: under O5(a) Δ(0,−1) = 33.45 ms, p ≈ 0 (expected 33.3 ± 3.3). |
| fig1n-breath-interval-preserved | reproduced | Cell 41: under O5(a) p = 0.227 (paper 0.225). |
| fig1n-breath-cycle-prolonged | reproduced | Cell 42: under O5(a) 47.96 ms, p ≈ 0 (expected 48.0 ± 4.8). |
| units-count | partially_reproduced | Cell 21: the total (20,109), per-probe mean (60.0) and mice (31) match. CB 3,997, P 2,542 and MY 8,936 are outside tolerance, and there are 335 insertions, not 339 (tolerance 0). |
| region-spike-rates | not_reproduced | Cell 23: CB (21.3) and MY without VNC (10.9) are within tolerance, but VNC is 27.3–29.1 against 38 ± 3.8 under every reading. The ordering CB, VNC > MY holds. |
| fig2-licking-breathing-tuned-counts | partially_reproduced | Cell 44: the counts are within tolerance only for V3(a)/code-scheme with order 4 or 5. They fail under V2(b) and under V3(b). Both/lick ≤ 0.057 and both/breath ≤ 0.196 under every reading. |
| fig2-swallow-modulated-counts | not_reproduced | Cell 46: no combination is within tolerance (for example 281/216/87 against 427/175/55). |
| fig2f-breathing-units-location | blocked (methods_underspecified) | Cell 49: near preBötC is 3 of 13 units, p = 0.047, under order 4/V3(a) and order 5/V3(a). It gives p = 0.2 under order 2/V3(a) and order 4/V3(b), so the readings disagree. Posterior ventral IRN is significant under all readings. |
| fig2g-licking-units-location | reproduced | Cell 50: XII, V and IRN are p ≤ 3.7e-7 under all readings, and the pons is 19.4% licking-tuned. |
| fig2h-swallow-units-location | not_reproduced | Cell 51: only IC and NLL are significant, 2 of 5 regions at both distances. |
| ed6e-swallow-latencies | reproduced | Cell 52: V+IRN median −1 ms, IC+NLL +18 ms, Mann-Whitney p = 1.2e-5. The lead is marginal. |
| ed7-glm-separate-clusters | blocked (other) | Not run. 3D jaw and tongue tracks, airflow and spikes are all in the files, so this was testable. |
| ed7g-cae-better-than-features | blocked (data_missing) | There are no raw videos in the archive. |
| ed7h-prebotc-exception | blocked (data_missing) | Same as ed7g. |
| ed8bc-prebotc-inspiration-phase | not_reproduced | Cell 54: only 2 units, Rayleigh p = 0.14. A Rayleigh test on 2 units cannot reach p < 0.05, so this follows from the region definition (#1). |
| ed8e-licking-units-protrusion | reproduced | Cell 55: 70–71% of 901–930 units are within π/2 (chance 50%). |
| ed8i-ipsilateral-lick-selectivity | blocked (other) | The notebook's reason, "lick direction not recorded", is wrong. O9 computes the angle from tongue and jaw tracking, and `3D_tracking/tongue_bottom` exists (cell 19). Not run. |
| ed4c-licking-map-insensitive-to-sorting | reproduced | Cell 57: 2,366 units (expected 2,223 ± 222), Spearman ρ = 0.93, p = 5.6e-14. |
| fig3a, fig3b | blocked (data_missing) | The outside anatomy (Takatoh et al. 2021) has no identifier. |
| fig3ce, fig3dfh, ed10, fig4b, fig4c, ed11b | blocked (data_missing) | The archive has no photostimulation or cued-task data. |
| fig4e-licking-units-anticipate-breath | reproduced | Cell 60: positive with p ≤ 0.03 under every O1/O2 reading. O2(b) rests on 2–13 units from 1–2 recordings. |
| fig4f-breathing-units-anticipate-lick | blocked (methods_underspecified) | Cell 61: O2(a) is positive (p = 9.5e-8), but O2(b) has n = 1, so it cannot be tested. |
| fig4d-simultaneous-recordings | blocked (data_missing) | ED Fig 12c and the Fig 4e legend ("Same as b") place these recordings in the cued task, which is not in the archive. On the notebook's proxy: 2 recordings, 2 mice (cell 59). |
| fig4g-licking-breathing-pairs-correlated | blocked (data_missing) | Same reason as fig4d. The proxy has 18 or 4 pairs; taken at face value it would count as partial (cell 63). |
| fig4g-symmetric-lags | blocked (data_missing) | Same reason. The proxy fails the ≥ 1/4 rule with 10 ms bins (3 of 18). |
| ed12c-correlation-without-licking | blocked (data_missing) | There are no cued-task baselines or Go cues. |
| fig4h-fewer-correlations-outside-oscillator | blocked (data_missing) | Same as fig4d. The proxy gives p ≥ 0.19 or NaN (cell 65). |
| fig5b, fig5c, fig5e, fig5f | blocked (data_missing) | The cued task and photostimulation are not in the archive. |

### B. Problems

1. **[affects a conclusion]** `near_prebotc` / `above_amb`, cell 48. The AMB region is built from the positions of the 63 units the files label AMB: |ML| 1320–1500 µm and "ventral" meaning deeper than the deepest AMB unit (6760 µm). The O3 reading in the claims file uses the AMB structure's own extent, which the Allen annotation volume gives directly. This proxy leaves 13 quality units "near preBötC" in the whole dataset. That box decides fig2f, ed8bc, fig4e/f O2(b) and the proxy results for fig4d/g/h.
2. **[affects a conclusion]** Cells 59–65. Fig4d/g/h are tested on the dandiset's multi-directional sessions. ED Fig 12c, and the claims-file header itself, place the simultaneous recordings in the cued task. The notebook never checks whether they are in the archive. This is also a claims-file issue: its criteria ask for these tests on data the paper says came from elsewhere.
3. **[affects a conclusion]** Cells 7–8. The clock check only covers spikes against jaw video; airflow against video is never checked. Two outputs fit an airflow–video offset: the lick pause sits at −80 to +20 ms around swallow onset (cell 35), and 26% of inspirations fall inside a protrusion (cell 27). Either finding would also fit real behaviour, so the effect on fig1f-inspiration, fig1f-mode-switch latencies and ed1bc is uncertain.
4. **[affects a conclusion]** `movement_timing` / `detect_swallows`. `tongue_on_all` is not debounced. There are 285,579 intervals above 20 Hz or below 1 Hz, and mice DL028–DL035 have mean "lick" rates of about 37 Hz (cell 25). DL023 and DL028–DL035 have no session with ≥ 20 swallows (cell 35, by-mouse list), probably because the detector's 3.5–13 Hz lick-frequency rule fails on flicker. This may bias the samples for fig2-swallow-modulated-counts, fig2h, ed6e and fig1l/n. Flicker also enters ed1bc's onset histograms.
5. **[does not affect a conclusion]** Cell 27. The notebook reports no chance level (tongue duty cycle within bouts, or shuffled inspiration times), so 26% cannot be read against random timing. The 5% criterion still decides the outcome.
6. **[affects a conclusion; claims-file issue]** ed1bc criterion. The 0–100 ms window after onset misses the pause the data show (−60 to 0 ms in 20 ms bins). The detector also requires a lick within 0.25 s after the airflow peak, which biases that window towards licks.
7. **[affects a conclusion]** ed1, ed7 and ed8i are marked blocked although the data to test them are present; ed8i's stated reason is wrong.
8. **[does not affect a conclusion]** `tuning`, V3(a) and the code variant cannot tell tuned from untuned units. In my synthetic test with 60 spikes at uniform phase, 45% of units had curve-fit MI > 0.6 and all of those got p_a < 0.001, against 0% under V3(b). The five seeds also give identical V3(a) counts. So V3(a) counts are just MI > 0.6 counts. Order 4/V3(a) is the only tuning reading for swallow-claim overlaps and fig2h.
9. **[does not affect a conclusion]** Cell 21. Fibre-tract units are left as "other": arb (1,220), sptV, icp, mcp, scp, ll. Counting arb as cerebellum gives CB = 5,217, inside tolerance, but P and MY stay outside. 976 units have no region because of histology length mismatches in 19 files.
10. **[does not affect a conclusion]** `process_session`, ed8e. Protrusion is measured as 2D bottom-view distance, while the criterion says 3D. The notebook does not state this as an assumption.
11. **[does not affect a conclusion]** `peak_diff_lick_unit`. The primary reading takes the 40 cycles nearest the median, the author's reading of the code; the claims header says the 40 fastest and 40 slowest. The header's reading is run only for O1(a)/O2(a), where it agrees (+65.2 ms).
12. **[does not affect a conclusion]** `xcorr_shuffle` is correct on synthetic input: it matches direct correlation and the trial-shifted version, and positive lag means the breathing unit lags. It uses 50 shifts rather than all, and the Bonferroni reading uses a normal approximation.
13. **[does not affect a conclusion]** Frame offsets. `tl[1::1]` and `x[w::w]` put behaviour times 1–2 frames early relative to spikes, so swallow-aligned `peak_t` is about 3.4 ms late. Correcting this would make ed6e's lead larger.

### C. What I could not check, and the output that would settle it

- **Paper's code:** `process_mat.py` is not available here, so I could not confirm the ports. That covers the cycle-1 handling in `swallow_intervals`, the nearest-median cycle choice and the swallow detector. Needed: the code excerpts quoted beside each port.
- **Airflow–video alignment:** needed is a lick-triggered average of raw airflow per session, or an independent sync check.
- **fig1f-inspiration:** needed are the protrusion-duration distribution and the inside fraction for inspirations shuffled within bouts.
- **Flicker and swallows:** needed are swallows per mouse and the within-bout share of tongue intervals above 20 Hz per mouse.
- **fig1l Δ(1,−1) = +120 ms:** needed is the distribution of cycle 1, including the share above 1/3 s and of bout ends just after a swallow.
- **O3 region:** needed is the count of units near preBötC using the Allen annotation-volume extent of AMB.
- **Simultaneous recordings:** needed is any per-session task or protocol field in the NWB files that would mark the 43 recordings.
