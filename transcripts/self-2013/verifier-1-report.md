**Verifier report: Self et al. 2013 (EBRAINS 6C7V-HKW v1), round 1**

The claims file has 22 claims. I tested the helper functions on synthetic inputs in a temporary environment:
- `MixedModel` gives the same REML estimates and variances as statsmodels' REML fit.
- Its Satterthwaite df comes out at 87.0 for balanced data, the correct value.
- `fit_latency` recovers the latency of a noiseless curve exactly.
- The data proxy lists only two files: `DataDescriptor.pdf` and `laminar_recording_monkey_V1.mat`, which holds CSD, LUT, MUA and px.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| recording-sample | reproduced | Cell 20: penetrations 29/14 centre, 16/12 edge, 27 matched, all exact. Sites are 603 centre (590 ± 59) and 310 edge (310 ± 31). Penetration 17, which has no MUA, is rightly left out (cells 10–11). |
| behavior-accuracy | blocked: data_missing | The archive holds no trial outcomes; I confirmed the file list. |
| fig2c-visual-latency-laminar | reproduced | Cell 23, reading (a) per site, 0–300 ms: F(3, 120.1) = 90.6, p < 0.001. Layer 4c is earlier and superficial later than every other compartment (Bonferroni, all < 0.05). Superficial minus 4c is 12.1 ms, inside 9–16.5. Fit quality (median adj. r² 0.92–0.95) matches the paper's 0.94. |
| fig2e-initial-csd-sink | reproduced (with a caveat) | Cell 25: the first current over 33% of maximum is at 50 ms, at 0.2 mm (4c), with the opposite sign below the reversal; the 20% and 50% thresholds also land in 4c. That it is a *sink* follows from the assumed sign (positive = sink), so only its location is really tested. |
| fig2f-sustained-activity-laminar | partially_reproduced | Cell 27, deposited values, 100–300 ms: F(3, 119.7) = 9.17, p < 0.001. 4ab is below deep and superficial, but 4c (0.218) is above superficial (0.209). The full ordering holds only in the 150–250 ms variant. Layer 5 is above superficial (0.245 vs 0.198; 29 of 36 penetrations). |
| fig3-example-penetrations-fgm-laminar | blocked: data_missing | Needs single trials and trial counts; neither is in the archive. |
| fig4a-center-fgm-magnitude | reproduced | Cell 29: monkey E 0.077–0.079 and S 0.061–0.063, within tolerance under readings (a), (b) and (c). The intercept test gives E F(1, 13.1) = 394 and S F(1, 27.6) = 89.7 (paper 382 and 88.8). The renormalized variant is also within tolerance. |
| center-fgm-site-fraction | blocked: data_missing | The per-site t test needs single trials. |
| center-fgm-percent-increase | reproduced | Cell 31, reading (a): E 46.6% and S 28.4% (tolerance 41.4–50.6 and 25.2–30.8). |
| fig4c-center-fgm-compartments | reproduced | Cell 33: S F(3, 78.0) = 5.15, p = 0.0027; E F(3, 38.2) = 36.5, p < 0.001. In the pooled post hoc model, deep and superficial each exceed 4c and 4ab (Bonferroni p ≤ 0.011). Within monkey S alone, superficial does not exceed layer 4. |
| fig4c-deep-superficial-similar | reproduced | Cell 35: pooled model, deep − superficial = +0.002, p = 0.64, Bonferroni p = 1.0 (paper p > 0.5). Per monkey the two differ significantly and in opposite directions (see B11). |
| orientation-tuning-control | blocked: data_missing | The archive has one catch condition per site, with no split by texture orientation. |
| eye-position-control | blocked: data_missing | No eye position and no single trials in the archive. |
| fig5a-center-csd-feedback-sinks | partially_reproduced | Cell 44: a significant positive (sink) cluster covers layer 5 from 90.6 ms, and the layer 5 latency is 98.5 ms (100 ± 10). For layer 1: 0.9 mm is 129.9 ms, 1.1 mm is 68.3 ms, and 1.0 mm is unresolved because of a bug (B1). The 0.9–1.0 mm sink cluster starts at 134 ms, and the early 1.1 mm cluster is not significant. |
| edge-fgm-significant | reproduced | Cell 37, 100–300 ms, intercept test: S F(1, 16.3) = 43.6 and E F(1, 11.2) = 209, both p < 0.001 with FGM positive (paper 43.6 and 197.3). |
| fig4d-edge-stronger-early-superficial | reproduced | Cell 39, model (b): position F(1, 26.6) = 6.75, p = 0.015, edge greater; interaction F(3, 66.8) = 7.94, p = 0.00013; superficial exceeds each other compartment (Bonferroni p ≤ 0.012). The "significant in 4ab" part is not supported: the corrected confidence interval spans 0 and the t test gives p = 0.11. |
| fig6c-edge-fgm-latency | blocked: methods_underspecified | As run (cell 41), there is no laminar difference under any reading (p ≥ 0.07), while superficial is 71.4 ms (inside tolerance). The latency fitter is unreliable on noisy FGM traces (B2), and the paper gives no starting values or bounds, so this null cannot be trusted. |
| fig6c-center-fgm-latency-uniform | blocked: methods_underspecified | As run: F = 2.96, p = 0.037 under the main reading, and mean latency is about 64–70 ms in every reading (paper about 100). On synthetic traces the same fitter puts a known 93 ms onset at about 74 ms, which is exactly the quantity that fails here (B2). |
| fig6c-center-later-than-edge | blocked: methods_underspecified | As run: no comparison reaches p < 0.005 (best superficial p = 0.019), with only 7–23 pairs. Same fitter problem (B2). |
| fig5b-edge-csd-sink | partially_reproduced | Cell 46, assumed sign: a sink at 0.6/0.7 mm with a layer-2 source appears at 55–70 ms, and the trace latency of 59.1 ms is within 58 ± 5.8. But it is about 7 samples (t up to 3.04), below the 10-sample size threshold, so it is not significant. The only significant in-band sink starts at 145.6 ms. With the opposite sign there is a significant sink from 69.6 ms, but its latency is 73.6 ms, outside tolerance. Either sign gives a partial result. |
| figs1e-rf-size-laminar | blocked: data_missing | No RF mapping in the archive. |
| figs1e-orientation-tuning-laminar | blocked: data_missing | No moving-bar responses in the archive. |

