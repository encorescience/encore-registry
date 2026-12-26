**Checker:** `claims/zheng-2026.yaml: 30 claims, 29 quotes, 45 statistical values, 0 problems`

**The file is ready for an attempt** (`ready: true`). The original was sound: quotes, expected values and tolerances match the paper. The claims read from supplementary figures S1, S4, S6 and S7 and Tables S3 and S4 also match the rendered PDF. Every main finding has a claim, and none comes from outside the paper. No ids changed and no claims were added.

**Changes by claim**
- **Header, `fig1d-vpl-fus-bold-increase`, `fig1e-insula-fus-bold-increase`:** the printed effect sizes and p-values fit neither runs nor epochs. The file had said this only for 1d and only for runs.
- **Header (other notes):**
  - The Figure 5d and 5e p-values agree with the printed superiority probabilities, not with the printed U.
  - The paper is inconsistent on the gamma limits, the beta panel label and the hemisphere.
- **`fig1d-vpl-stronger-faster-than-insula`:** added the Methods' own amplitude measure, the 16-s mean, as a reading.
- **`fig2c-tactile-lfp-onset-offset`:** the statement now says "LFP power changes", as the paper does. Added a reading on the LFP trace, which is what Figure 2c plots.
- **`fig2d-fus-lfp-deflection`, `fig6j-insula-fus-spiking`:** judging rules that are not the paper's are now labelled as assumptions.
- **`fig2f-tactile-lfp-faster`:** the ultrasound latency spreads are too large to be SEMs for latencies within the stimulation, so they may be SDs. Tolerances are unchanged.
- **`fig3-low-frequency-power-increase`:** noted that the scale of Figure S4 favours normalising by total power over all time steps.
- **`fig3-tactile-fus-temporal-patterns`:** the brief tactile increases in the statement now point to the claim that judges them.
- **`fig5-responsive-unit-fractions`:** added the waveform criteria for spike detection, and which runs the spike analysis used.
- **`fig5ab-sustained-vs-phasic-spiking`:** one marked tactile bin is p < 0.05, not p < 0.001, and is now listed separately. The 100-ms blocks are labelled as an assumption.
- **`figs5-no-pulse-locking`:** now says the paper sets no limit for "similar" and that Figure S5 shows no waveforms, so waveform likeness is reported, not judged.

**Still open**
- The main-figure images were not available. I could not check the marked columns in Figure 3, the unmarked comparisons in Figure 6, or which target has the longer latency in Figure 6c.
- The Figure 2e p-value differs between the Results (< 0.001) and the legend (0.0198). Only the legend's value fits the printed U; both are kept.
- The paper does not give the channel choice, z-scoring, run selection, confidence bound for responsive units or spike-sorting settings. The criteria name readings, so outcomes that depend on them rest on assumptions.
- The raster trial counts (1300, 3500 and 340) do not all match the stated runs.
- I did not open the figshare source data, or check the header's description of it and of the archive page.

Nothing was committed or pushed.
