**A. Outcomes.** The claims file has 57 claims. The notebook tests 30 and marks 27 as blocked.

| Claim | Outcome | Reason |
|---|---|---|
| fig1-selective-neurons | not_reproduced | Cell 30: 4762 cells (pool within tolerance). 1404 delay-selective and 2103 response-selective, both outside tolerance; fractions 0.295 and 0.442 are also outside 10% of 0.375 and 0.514. The ≥2 spikes/s reading gives 0.415 (just outside) and 0.556 (inside), but its pool of 2852 does not fit the paper's 5136. Chance is 5% (S5C); the counts are far above it. |
| fig1-selectivity-switch | not_reproduced | Cell 31: 104 (a) and 96 (b) against 177±17.7, over five seeds 90–116. Scaled to a 4762-cell pool the target is still about 164. |
| fig1d-population-selectivity-correlation | reproduced | Cell 41: within-delay r exceeds cross r for w_t and both trial types under both readings (e.g. w_t 0.79 vs 0.41). |
| fig1f-selectivity-explained | partially_reproduced | Cell 44, criterion readings with the 10 ms boxcar: 39.9–58.4%, outside 65.3–76.0. Cell 45: the result depends on the smoothing the paper leaves open, 25.9% (5 ms), 68.5% (50 ms), 75.4% (100 ms). It matches only under the 100 ms PSTH filter. |
| figs1i-activity-explained | partially_reproduced | Cell 46: 67.3–68.2% under the four criterion readings, outside 84.8–89.6. Only the 100 ms smoothing gives 89.0 (cell 45). |
| fig1g-mode-latencies | reproduced | Cell 48: D_go 20.5 ms (1 ms bins) and 20.7 ms (2 ms), CD_response 30.4 and 30.6 ms. All are inside the paper's intervals and stable across seeds. |
| figs1h-mode-angles | reproduced | Cell 53: median angles 1.15, 1.90 and 2.00 × π/4, all > π/4, under both inclusion readings and all seeds. |
| figs1j-mode-decoding | reproduced | Cell 54: CD_delay AUC 0.80 and CD_response 0.80 (p ≈ 1e-24); D_go AUC 0.49 (p = 0.75). |
| figs1l-trial-correlation | reproduced | Cell 55, reading (a), lick-right: r = 0.179, above the shuffled 97.5th percentile (0.022). r with D_go is −0.03. |
| fig2c-ptlower-silencing-licks | reproduced | Cell 19: lick-right 0.953→0.442 and lick-left 0.910→0.393; p = 0/1000 for all seeds. |
| figs2d-ptlower-lick-recovery | reproduced | Cell 20: the difference in drops is 0.42 with p = 0 (also for each 3-mouse subset). Silencing correct rate is 0.843, and > 0.72 in every mouse. |
| fig2e-ptlower-modulated-cells | not_reproduced | Cell 33: 969 cells is within tolerance, but altered/silenced/excited counts are 343–400, 188–281 and 155–251 under every reading, against 248/150/129. |
| fig2-silenced-cell-depth | partially_reproduced | Cell 34: depth 782–795 µm is within 821±185, but the count is 95–135 against 56±5.6. |
| fig2g-ptlower-cdresponse-not-dgo | reproduced | Cell 57, reading (b) correct trials: CD_response lick-right p = 0.0 and D_go p = 0.25/0.11. Reading (a) agrees at seed 0. |
| figs2g-network-effect | reproduced | Cell 70: both splits give PT-lower drops > 0 in both trial types and other cells dropping in lick-right more than lick-left. The PT-lower set is 217 cells, not 150. |
| figs2ij-no-response-trials | partially_reproduced | Cell 58: D_go interval excludes 0 and CD_delay p = 0.042 (0.038–0.064 over seeds). The CD_response lick-right drop is not significant, p = 0.08 (0.057–0.215). |
| fig6b-stimulation-triggers-licks | partially_reproduced | Cell 22: 0.015→0.039, increase in the right direction. p is 0.000 at the claim's seed but 0.001–0.003 at the other four, so p < 0.001 does not hold robustly. 19 mice (paper 20). |
| figs6h-stim-licks-decline | reproduced | Cell 25: negative slope in 11 of 14 mice that licked to stimulation. |
| fig6e-stimulation-mode-switch | not_reproduced | Cell 60: D_go 50 ms change, stim-with-lick vs omitted, p = 0.295 (0.12–0.29 over seeds; 0.67 in the 23-session variant). The CD_response and CD_delay parts cannot be computed: no stim-lick trial has a trial type (0 of 116). |
| fig6e-no-lick-and-omitted | partially_reproduced | Cell 61: omitted-trial intervals include 0 for D_go and CD_response. Stim-without-lick D_go change is not smaller at 50 ms (0.289 vs 0.242 with lick). |
| figs6n-dgo-predicts-licks | not_reproduced | Cell 62: 2 of 7 significant (1–2 over seeds) against 4 of 7; the rule allows a difference of one. |
| figs6k-population-similarity | reproduced | Cell 64: Go cue vs stim-lick r = 0.47, against 0.27 for Go cue vs omitted, stable over seeds. Uses 125 cells (paper 211). |
| fig7b-perturbation-blocks-licks | reproduced | Cell 27, 0.6 s reading: Syn+ and CamKII+ p = 0, Chat+ p = 0.86. |
| figs8c-licks-reduced-after-perturbation | reproduced | Cell 28, reading (b): 0.794 vs 0.445, p = 0.025–0.034. Reading (a) cannot be computed from first-lick times alone. |
| fig7c-ppn-cells-perturbed | not_reproduced | Cell 36: 264 analysed (within tolerance), but 53–76 fast go-up cells against 45, 40–61 excited against 23 and 7–15 silenced against 13. |
| fig7c-alm-go-response-lost | reproduced | Cell 38: 635 cells exactly. 44 go-up cells (44–52 over seeds). Perturbation/control ratio is 0.43 (Syn+), 0.32 (CamKII+), 0.97 (Chat+). |
| fig7d-modes-go-response-lost | not_reproduced | Cell 66, 100 ms: D_go p = 0.31/0.29. CD_response p = 0.87, and the control lick-right change is itself negative (−0.29). |
| fig7e-attenuation-predicts-no-lick | not_reproduced | Cell 67: coefficient positive but bootstrap p = 0.31/0.32 (0.6 s) and 0.18 (1.5 s) at the claim's seed. |
| fig7f-onset-not-correlated | reproduced | Cell 68: p = 0.162 (0.08–0.49), so not significant as the criterion requires. However, r = 0.76, driven by two outlier sessions; this is weak evidence of absence. |
| figs8f-sinusoidal-modulation | reproduced | Cell 39: median 40 Hz increase is 27.1 (PPN/MRN) vs 1.0 (ALM), ranksum p = 2e-12. |

