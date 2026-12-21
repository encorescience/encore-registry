I wrote `claims/yang-2025-integrator.yaml` with 36 claims. The quote checker passes with no problems. Nothing is committed.

**Text read**
- **Version:** the version of record, open access, full text from Europe PMC (PMC12851927). It includes the main text, the figure legends, the Methods and all 12 Extended Data legends.
- **Supplement:** the Supplementary Information PDF was not under `paper/`. That covers the Supplementary Discussion, Supplementary Figs. 1–8, Table 1 (sample sizes per experiment) and Table 2 (model parameters). No PDF of the paper was supplied either, so I could not read figure axes. I went ahead because the main and Extended Data findings do not rest on the supplement. The three claims that touch it say so.
- **Code:** `inagaki-lab/Yang_et_al_2024` at commit 1d500d7. It has one example script that plots data from an NWB file, which names the trial and unit columns including `GoodTrials`. It also has the model code for Extended Data Figs. 1 and 9. It has no data-analysis code and no code for the Fig. 6 timer model.

**Counts**
- 36 claims, all with quotes. None needed an `inferred` note.
- 25 claims record statistics (47 values in all); 19 have expected values; 36 have criteria.
- 33 claims use the dataset; 3 are model claims marked `data: elsewhere` (Extended Data Figs. 1 and 9, and the Fig. 6 timer).

**Details the paper leaves open, and the readings named**
- **Hierarchical bootstrap:**
  - CI from percentiles.
  - p-value as the one-sided fraction of iterations, or that fraction doubled for "no change" nulls.
  - Medians on trials pooled across sessions, or per-session medians averaged.
- **Trial selection:** the code's `GoodTrials` column, or the Methods' engagement rule recomputed.
- **Block adaptation "within ~10 trials":** 80% of the way to the new level by trials 11–20, or an exponential with a time constant of 10 trials or fewer.
- **Fig. 2d regression:**
  - Reward coded 1/0 or ±1.
  - Fit per session or per mouse.
  - Tested by hierarchical bootstrap or by signed-rank test.
- **"37% of these" ramping neurons:** 37% of the neurons that peak near cue or lick, or 37% of all neurons.
- **Fit time base for the ramping analysis:** the mean PSTH, or the PSTH up to each trial's lick.
- **Temporal-warping trial set:** control trials with a lick after the delay, or all control trials with a lick.
- **Warped-time comparison grid for mode scaling:** a common normalized axis, or up to the earlier lick only.
- **Window for the 22.8% ITI result:** 0–1 s or 1–2 s before the cue.
- **Base of the 60% of striatal neurons:** the 238 analysed or the 372 recorded.
- **"38%" no-lick increase:** percentage points or a relative increase.
- **0.17 spikes/s ITI reduction window:** the full inhibition window, or 50–250 ms from onset.
- **"Post" time for the Fig. 6 hazard rate:** at offset or in the 100 ms after.
- **Return-time measure for decoded time (Extended Data Fig. 7u):** two readings.
- **Ramp-mode difference window in the cue-intensity experiment:** two readings.
- **Timer model:** the rewind rate is not given; readings of 25%, 50% and 100% rewind.
- **0.35 decodability cutoff for simultaneous-recording sessions:** applied or not.
- **Thresholds I fixed because the paper gives none, each stated as such in its criterion:**
  - "Approximately half": a unilateral-to-bilateral ratio of 0.3 to 0.7.
  - Decoded-time offset "persists": at least 80% of it remains from 1.25 s to 1.5 s.
  - Model lick-time shift "near the silencing duration": 0.3 to 0.9 s.

**Missing from the paper text that claims needed**
- **Supplementary Figs. 3–4:** the switch-adaptation measure and the regression model selection.
- **Supplementary Fig. 7:** D2-SPN inhibition and VLS versus dorsomedial striatum. The claim rests only on the main-text sentences.
- **Supplementary Table 1:** which mice and sessions belong to each experiment.
- **Figure axes:** the four time windows of Extended Data Fig. 2l. The author has to read them from the published figure.
