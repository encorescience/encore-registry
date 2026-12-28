**A. Outcomes** (45 claims in the claims file)

| Claim | My outcome | Reason |
|---|---|---|
| recordings-counts | reproduced | 31/10/11 cells; 115 ± 60.6 trials, or 114.5 under `trialRange` (cell 19). |
| recordings-mice | not_reproduced | 23 (DANDI) or 24 (CRCNS) subject ids, against 21. C57BL/6 has 22 neurons from 9–10 mice (paper 21 from 7); Ai32 has 7 neurons, not 8 (cell 21). |
| behavior-performance | reproduced | 0.741 ± 0.085 (cell 23). |
| behavior-sample-epoch | reproduced | Reading (a): 2.394 / 1.543 / 4.049 s (cell 25). |
| behavior-whisking-bouts | not_reproduced | Bout duration is 70–92 ms against 261 under all 4 readings; amplitude and frequency match (cell 27). |
| behavior-touches-reaction | partially_reproduced | Reaction time is within the wide tolerance (190 or 420 ms; the s.d. is 700 against 234). Touches are 3.46/3.51, against 2.33 (cell 29). |
| example-cell-rates | reproduced | Cell 23: 0.727, 1.754, 2.41-fold, p < 0.05 (cell 31). |
| example-cell-sample-ff | reproduced | Cell 23 gives 7.514 (reading a); reading c also matches (cell 33). |
| example-cell-touch-window | not_reproduced | No reading meets all four. Spike share is 82–85% (one reading 81.8), window end 34–38 ms, time 16–20% (cell 37). |
| example-cell-ff-around-touch | not_reproduced | Cell 23 fails: pre-touch mean count 0.003 (needs 0.03) and peak FF 1.47 (needs < 1). No L4 C2 cell matches. The per-group touch reading (b) was not run (problem 6). |
| text-spikes-per-touch | reproduced | Reading (a), cell 23: 1.454 and 0.302, latency 8–9 ms (DANDI). CRCNS matches with the first-touch latency of 8 ms, not the all-touch 10 ms (cell 41). |
| text-whisking-rates | not_reproduced | Under every reading, whisking is 0.79–2.6 spikes/s against 0.67 (cell 43). |
| example-cell-phase-modulation | reproduced | Depth 1.000 with zero rate at phase 0. The main mask holds only 15 spikes, which is weak evidence (problem 1). The loose mask (119 spikes) also gives 1.000. |
| table1-l4-c2 | partially_reproduced | 14–15 of 18 values within tolerance (cell 49). |
| table1-l4-outside | partially_reproduced | 6–9 of 18 (cell 51). |
| table1-l5 | partially_reproduced | 9–12 of 18 (cell 53). |
| latency-determinable | not_reproduced | 6, 8, 9 or 10 L4-outside cells have a latency, against 4, under both PCTH readings (cell 55). |
| l4-outside-weaker-touch | reproduced | All four rank-sum tests give p ≤ 0.003 with the C2 median higher (cell 57). |
| l5-higher-rates | reproduced | All comparisons give p ≤ 0.0092 with the L5 median higher (cell 59). |
| phase-mod-l4-inside-outside | reproduced | p = 0.34 or 0.86 (main mask), 0.35 or 0.40 (loose) (cell 61). The test has low power on biased depths. |
| phase-mod-l4-vs-l5 | reproduced | p ≤ 0.02 under both masks (cell 62). The loose mask is less affected by problem 1. |
| whisking-rate-l4-no-change | blocked (methods_underspecified) | Whisking reading (i): L4 C2 p = 7.8e-5 (partial). Reading (ii): both p ≥ 0.43 (reproduced). The criterion says disagreement gives methods_underspecified (cell 64). |
| whisking-rate-l5-increase | reproduced | p = 0.024 or 0.014 with a positive median difference (cell 65). |
| fig3c-touch-spikes-l4c2 | blocked (methods_underspecified) | 12 of 16 readings pass. The other 4 fail on time (13.1% to 17.3%) (cell 69). |
| fig3c-touch-spikes-outside | not_reproduced | 0 of 32 readings in each dataset. Time is 10–31% against 3.5 ± 0.35 (cell 71). |
| fig3c-touch-spikes-l5 | blocked (methods_underspecified) | 18 of 32 readings pass in DANDI, 16 of 32 in CRCNS (cell 72). |
| fig3d-touch-phase-l4c2 | blocked (methods_underspecified) | 2 of 32 DANDI readings pass (time 23.1% and 23.7%, at the edge); 0 of 32 in CRCNS; time otherwise 24–52%. The numbers are unreliable (problem 2). |
| fig3d-touch-phase-outside | not_reproduced | 0 of 64 readings; time 29–59% against 16.9 (cell 75). |
| fig3d-touch-phase-l5 | not_reproduced | 0 of 64 readings (cell 76). |
| fig3d-phase-only | blocked (methods_underspecified) | 3 of 32 readings pass in DANDI, 8 of 32 in CRCNS (cell 77). It inherits problem 2. |
| fig4a-touch-detection-c2 | blocked (methods_underspecified) | N95 is 10–26 depending on the non-touch reading. (a1) gives 17, but 14–17 across seeds (cell 81). |
| fig4a-touch-detection-outside | partially_reproduced | (a) no overlap holds everywhere. (b) fails where outside cells do reach 95%: N = 200 (DANDI a1), 138 and 156 (CRCNS a1, a3) (cell 82). |
| fig4b-touch-time-precision | not_reproduced | Minimum RMS is 1.31–1.66 ms, half-95% 2.5–3 ms, 1.96 × RMS 2.6–3.3 ms; none near 0.55 (cell 84). |
| fig4c-phase-decoding | not_reproduced | C2 gives 9–19.5°, outside 3–6°; outside is better in all 12 readings. The intro table calls this claim "blocked", but it was run. The decoder leaks (problem 3). |
| fig5c-modulation-index | reproduced | All 8 reading combinations pass (cell 88). |
| fig5-modulation-correlations | reproduced | Reading (a): r = 0.76/0.71/0.62 with velocity–curvature largest. It holds in 2 of 4 window-reading combinations (cell 90). |
| fig6s1b-clusters-less-variable | partially_reproduced | The first group is significant for the example cell and for 28/28 cells. "All groups" fails for most cells, and for the example cell under the "off" readings (cell 92). |
| fig6cd-ff-near-binomial | reproduced | 16 of 16 combinations hold (cell 94). |
| fig6d-not-refractory | blocked (methods_underspecified) | Results are mixed: DANDI 2.3 ms fails both comparisons; CRCNS "own" passes both. The per-group touch reading was not run (cell 96). |
| fig6e-sample-epoch-ff | reproduced | 6.58 ± 5.40 (cell 98). |
| fig6e-random-38ms-ff | reproduced | 1.57–1.58, stable across seeds (cell 99). |
| fig6e-touch-38ms-ff | reproduced | 1.34–1.39 (cell 100). |
| fig6e-touch-10ms-ff | reproduced | 0.69–0.86 under all readings (cell 101). |
| fig6e-similar-touch-ff | reproduced | 16 of 16 within tolerance and in order (cell 103). |
| whisk-cycle-spikes | reproduced | 0.091–0.114 spikes per cycle under all readings (cell 105). |