For the 27 blocked claims, I checked the archive API. All 263 assets are `*_ecephys+ogen.nwb`, and `variableMeasured` lists only SpikeEventSeries, ElectrodeGroup and Units.

- **Blocks I confirm:** no video (fig1g-precede-tongue, fig6d), no whole-cell, slice, anatomy or FISH data (figs1ef, fig4b, fig4d, figs4h, figs4l), no auditory-task sessions (fig3-m1, figs3d, figs7b, figs7c, figs7ik), and no thalamus units (fig3c, fig3e, fig3f, figs5g, fig5d, fig5e-ppn-before-thalamus, fig5e-dgo-ppn-first).
- **fig6c and figs6g:** consistent with cells 14 and 23, where early-lick trials have every outcome column at 0.
- **figs6op:** needs stim-lick trial types, so it stays blocked.
- **Partly testable but not tested:**
  - fig3b: the ALM 1%-of-cells latency (25.0±0.8 ms) can be computed from the tactile ALM data.
  - fig5a and figs5d: midbrain electrode coordinates look like Allen CCF µm (cell 9: AP about 9900, ML about 4860, DV 3424–4392), which would allow area assignment. "metadata_insufficient" is not established.
  - fig5f: the per-area "CD_response later than D_go" part can be run for SC and MB.
  - fig5g: code-9 trials in the SC recordings have 44% no-response (cell 15), which fits different-tone or omitted-cue trials. This was not examined.

**B. Problems**

