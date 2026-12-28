**Verifier report, round 1: doi:10.1038/s41586-025-09778-2 on DANDI:001610 (0.251125.0504)**

`docs/protocol.md` and `docs/archives/` were not in my directory, so I worked from the task text. Main results are read at seed +0.

I ran some helpers on synthetic data and compared the model code with the paper's repository at commit 1d500d7. I did not re-run the notebook.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig2c-block-adaptation | reproduced | The 3-s minus 1-s median is +0.75 s [0.47, 1.15], p < 0.001. By trials 11–20 the switch is 107% and 98% complete; time constants are 4.0 and 1.7 trials (cell 17). |
| fig2d-trial-history-regression | partially_reproduced | Lag-1 T is +0.50 and T×R is −0.39, both p ≪ 0.05 under every coding, fit and test. No constant-delay day is deposited, so that half is untested (cell 19). |
| fig2e-cortical-screen-alm | blocked (data_missing) | The archive holds only ALM and striatal recording files. There are no clear-skull sessions and no target-area field. |
| ed2-single-cell-ramping | partially_reproduced | Under reading ii, ALM gives 64.8% and 39.3%, and striatal monotonic gives 40.1%, all within tolerance. The striatal edge-peak share is 75.3% (76.5% under i), above the 73.7% limit at every seed. |
| ed2-temporal-scaling-cells | not_reproduced | Reading (a) gives 76.0% and 62.6%, about 1 point above both upper limits (74.9, 61.6). Reading (b) gives 43.8% and 29.0%. The literal formula gives 0–11%. Most cells do scale under (a), but see B3. |
| fig3bcd-population-scaling | reproduced | Slopes are above 1 for all earlier ranges and below 1 for all later ranges in both areas (cell 25). An absolute-time null on synthetic data gives only 0.97 and 0.93 for the later ranges, against 0.88 and 0.76 observed. |
| ed3-three-modes-explain | reproduced, fragile | ALM is 81.2% (limit 81.4) and striatum is 74.2% (range 72–88) with 10-trial means. See B1. |
| ed3l-mode-temporal-scaling | reproduced | ALM ramp and middle p < 0.001, cue p = 0.89 (a) and 0.80 (b); striatal middle p < 0.001. The striatal ramp also scales (p < 0.001; paper 0.057). |
| str-cell-types | not_reproduced | FSI is 22–23% (needs 27–33) and n is 3,274 or 3,013 (needs 1,775–2,169). SPN is 71.1% overall and 70.3% in the notebook's "Neuropixels" subset (limit 70.4). |
| ed4-alm-str-coupling | reproduced | With the 0.35 decodability selection, 11 of 11 sessions pass both tests, and all selected sessions pass at every seed. Without it, 21 of 23 and 23 of 23 pass. |
| ed4-trial-history-predicts-slope | not_reproduced | 13 of 23 sessions (57%) and 6 of 11 selected (55%), against 76–93% needed. No seed reaches 76% in the main reading. The mean r is negative (−0.20). |
| ed4k-alm-str-ramp-timing | reproduced, fragile | p = 0.26 on mean traces. One of five seeds gives p = 0.044 (cell 72). |
| ed2k-iti-predicts-lick | reproduced | 26.0% (0 to 1 s before the cue) and 25.1% (1 to 2 s before) fall within 19.1–26.5. This counts positive correlations only; see B4. |
| ed2l-trial-history-encoding | partially_reproduced | The proportion is above 5% in all four windows under both controls (11.7–21.6%). The constant-delay comparison is untestable. |
| ed5d-trial-history-mode-predicts | partially_reproduced | The ALM slope is negative (p < 0.001). The striatal slope is also negative (p < 0.001), where the paper has p = 0.33. ALM under constant delay is not in the data. |
| ed3m-modes-orthogonal | reproduced | p = 0.086 (ALM, 87.8°) and 0.120 (striatum, 85.5°). The half-of-trials variant gives ALM p = 0.008, so this is not a strong absence. |
| ed5k-cue-intensity | blocked (data_missing) | There is no intensity column. Supplementary Table 1 lists the 2 C57Bl/6J mice under switching-delay "Other recordings", separate from the 5 cue-intensity mice. |
| fig4ab-alm-delay-silencing-shift | reproduced | The delay shift is +0.525 s [0.40, 0.68], p < 0.001 (tolerance 0.37–0.57). The precue shift is −0.06 s, p = 0.16. The mean-of-sessions reading gives 0.61 s, outside tolerance. |
| fig4c-str-decrease-alm-silencing | reproduced | 256 of 406 units (63.1%) are inhibited, within 54–66. |
| fig4fghi-alm-recovery | partially_reproduced | (1) p = 0.023 and (2) p = 0.98 hold. (3) gives p = 0.060, and is below 0.05 at 3 of 5 seeds. With the boxcar, (3) holds and (2) fails. |
| ed7c-alm-decodability-recovers | partially_reproduced | The correlation pattern holds: 0.47, 0.27 [−0.03, 0.56], 0.40. Decoded time is later at 1.25 s (+0.30). The offset does not persist: the 1.5 s to 1.25 s ratio is 0.21, or 0.76 with zeros after the lick, against 0.80 needed. |
| fig4jm-str-during-alm-silencing | partially_reproduced | (1), (2) (p = 0.037) and (4) hold. For (3) the interval is above 0 in 10 of 12 bins and at 0.9 s, but not throughout. Read literally, the criterion's own "partial" needs (3). |
| fig5cd-d1-inhibition-behaviour | reproduced | The shift is +0.89 s, larger than 0.6 s and than the ALM shift (p = 0.002). No-lick rises 25.5 points. Precue changes have p = 0.66. The licks-within-5-s variant (+0.70 s, p = 0.011 against ALM) also passes. |
| fig5cd-unilateral-half | reproduced, fragile | The pooled ratio is 0.61. It is 0.76 with licks within 5 s and 0.22 as the mean of sessions, both outside 0.3–0.7. |
| fig5e-inhibition-efficacy | not_reproduced | Only ALM inhibited (17.5%) is within tolerance. SPNs are 20 of 35 (57%), ALM excited is 23.6%, and the ITI change is +0.04 or +0.15 spikes/s instead of a reduction. |
| fig5hk-str-rewind | not_reproduced | Activity falls from 0.6 to 0.9 s (p < 0.001). There is no further fall to 1.2 s (+0.05, p = 0.73; boxcar p = 0.20). The no-recovery test gives p = 0.39. |
| fig5lo-alm-rewind | partially_reproduced | (1) p < 0.001 and (3) p = 0.006 hold. (2) fails under both return-time readings (p = 1.0 and 0.58). |
| ed11-rewind-direction | blocked (other: too few states) | At 30 or more inhibited points, D1 inhibition yields one state. At 10 or more the answer flips with smoothing (median angle 43° or 148°). See B6. |
| fig6-onset-and-hazard | blocked (metadata_insufficient) | "Others" sessions carry only type 3, with no onset field. |
| fig6bc-timer-model | reproduced, on the criterion's wording | Pause and slowdown ratios are 1.00 with hazard above 0. Rewind ratios are 1.12, 1.20 and 1.28 with hazard 0. See B2. |
| ed10-duration-and-no-lick | blocked (metadata_insufficient) | Duration and power are missing for parts 1 and 2. Part 3 alone gives +0.22 s, p = 0.081 (boxcar p = 0.017). |
| ed12-weak-alm-silencing | blocked (metadata_insufficient) | There is no laser-power field. |
| ed6-effect-attenuation | blocked (metadata_insufficient) | Later days are type 3 only. ALM day 1 against day 2 is testable and not significant (p = 0.065). |
| suppfig7-d2-and-dms | blocked (metadata_insufficient) | There is no site or onset field and no pan-SPN strain. |
| ed1-network-models | reproduced, marginal | Only `data` meets the rule: ALM shift 0.63 s, striatal at least 0.71 s. At the two fastest inputs the striatal shift is the shorter one. |
| ed9-feedforward-models | partially_reproduced | The ALM shift is 0.72 s for STRintegrator and 1.00, 1.51 and 1.61 s for the others, as required. The striatal shift (0.55 s) does not exceed 0.72 s. |