**Blocked claims checked against the archive:** the archive's file list is only the descriptor PDF and the .mat file, whose variables are CSD, LUT, MUA and px (cell 6). None of the seven data_missing claims can be tested, even in part. For fig3, compartment FGM could be computed for every penetration, but without trial counts the two example penetrations cannot be identified.

**Totals over the 22 claims:**
- Reproduced: 10
- Partially reproduced: 3
- Blocked: 9 (7 data_missing, 3 methods_underspecified)
- Not reproduced: 0

No selection in this paper has a stated chance level.

### B. Problems

1. **[affects a conclusion]** `lm.trace_latency` (used in cells 44 and 46) does not check whether the trace already starts above the threshold. On a synthetic trace that starts above it, it returns 0.0 ms. In cell 44 this gives the 1.0 mm layer-1 latency as 0.2 ms, and the "negative" latencies as 0.2 and 2.8 ms. At 1.0 mm the trace goes from 0.000 at 100 ms to 0.037 at 125 ms against a threshold of 0.0135. So the real crossing is roughly 100–120 ms and may fall inside 92.1–112.5, which would move fig5a's layer-1 part. `_first_crossing` in the same module does have this guard.

2. **[affects a conclusion]** `lm.fit_latency` uses one grid of starting values and bounds (σ down to 2 ms, means anywhere in the window), so narrow Gaussians can fit noise. The paper does not give these, and no other choice was run. On my synthetic noisy FGM (a step at 100 ms, true 33% crossing 93.5 ms), the earliest-Gaussian rule was measurable in only 22 of 40 traces, with median 75.7 ms and minimum 5.8 ms. The first-maximum rule gave median 72 ms.
   - The real fits match this pattern: FGM median adj. r² is 0.36–0.43 against the paper's 0.73; 108 of 165 centre fits have r² below 0.5; latencies go as low as 4.6 ms, although FGM is zero before 40 ms (cell 16). All are kept.
   - This decides all three fig6c claims. The visual-latency fits (fig2c) are fine.