1. [affects a conclusion] Cells 44–46, fig1f and figs1i. The 10 ms causal boxcar comes from the claims file's opening comment, but the Methods state it for the Figure 1G, 5E and 5F projections only. The paper's own filters (5 ms around the Go cue, 100 ms over all epochs) move the result from 26% to 75%. The claims file misreads the paper here. The outcome depends on a detail the paper leaves open.
2. [affects a conclusion] Cell 22, fig6b. With 1000 iterations, p < 0.001 is a count of 0, and four of five seeds give 1–3. The true p is about 0.002.
3. [affects a conclusion] Cell 36, fig7c-ppn-cells-perturbed. Every "MB" unit is taken as PPN/MRN. Cell 8 shows the dandiset holds 42–62% of the spreadsheet's units in these midbrain sessions (e.g. HI211_072819: 29 of 50), so the 45/23/13 counts are not comparable. The unit coordinates may allow restriction to PPN/MRN, and this was not tried.
4. [affects a conclusion] Cell 66, fig7d. The control CD_response change is negative in both lick directions (−0.29, −0.26), unlike the PT sessions (+0.38/−0.33, cell 57). Session-based CD_response is not orthogonalized to D_go (`SessionModes`), so a non-selective change can leak into it. This was not investigated, and the test cannot pass as built.
5. [affects a conclusion] Claims treated as blocked: fig3b (ALM half), fig5a, figs5d, fig5f (per-area part) and fig5g were not attempted despite data that may support them (A, last paragraph).
6. [does not affect a conclusion] `signed()` in cell 60. CD_response is negated for lick-left trials only. Stim-lick trials have no type, so they stay unsigned and are compared against signed omitted trials. The cdr p-values for stim-lick in cells 60–61 are not meaningful.
7. [does not affect a conclusion] `stim_sessions`, cell 60. "Sessions with stimulation-triggered licks" is read as at least one such trial, giving 33 sessions (paper 21). Many sessions contribute 1–2 trials (116 in total). The 23-session variant skips the inclusion test. Both fail.
8. [does not affect a conclusion] `ia.neuron_latency` and `ia.mode_latency`. On a synthetic step at 20 ms both return 21 ms, a 1 ms late bias. On null Poisson input, 2–3.4% of cells come out as go-up < 50 ms. That is inherent to the method but inflates the fast-cell counts in cells 36 and 38.
9. [does not affect a conclusion] Claims file, fig2-silenced-cell-depth. The depth tolerance (±185 µm, the SD) does not discriminate: the mean of all PT-session pyramidal cells (747 µm, cell 34) also passes.
10. [does not affect a conclusion] Cell 57, fig2g. D_go lick-left gives p = 0.018 at seed +2000 under reading (a). Reading (b) was run at one seed only.
11. [does not affect a conclusion] fig1-selective-neurons. The dandiset has 5526 ALM units and 4873 putative pyramidal ones, against the paper's 6030 and 5136. Part of the paper's pool was not deposited, and the notebook does not say so.
12. [does not affect a conclusion] Cell 67, fig7e. Lick-window variants (0.6 s and 1.5 s) were added without being labelled as the author's choice. Two seeds reach p < 0.05 at 1.5 s; the claim's seed does not.

**C. Could not check**

- That no trial-type column exists for early-lick trials. Printing `T.columns` (the full trial table) would settle fig6c, figs6g, figs6op and the CD parts of fig6e.
- Whether midbrain x, y, z are CCF coordinates. A cell mapping them onto the Allen annotation volume, with area counts, would settle fig5a and figs5d and the PPN/MRN restriction in fig7c.
- What code-9 trials are. A table of CueTime offsets, outcomes and the PhotostimulationType description for code-9 trials in the SC and PPN recordings would settle fig5g.
- The fig7d anomaly. Session-median CD_response and D_go trajectories of control lick-right and lick-left trials in the CamKII+ sessions would show whether it comes from the data or the analysis.
- The fig6b p-value. A bootstrap with 10,000 iterations would resolve p against 0.001.
- fig1f and figs1i readings. The selectivity- and activity-explained time courses under each smoothing, with the other readings crossed, would show which reading the paper's Figure 1F fits.