**Archive check of the blocked claims.** The API shows one published version with 261 files (165 ALM, 96 striatum), 48 subjects, and only Units and ElectrodeGroup as measured variables. No sidecar files exist.
- **fig6, ed12 and ed10, ALM halves:** cells 10 and 12 show ALM silencing is visible in spikes, so onset and duration could in principle be inferred per trial in VGAT mice. The notebook does not try this or say so. The D1-SPN halves would still be blocked.
- **suppfig7:** Adora2 mice lick early more often on type-3 trials (+0.21, p < 0.001). This fits the D2 statement, but the light's timing is unknown.

## B. Problems

1. **[affects a conclusion]** `timer_pop.explained`, cell 28. The Methods allow a ratio of sums over time or a time-mean of the ratio.
   - The helper implements both (`time_mean`), but the notebook never runs or mentions the second.
   - On my synthetic session they differ by 0.11 (0.85 against 0.75).
   - ALM sits 0.2 points from its limit and striatum 2.2 points from its own, so ed3-three-modes-explain could change.
2. **[affects a conclusion]** Cell 75, fig6bc. The main rewind reading scales r_decay to the state at each onset, which builds in the onset dependence.
   - The Methods describe r_decay as one negative value and attribute the dependence to a floor effect.
   - With one decay for both onsets, the notebook's ratios are 1.01–1.08, which fails the 10% rule.
   - In my run a single decay passes only when strong enough to reach the floor (1.46 at 150% of the 0.6-s state). The conclusion must state this.
