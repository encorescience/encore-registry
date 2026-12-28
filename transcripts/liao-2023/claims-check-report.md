I checked `claims/liao-2023.yaml` against the paper, made 11 corrections, and the file is ready for an attempt.

**Checker result** (run again after the edits): `claims/liao-2023.yaml: 31 claims, 31 quotes, 8 statistical values, 0 problems`

**Changes, by claim**
- **fig1h-sniff-frequency-by-state**: Added the minor foraging component's SD of 1.8 Hz (from the Figure 1H legend), which the statement implied but `expected` lacked. The criterion said "the four means and SDs", but `expected` has three of each. It now names the four values that decide (foraging main and rearing). The minor component and the relative amplitude are reported but do not decide.
- **fig6bc-two-yaw-clusters**: The tolerances were 10% of a phase angle (0.096 and 0.428 rad). That depends on where phase zero is put, and 0.096 rad is finer than the density bins the criterion names. Both are now π/4, half the width of the π/2 windows the Figure 6C legend centres on 0.96 and 4.28 rad.
- **figs3cdef-other-features**: The criterion said 11 rats must match exactly, which contradicts its own tolerance of 1.1. Corrected to "5 exactly, 11 and 16 within one".
- **fig2d-yaw-locked-both-states**: The criterion used only inspiration-triggered averages. The Results describe a correlation of velocity with breathing, and the legend says "relative to the onset of inspiration", so both are now named as readings.
- **fig2e-pitch-phase-shift**: The legend gives no segment length. The criterion now names 4 s (as in Figure 2C) and 5 s (as in Figure 2A) as readings.
- **figs3ab-rearing-less-evident**: The paper gives no significance level for the absent CW effect, so p < 0.05 is now called a standard choice. Comparing rearing with foraging by the pooled KS statistic is not in the paper, so it is now marked as a choice made here.
- **fig1i, fig2abc, fig2d-yaw-lag-difference, fig4d, fig5b-neck-coherence-significant**: Each criterion had a decision rule the paper does not give (the Spearman test, the "at least half" or "more than half" band rules, the quarter-cycle bound, the peak-lag measure). Each is now marked as a choice made here.

The other claims hold: statements, sources, statistics, expected values and the two model computations agree with the paper. I recomputed Γ_B = 19.2 and 11.8 rad/s from Eqs 30 and 31 and both give the stated shifts. Every main finding has a claim, and nothing comes from outside the paper.

**Still open** (recorded under `checks`)
- The Figure 2E pitch phase shift is about π/2 in the legend but π in the Results. The claim names both readings.
- The test behind "p < 0.001 across 32 of 33 rats" (Figure 1H) is not named. The claim lists three possible tests.
- The EMG filter as printed in the Methods (low pass 300 Hz, high pass 9,999 Hz) cannot be applied. The header reads it as a band-pass from 300 to 9,999 Hz.
- The paper links no analysis code, and Table S1 is garbled in the text.

**Ready**: yes (`ready: true`). Nothing was committed or pushed.
