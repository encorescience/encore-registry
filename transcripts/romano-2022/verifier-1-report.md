**Verifier report, round 1: Romano et al. 2022 on EBRAINS 42NK-RYF v1**

The claims file has 22 claims. The notebook tests 4 of them, all on the 229 cells of at least 40 s, and blocks 18. I confirmed what the archive holds through the data-proxy listing and the data descriptor PDF: one 5.6 GB .mat file, the descriptor and a licence. The descriptor describes one whisker angle "averaged across whiskers", with no side, no electrode position, and no CNN, optogenetic or histology data.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-in-phase-at-high-coherence | blocked (data_missing) | Needs separate left and right traces. The descriptor gives one averaged trace. `NEW_angle_vector` was never checked as a possible second trace (B1). |
| fig1d-coherence-higher-with-cs | blocked (data_missing) | Same as fig1b. |
| fig1d-difference-in-whisking-band | blocked (data_missing) | Same as fig1b. |
| fig1f-coherence-zscore-counts | blocked (data_missing) | Same as fig1b. |
| fig1i-ss-not-different | partially_reproduced | Cell 20: p ≥ 0.05 only when "with CSs" means a CS anywhere in the epoch (aii p=0.17, bii p=0.56). When it means a CS in 0–500 ms, p=0.0007 and 0.0002. The baseline-subtracted variant gives p ≤ 0.008 under all four readings. fig1d is blocked, so no reading is fixed, and the result depends on the reading. |
| fig2e-crosscorr-zscore-counts | blocked (data_missing) | Needs left and right traces. |
| fig2g-symmetry-change-after-cs | blocked (data_missing) | Depends on fig2e, which needs left and right traces. |
| fig2h-spatial-map | blocked (data_missing) | Needs left and right traces. A grid position may be recoverable from the `ChNN` channel number in each cell name, but no channel-to-grid map is documented. |
| fig3-subset-larger-faster-protractions | reproduced | Cell 23: 40–58 cells have max Z > 2 for both angle and velocity (the criterion needs ≥ 1). The population mean Z stays between −0.03 and 0.74, inside ±2. This holds under both readings, all 5 seeds and both detection variants. Caveat: the single averaged trace stands in for "one side". |
| fig3kl-velocity-zscore-counts | blocked (data_missing) | Needs right and left counts plus a comparison between them, and the criterion has no partial outcome. |
| figs3-ss-during-cs-protractions | partially_reproduced | Cell 26, reading a: thirds 63.3 / 51.1 / 52.1 Hz; middle below the outer mean in 155/228 cells, p < 1e-4. Reading b reverses the pattern (middle highest, p=0.07). The criterion's right-side trace is replaced by a trace of unknown side. Only 98/228 cells have the middle third lowest. The reading-a pattern is what a CS-triggered SS pause alone produces (B3). |
| fig4-cells-with-three-issr-groups | not_reproduced | Cell 28: 81.7–98.7% of cells have all three groups under all 8 readings; the tolerance band is 58.1–71.1%. 64.6% appears only with "≥ 2 per group" (cell 29), a threshold the criterion does not give. |
| fig4-higher-issr-larger-protractions | blocked (data_missing), though partly testable | The criterion defines a partial outcome for "one side or one measure", so the single trace could have been tested (B2). |
| fig4-low-issr-at-chance | blocked (data_missing), though partly testable | Same as above: "partially reproduced when the pattern holds for one side or one measure". |
| fig5-opto-cs-latency-and-pause | blocked (data_missing) | The archive has no optogenetic data. |
| fig5gh-opto-symmetry-by-location | blocked (data_missing) | Same. |
| fig5-lateral-crus1-ipsilateral-only | blocked (data_missing) | Same. |
| figs5b-not-antidromic | blocked (data_missing) | Same. |
| fig6-cnn-coherence-correlation | blocked (data_missing) | The archive has no CNN recordings. |
| figs6-cnn-bidirectional-around-cs | blocked (data_missing) | Same. |
| fig7-contralateral-projections | blocked (data_missing) | The archive has no histology. |
| figs7-glutamatergic-contralateral | blocked (data_missing) | Same. |

No tested claim has a chance level stated in the paper beyond the ±2 Z limits, and the notebook applies those.

### B. Problems