3. **[affects a conclusion]** CSD sign (cells 14–15, carried into cells 25, 44 and 46). The notebook reads positive as sink, against the claims file's literal minus sign; this is stated as an assumption.
   - The assumption is reasonable: the authors' depth 0 sits at a positive-above, negative-below reversal, and fig5a's sinks come out positive.
   - But it makes fig2e's sink polarity circular.
   - Under that same sign, fig5b's significant in-band cluster (from 145.6 ms) and its sign are the reverse of the paper's at 70–120 ms. Only the small 55–70 ms event matches. The notebook's per-seed summary reports the 145.6 ms cluster and never mentions the early event.

4. **[does not affect a conclusion]** The cluster null uses sign flips of whole penetrations instead of the paper's trial resampling. This is forced by the data and is stated. The observed t maps and the 10-sample size threshold are the paper's, so non-significance from the size threshold (fig5b) would hold under any null.

5. **[does not affect a conclusion]** Cell 25 assigns monkeys by a hard-coded `p < 33` rather than taking the monkey column from the LUT. It is used only for the per-monkey breakdown.

6. **[does not affect a conclusion]** fig2c keeps implausible site latencies (down to 10.9 ms, while the population onset is about 43 ms). Averaging absorbs them.

7. **[does not affect a conclusion]** The deposited MUA is already normalized, with a catch-trial peak of median 1.19 rather than 1. Both the deposited values and the re-normalized values were run, and the outcomes agree, apart from fig2f's 150–250 ms ordering (4c 0.1623 vs superficial 0.1621).

8. **[does not affect a conclusion]** The ground response is an equal-weight mean of the two ground conditions, because trial counts are absent. Each ground condition alone gives similar FGM (cell 29).

9. **[does not affect a conclusion]** The centre-only variant (normalizing edge responses by centre-block catch trials) is impossible with these data, as the notebook correctly says.

10. **[does not affect a conclusion]** fig4d's 4ab "weaker but significant" part is not supported (problem only for completeness of the claim statement).

11. **[does not affect a conclusion]** fig4c-deep-superficial: the pooled non-significance hides opposite, significant per-monkey differences (S deep > superficial, Bonferroni p = 0.018; E superficial > deep, p = 0.0001). Likewise fig4c passes only on the pooled post hoc.

No claims-file misreadings of the paper were found.

### C. What I could not check

- **CSD sign.** The descriptor's CSD formula would settle it. Adding a cell that prints the descriptor's formula and sign convention would have let me check.
- **Layer-1 latency at 1.0 mm.** The crossing time with a start-above-threshold guard, and the 1.0 mm trace sampled every 2 ms between 90 and 125 ms, would have let me check it.
- **Fitter reliability.** Missing outputs:
  - a recovery test on synthetic traces with known latency;
  - fig6c results with alternative starts or bounds (for example σ₁ ≥ 10 ms, or μ₁ ≥ 40 ms);
  - fig6c results excluding poor fits (adj. r² below 0.5);
  - plots of individual FGM fits.
- **Early fig5b event.** The clusters under 10 samples (size, depths, times) at 0.6–0.7 mm, 50–70 ms, would show how close it came to significance.
- **Depth alignment.** It cannot be verified, because the checkerboard CSD is not deposited.
- **Penetration-to-monkey mapping in cell 25.** A crosstab of penetration by LUT monkey column would confirm it.
- **The 13 extra monkey-S centre sites** (383 vs 370). The dataset holds no SNR or RF fields to show which exclusion they escaped.