3. **[affects a conclusion]** `timer_cells.warping`, cell 23. The "rate kept" normalisation is the author's, not the Methods' formula.
   - It favours a reduction, because reading (a) only has licks after 1 s, so warped windows are longer and less noisy.
   - Shuffled lick times still give 25–29% significant cells. In my synthetic data, 60% of cells coding absolute time were called scaling.
   - The percentages should not be read as a clean count of scaling cells.
4. **[affects a conclusion]** `timer_cells.upcoming`, cell 38. The ed2k outcome rests on counting only positive correlations.
   - The two-sided share is 36.7–38.0%, outside tolerance. The legend's "higher than the trial shuffle control" supports the one-sided choice, but the text says "significant rank correlation".
   - The choice should be stated as an assumption.
5. **[affects a conclusion]** `timer_io._read`. The Methods say units violating the inter-spike interval were included for the single-session analysis, which implies they were excluded elsewhere.
   - The claims file omits this. The notebook applies an ISI cut only to unit counts and cell types (cells 15, 36).
   - The two ed2 single-cell claims miss by 1–3 points and needed that sensitivity check.
6. **[affects a conclusion]** `timer_single.vector_angles`, cell 64.
   - The Methods and legend attach the 30-point minimum to the control field. Applying it to the inhibited field is an interpretation, and it is what produces "too few states".
   - Noise also biases the measure. In my synthetic test a true rewind gave a 180° median angle without noise and 36° with moderate noise. The unsmoothed result is therefore not evidence against the claim.
7. **[does not affect a conclusion]** Cell 77. The variant labelled "s1, s2 = −10, −0.07" does nothing.
   - `run_edf1` discards s1 and s2, and the paper's `simulation.py` hard-codes the silencing. I confirmed identical output.
   - The code already uses −10 and −0.07, so the label is wrong.
8. **[does not affect a conclusion]** Cell 36. The "Neuropixels" subset drops only files labelled Unilateral and still counts 16 mice, including the optrode mice's "Others" files.
   - Supplementary Table 1 shows the paper's 1,972 includes the optrode units (372 + 103 + 1,497). The full set is the right base, which puts SPN at 71.1%, outside tolerance.
9. **[does not affect a conclusion]** Cell 15. "More units than the paper reports" is misleading for ALM. Supplementary Table 1 gives 5,762 putative pyramidal neurons over all switching-delay recordings, close to the 5,724 used.
10. **[does not affect a conclusion]** `timer_single.coupled`, cell 72. The mean traces for ed4k use only trials with licks later than the median, cut at the median. This is stated nowhere. Some sessions give implausible times (0.10–0.25 s).
11. **[does not affect a conclusion]** `history_projection(twofold=True)`. It pools projections from two different vectors without rescaling, which weakens the variant's correlations. The main reading is unaffected.
12. **[does not affect a conclusion]** Cell 6 verifies light timing only for ALM silencing. The D1-SPN precue onset (−0.6 s) in cell 50 is taken from the Methods unchecked. fig5e fails on other values anyway.
13. **[does not affect a conclusion]** Cell 62. The per-session signed-rank test with n = 5 cannot go below p = 0.0625. Only the bootstrap over 3 sessions supports part (3).
14. **[does not affect a conclusion]** Cell 40. The four ed2l time windows are assumed and not declared as an assumption.
15. **[does not affect a conclusion]** Claims file and cell 0 are out of date or misread the paper in places.
    - Both say the Supplementary Information was not in the text. It is in `paper/`.
    - Supplementary Fig. 3d describes the block switch, and Supplementary Fig. 7 gives the D2 (3 mice), pan-SPN (2) and DMS (6) samples.
    - The claims file treats the 103 optrode units as separate from the 1,972.

**Checked and sound**
- Numbers derive from the streamed data.
- Mode-defining and projected trials are disjoint, and decoder training excludes test trials.
- `window`, `binned`, `photo_effect`, `partial`, `colcorr`, `orthonormal` and `boot_shift` behaved correctly on synthetic input.
- The port of the feedforward MATLAB code matches the source line by line.
- Dropping the 216 duplicated striatal units from ALM is justified (cells 8–9).

## C. What I could not check

- **ed3 under the time-mean reading:** print `explained(..., time_mean=True)` for both areas.
- **ISI-filtered results** for ed2-single-cell-ramping, ed2-temporal-scaling-cells and fig5e: print them at two or three cut-offs.
- **What type 3 means in the labelled sessions:** a table of type by `NoCue`, with firing rate around the light.
- **D1-SPN light onset** for types 1 and 2: the rate ratio per 100 ms in striatal SPNs, as cell 6 does for ALM.
- **Whether ALM onset can be recovered per trial in "Others" VGAT sessions:** a histogram of inferred silencing onsets and durations.
- **Which sessions are the paper's 19 simultaneous ones:** the files carry no flag, so the 23 used cannot be matched.
- **The MATLAB models themselves:** I compared the code by reading, not by running MATLAB.