1. **[affects a conclusion]** Cells 5 and 3: the "no per-side trace" finding rests on field names only. 113 + 76 + 34 + 2 cells carry `NEW_angle_vector`/`NEW_time_vector`, and 115 carry `angle_fanning`/`x1pos_*`. None of these was loaded or compared with `angle_vector` (correlation, length, sign of the phase). `NEW_angle_vector` is probably a re-tracking of the same trace. Until that is checked, though, the data_missing block of 10 symmetry claims is not established from the data.
2. **[affects a conclusion]** Summary table, cell 0: fig4-higher-issr-larger-protractions and fig4-low-issr-at-chance are blocked outright. Their criteria define partial outcomes for one side, and the inputs the single trace would need (`f4` groups, shuffles) are already computed in `analyse_cell`.
3. **[affects a conclusion]** figs3 (cell 26) and fig1i readings (i) (cell 20): reading a selects protractions that contain a CS, and the CS is followed by an SS pause of at least 8 ms. On synthetic data (70 Hz Poisson SS, a 15 ms pause after a CS placed uniformly in a 60 ms protraction), the thirds come out 58.1 / 52.7 / 52.2 Hz. That is the observed shape, with no movement-related modulation at all. The same pause lowers the 0–500 ms SS rate in "with CS" epochs under reading (i): the observed −1.5 Hz is the expected size. The notebook runs no control for this, such as shuffled-CS thirds or masking the post-CS pause.
4. **[affects a conclusion]** Cell 26: "more cells than not show the same order" is counted as middle < mean of the outer thirds (155/228). Read as middle < both thirds, it is 98/228, which fails. The criterion's parenthetical supports the notebook's reading, but the stricter count should have been reported as the reading it is.
5. **[affects a conclusion]** Cells 14 and 28: the analysis runs on all 229 cells. That pool serves 8 papers and includes 2021 recordings made up to a week before submission. The fractions are compared with the paper's 127 as the criteria allow, but the notebook never examines how the population differs (for example, cells per year, or restricting to recordings before 2021). This weakens every comparison of a count with the paper.
6. **[does not affect a conclusion]** `romano.uniform_angle`: `np.interp` assumes `t` is increasing. Six 2015 cells have backward time steps (cell 8: 842–1876 intervals ≤ 0 each), so their regridded angle is unreliable. Sorting the samples or dropping these cells is needed. They are 6 of 229 cells.
7. **[does not affect a conclusion]** Cell 17: in 46 of 229 cells, spikes and whisker trace are not shown to share a clock (peak more than 500 ms from lag 0). Those cells are kept, and no sensitivity analysis is run without them. Misalignment would bias the absence claim fig1i toward the null.
8. **[does not affect a conclusion]** `romano.issr`: intervals of 1–3 ms are kept (108 cells break the descriptor's 3 ms criterion). The mean-ISSR / rate ratio reaches 4.22 in some cells, which distorts their ISSR grouping. The fig4 count fails by a wide margin under every reading, so this does not change the outcome.
9. **[does not affect a conclusion]** `analyse_cell` fig1i, reading (ii): the CS search window is `max(onset+0.5, epoch end)`, so for epochs shorter than 500 ms, CSs after the epoch's end still count as "in the epoch".
10. **[does not affect a conclusion]** `cs_related` reading b has no maximum CS-to-protraction latency. A CS during quiescence is tied to a protraction that may come seconds later. The criterion is silent on this.
11. **[does not affect a conclusion]** The helpers pass synthetic tests: a 10 Hz sine gives 20° protractions of 50 ms; double-pump removal is correct; the shuffle preserves the CS span and intervals; the ISSR of a 50 Hz train is 50 Hz under both kernel modes; the 5 ms pre-CS window is right.

### C. Not checked, and what would settle it

- Whether `NEW_angle_vector`, `angle_fanning` or `x1pos_vector` is a second side or a separate measure. Needed output: per cell, the lengths of these fields, their time ranges, and their correlation and lag with `angle_vector`.
- Whether the averaged trace is left, right, or both sides. This matters for figs3 (right side) and fig3. No metadata states it, and a check of whisker direction conventions in the data would be needed.
- Whether figs3 and the fig1i reading-(i) effects survive the CS pause. Needed output: SS thirds and with/without rates against shuffled CS times, or with the 0–20 ms after each CS masked.
- The fig4 one-side tests. Needed output: the per-group amplitude and velocity medians and the low/middle/high population Z profiles for the single trace.
- How much the paper's 127 overlap with the 229. Needed output: cell counts by recording year, and the four tested claims re-run on recordings before 2021.
- The effect of the 6 non-monotonic cells and the 46 cells with an unestablished clock. Needed output: the tables of cells 20, 23, 26 and 28 recomputed without them.
