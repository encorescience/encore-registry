The attempt is finished: the entry is at `entries/mills-2026`, the record at `attempts/mills-2026-02.yaml`, and the handover package is built. `entry.py all` passes from a clean environment and `check` reports 0 errors. Of 48 claims, 3 are reproduced, 1 is partially reproduced, 7 are not reproduced and 37 are blocked. I did not come across any earlier attempt's results.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig2-recorded-neurons (link) | not reproduced: 112 paired ASt units in 10 mice can be analysed (paper 193 in 15); CeA 22 in 2 mice (paper 145 in 8); no TS units, no unpaired units |
| figs9-sustained-only-cs-shock | reproduced under 7 of 8 readings; 112 neurons against the expected 96 ± 10 |
| fig2q-trajectories-diverge | reproduced (distance during the cue 7.36, baseline maximum 2.87) |
| fig3h-cs-decoded-paired-only | reproduced (p = 0.0087), but seed-sensitive: 4 of 5 seeds give p ≥ 0.026 |
| figs8-single-trial-divergence | partially reproduced: holds only with iterations pooled; unpaired half not testable |
| fig5j, fig5h, fig5k | not reproduced |
| fig5m | not reproduced; assumed normalization (clipping instead passes under 1 of 4 readings) |
| figs13 | not reproduced; assumed pixel scale (Drd2 paired p = 0.137) |
| figs15 | not reproduced; assumptions (Drd2 freezing p = 0.062 under every reading) |
| 17 ephys claims (fig2e, fig2o ×2, fig2p, figs7 ×4, fig3j to fig3m, figs5, figs10 ×4) | blocked, data_missing |
| fig3fg, fig3h-behavior-not-decoded | blocked, metadata_insufficient (pose clock) |
| figs14, figs14q | blocked, data_missing (no US session) |
| fig1b, fig1j, figs2 (GEO, analysed in R) | blocked, not_runnable |
| 13 RNAscope and optogenetic claims | blocked, data_missing |

## 2. What was found about the dataset

**Critical:**
- The pose in the 12 Open Ephys sessions is not on the clock of the trials and spikes. Body speed never peaks at the recorded shock times; the peak sits 7 to 112.5 s away, depending on the session.
- The Open Ephys session of mouse 6197 is deposited twice, identically.
- Imaging session J933 is deposited twice with identical fluorescence, but the timestamps differ by 19.9 to 69.3 s, and both copies are marked as corrected.

**Major:**
- The 13 Neuropixels files have no trials, events or pose. They hold all TS units, 9 of the paper's mice and every unpaired ephys mouse. Their units also carry no per-unit region.
- The imaging ROIs are uncurated, about five times the paper's neuron counts. The mice per group are 14, 4, 12 and 3, against the paper's 10, 8, 9 and 6.
- 12 of 26 paired imaging sessions show no movement at the shock time, so either no shock was given or the events or pose are off the clock. The data don't settle which.
- There are no RNAscope, optogenetic or US sessions, although the paper says all raw and processed data are on DANDI.

**Minor:** the pose has no pixel scale; one imaging session has uncorrected timing; one imaging file holds no imaging; the Open Ephys files don't say whether a mouse was paired or unpaired.

**Assumptions:**
- Pixel scale: 40 cm over the extent of the body points. The results are robust to ×0.8 and ×1.2.
- The Open Ephys mice are paired, by elimination against the paper's counts.
- fig5m normalization: an ROI is scaled down so its largest |z| is 10.
- figs8: 100 ms bins (0.5 s and 1 s give the same outcome).

**Questions for the paper's authors** (one `methods_unavailable` finding):
1. What is the "soft normalization" in Figure 5M?
2. How were calcium peaks and spikes estimated in Figure S15?
3. In Figure S8, is the Wilcoxon test over animals or iterations, and what bin size?
4. Which mice and trials enter the over-2-s latency group in Figure S9?

**Questions to a reader:** none.

## 3. Protocol gaps
1. Some claims cannot be tested in full because half their data is missing (the unpaired half of figs8). The protocol has no outcome for this. I used `partially_reproduced` for figs8 and said why in the notes. Where the untestable part decided the claim (figs5, figs10), I blocked it with `data_missing`.
2. When a claim's expected counts cannot match because only part of the data is usable (figs9), it is unclear whether that alone fails the claim. I judged by the criterion's own "reproduced when" clause and reported the count mismatch.
3. The duplicates fit the "deposited as two" example under `critical`, even the byte-identical 6197 copy, which is easy to spot. I rated them critical as the table says.
4. A check cell that also shows a problem needs a `finding-` tag. I gave that cell both tags.

## 4. Runtime and failures
The notebooks take 195 s (electrophysiology) and 329 s (imaging), with peak memory under 2 GB. Nothing failed in the final run. During development I hit a name clash between the helper and Python's `ast` module (renamed to `astz.py`), and an imaging file without fluorescence and one whose pose has no timestamps. All were fixed.