The paper states no chance level for any selection used here.

**Archive check for fig4c:** the notebook's intro table calls it blocked. The DANDI API shows 52 assets with BehavioralTimeSeries, and the notebook loads phase, amplitude and spikes from them. The claim is fully testable, and cell 86 did test it.

**B. Problems**

1. [affects a conclusion] `phase_tuning` on `ep["phase"]` (cells 45, 49, 61): L4 C2 cells have a median of 6 spikes in the mask, and 3 cells have none (n = 28, not 31). On synthetic untuned Poisson cells I got a median depth of 0.84 at about 6 spikes and 0.47 at 15. So the L4 C2 depth (median 0.82) and the example cell's 1.000 on 15 spikes are mostly small-sample bias. This affects table1 depth values, the phase-mod claims and example-cell-phase-modulation (the loose mask rescues the last two).
2. [affects a conclusion] `touch_coupling`, phase part: spikes count as phase-coupled when |dw| ≤ t_w with no cycle-margin truncation, while time windows are truncated. Spikes outside any whisk cycle can therefore be counted. In addition, t_w often exceeds half a cycle (49, 56, 60, 80, 86, 100 ms; cell 35), so the "pm" window takes every remaining whisking spike. This affects all fig3d claims and Table 1's touch+phase column.
3. [affects a conclusion] `phase_discrimination`: the rate model `lam` is fit on all of a cell's cycles. Test responses are then drawn from those same cycles ("cycle") or from `lam` itself ("mean"). There is no held-out data, though the paper trains and then tests. It also uses 20 runs, not 100. fig4c's numbers are therefore not interpretable.
4. [affects a conclusion] `detection_curve`: the best post-touch time point is chosen on test-half performance, which biases detection upward. With 20 repetitions, reading (a1) moves across the tolerance band between seeds (14–17).
5. [affects a conclusion] `touch_groups` / `_cell_worker`: N = max(20, round(0.2n)) rounds up, so the fifth group is often dropped (median 4 groups). When five groups exist, the fifth is simply the leftover touches and always gets p ≈ 1. The "all groups" result of fig6s1b is therefore an artefact. This partly comes from the claims file's reading (3), which I report rather than correct.
6. [affects a conclusion] Readings were skipped. In cell 39 the markdown says the per-group touch reading (b) is used, but the code only uses pooled `ff_slide`. fig6d's per-group reading was not run (cell 95). Both claims require these readings.
7. [affects a conclusion] `min_isi` keeps intervals of 0.1–0.3 ms (cells 42, 43, 46; cell 15 output), which are detection artefacts. This gives an L5 median minimum ISI of 1.3–1.5 ms against 2.7 (table1-l5). Cell 9's 0.9 ms also feeds fig6d's "own" refractory reading.
8. [does not affect a conclusion] DANDI cells 20, 40 and 45 have spikes about 10 ms late relative to the whisker data. Cell 20's latency is 18 ms against 8 in CRCNS and the metadata. Cell 9 detects this but nothing corrects it.
9. [does not affect a conclusion] Cell 0's table says fig4c is "blocked", which contradicts cells 85–86, where it was run.
10. [does not affect a conclusion] Cell 23's markdown says `trialRange` is matched to trial ids, but the code reads it only as indices.
11. [does not affect a conclusion] `sample_rates` drops trials whose sample epoch starts less than 500 ms into the trial. For some cells every trial is dropped (the "mean of empty slice" warnings), so those cells can never be the example cell.
12. Claims-file readings I report rather than correct. The cutoff rule ("first below after above") gives windows of 2–40 ms on pure noise in my synthetic test; this drives the fig3c and fig3d outside-C2 time fractions. The latency rule (2 s.d. over a 51-bin search) has no significance control; notably, the CRCNS metadata `onsetLatency` is present for exactly 4 L4-outside and 10 L5 cells, matching the paper's legend.

**C. Could not check**

- **Loader semantics:** without the data I could not check `pole_available`, or whether `beam_break_times` marks onsets or durations. A per-variable example trace would settle this.
- **Phase-mask spike counts:** per-cell counts under the loose mask, by group. This would show whether phase-mod-l4-vs-l5 survives problem 1.
- **Example cell across readings:** spikes per touch under every window reading, not only the main one.
- **Missing cells:**
  - which 3 L4 C2 cells lack a modulation depth;
  - which 3 lack touch groups;
  - which cells have NaN `rate_base`.
- **fig4c with a held-out split:** a train/test split by cycle would be needed for a valid outcome.
- **fig4a time point:** detection with the time point chosen on the training half.
- **fig3d spike counts:** the number of phase-coupled spikes that fall outside any whisk cycle.
- **Figures:** I did not view the figure images.
