**Round 1 verification: DANDI:001789, claims file `pressler-2025.yaml`**

I read the notebook's code and stored outputs, tested helper functions on synthetic traces, and queried archive metadata. I did not open any NWB file or re-run the notebook. The claims file has 62 claims; the notebook tests 30 and blocks 32, and its status table has the same ids. My outcomes for the 30 tested claims are 24 reproduced, 5 partially reproduced and 1 not reproduced.

## A. Outcomes

### Tested claims

| Claim | My outcome | Reason |
|---|---|---|
| fig1a-gc-epsp-latency | reproduced | Reading (b) gives 3.71 ms (10 ms baseline) and 3.62 ms (whole baseline), against 3.49 ± 0.26. Reading (a) gives 4.18 and 4.25 ms, outside tolerance. All 20 GCs are used; the paper has 9. |
| fig1c-ccpa-peak | partially_reproduced | The peak falls to 54–66% of control in every reading. The closest value, 54.0%, is outside 40.6–53.2%. |
| fig1e-ccpa-initial-integral | reproduced | T=4.65, p=0.0009 (paper 4.62, 0.00095). The reduction is 50–53%. |
| fig1f-ccpa-initial-slope | partially_reproduced | On all sweeps the paired p is 0.020 (a) and 0.0086 (b), but the reduction is only 21–36%. Only last half, end points, ratio of means reaches 41%, and this criterion does not name SWEEPS. |
| fig1ef-apv-initial-unchanged | reproduced (fragile) | On all sweeps with paired raw tests, the integral has p=0.71 and the slopes p=0.070 and 0.088. The slope still falls 15–36%. It is significant on percent of control (regression, p=0.015) and in the last-half sweeps (p=0.038 and 0.046). |
| fig1h-ccpa-attenuation-declines | reproduced | Attenuation is 52.8% early and 25.8% late, p=0.024. All six readings have p<0.05. |
| fig1i-apv-attenuation-grows | reproduced | Attenuation is −3.1% early and 28.4% late, T=−3.11, p=0.0145. All readings agree. |
| fig2c-ccpa-mc-no-change | reproduced (weak evidence) | Every test has p≥0.10. Per-cell values run from 59 to 534% of control with n=6, so a sizeable effect could be missed. |
| fig2c-apv-mc-reduces | reproduced | Control against CCPA+APV to the return to baseline gives T=3.50, p=0.0067 (paper 3.53, 0.0064). The percent reading (a) is not significant (p=0.055–0.13). |
| fig2d-calcium-current-unchanged | reproduced (low confidence) | No difference without leak subtraction or with steady-state subtraction. With the scaled test pulse, the CCPA peak falls (p=0.019 and 0.046); see B2. |
| fig2e-ccpa-mtc-no-change | reproduced | CCPA does not lower the integral: 141% of control to return, 106% to sweep end. |
| fig2e-apv-mtc-reduces | reproduced | Reading (a) to return gives p=0.0159 (paper 0.016). Reading (b) gives 0.032. Reading (a) to sweep end gives 0.064. |
| fig3a-dendrodendritic-slopes | reproduced | n=85, means 304 and 309 mV/s, 100% and 98.8% below 750 mV/s. |
| fig3b-spontaneous-slopes | reproduced | 94–98% of events are below 750 mV/s, and 5–6 of 7 GCs have at least one at or above it. This holds at every threshold shown. |
| fig3b-slope-amplitude | reproduced | Amplitude is 6.2 against 1.0 mV pooled, and higher in every GC with both classes. |
| fig3c-truncated-gc-slopes | partially_reproduced | First pulse, pooled: 1294 mV/s (outside) and 82.6% (inside). All pulses: 977 mV/s (inside) and 55.8% (outside). No reading meets both. |
| fig3e-landd-slope-larger | partially_reproduced | Complete separation, U=36 of 36, p=0.0022. The mean of 3472 mV/s is outside 2236 ± 417, with 6 experiments instead of 13. |
| fig4b-adenosine-spontaneous-rate | reproduced (threshold-dependent) | At 0.25 mV the rate falls from 19.9 to 9.8/s, p=0.0006, and wash is 21.8/s. At the published 0.1 mV, p=0.22. |
| fig4-adenosine-amplitude-ns | not_reproduced | Amplitude falls from 1.32 to 1.10 mV, p=0.010. It is significant at all 8 thresholds and in both sweep readings. |
| fig4d-ccpa-spontaneous-rate | reproduced (threshold-dependent) | p≈0.002. The percent is 45.0 and 44.7 in the last-half reading (inside 38.7–47.3), but 48.5 and 49.1 on all sweeps. At 0.1 mV it is 66–72%, which would be partial. |
| fig4e-adenosine-prefers-landd | reproduced | LANDD 32% against dendrodendritic 56%, p=0.029 (n=9 above 0.25 Hz). With all ten GCs, p=0.018. |
| fig4f-ccpa-prefers-landd | reproduced (fragile) | 15% against 63%, p=0.034 (n=4). In the authors' five GCs, p=0.029. The n=4 test fails from 0.30 mV upward and the five-GC test from 0.35–0.40 mV. |
| fig5b-ccpa-amplitude | reproduced | All trials p=0.015; successes only p=0.022. |
| fig5c-ccpa-probability | reproduced | 93 to 22%, T=4.29, p=0.0078. Every reading has p<0.05. One cell stays at 100%. |
| fig5e-glomerular-probability | partially_reproduced | Only under SUCCESS (b): 78 to 41%, falling in 5 of 5, p=0.0001, with the CCPA mean outside 22.5–27.5%. Under (a), slope above 750 mV/s, control probability is 0%; see B3. |
| fig7c-etc-hyperpolarized | reproduced | −4.87 mV, p=0.0053 (reading a). |
| fig7c-etc-larger-than-mc-mtc | reproduced (marginal) | Reading (a) gives p=0.046 and 0.047. Reading (b) gives 0.057 and 0.058. |
| fig7c-mc-mtc-no-change | reproduced (marginal) | Reading (a): MC −0.92 mV, p=0.23; mTC −1.40 mV, p=0.060. Reading (b) gives mTC p=0.024, but it is biased; see B7. |
| fig9c-osn-gc-integral | reproduced | Falls in 6 of 6, T=4.97, p=0.0042. The percent is 24.8 (ratio of means) and 25.2 (10 ms baseline), inside 23.4–28.6. |
| fig9d-osn-attenuation-declines | reproduced | 77.5% against 62.1%, p=0.038. Five of six readings are significant; last half with 10 ms baseline is not (p=0.18). |

### Blocked claims

The archive has 149 NWB files and one published version. I read the session descriptions of all of them. They list the same figure-panel conditions as cell 3.

| Claims | My outcome | Could any part be tested? |
|---|---|---|
| fig1a-glutamate-block, fig1b-adenosine-peak, fig1b-dpcpx-occludes, fig4c-dpcpx-occludes, fig4-preladenant-no-occlusion, fig4-psb603-no-occlusion, fig8b-gabazine-block, fig8c-glutamate-block | blocked: data_missing | No. No session description names these conditions. |
| fig2-short-step-no-change | blocked: data_missing | No. All 129 Figure 2 sweeps have a 10 ms step (cell 4). |
| fig5f-gcl-latency, fig5g-gcl-example-probability | blocked: data_missing | No. There is no GCL-stimulation condition. |
| fig6b-step-firing-patterns, fig7d-step-firing-unchanged | blocked: data_missing | No condition for these panels exists. |
| fig6c-collaterals, fig6d-axon-length, fig6e-long-mc-axons | blocked: data_missing | No. The archive holds only NWB electrophysiology, with no morphology. |
| fig7-gc-rmp-no-change | blocked: data_missing | No GC recording in CCPA with synaptic blockers is listed. The Figure 1E and 4d GC sweeps in CCPA lack them. |
| fig3d-focal-example | blocked: data_missing | Partly. No focal cell has 3.8 mV amplitude, and only one has a pulse train (1.5 mV). The example is not deposited. |
| fig3e-landd-ppr | blocked: data_missing | Only 1 of 13 experiments has two pulses. Its ratios of 1.61 and 1.14 are both outside tolerance. |
| fig5a-example-probability | blocked: data_missing | Not with the deposited trials. With 3–5 trials per condition, no cell can give a CCPA value within 26.1–31.9%. |
| fig7f-osn-latency, fig7g-osn-spike-count, fig7f-tufted-share-of-spikes, fig7ij-ccpa-osn-spiking-unchanged, and all eight remaining Figure 8 claims (fig8g ×2, fig8f, fig8h, fig8d, fig8-apv, fig8i, fig9f with Figure 9F) | blocked: data_missing (recorded signal not deposited) | The conditions are listed, but cell 5 shows the "responses" equal the command to within 0.13 mV, with nothing locked to the stimulus. The file sizes I compared fit two arrays per sweep, which leaves no room for a hidden recording. Figure 9F also has 3 of 6 cells. |

## B. Problems

1. **[affects a conclusion]** `noise_threshold`, cells 36–37.
   - The 0.25 mV threshold is the author's own assumption, and cell 36 admits it was chosen after seeing how Figure 4 depends on it. The claims file forbids choosing a threshold by its effect.
   - It is calibrated on mitral and tufted cells, then applied to granule cells, whose noise may differ. No granule cell noise was measured.
   - In my synthetic test, 5 true events/s with 0.1 mV noise gave about 36/s at 0.25 mV.
   - Replacing the paper's visual check is reasonable, and all thresholds are shown. fig4b, fig4d and fig4f depend on the choice; fig3b and fig4-adenosine-amplitude-ns do not.

2. **[affects a conclusion]** `step_current`, cell 30. The leak scale is fixed at 7, but cell 4 prints −70.6, −2.2 and −79.4 mV, which gives 68.4/8.8 = 7.8. The leak is under-subtracted by about 10%. This is the only variant with significant CCPA effects, so fig2d should be recomputed.

3. **[affects a conclusion]** Cells 48–49, fig5e. The criterion requires cells whose EPSPs exceed 750 mV/s. No control EPSP in the deposited sweeps does. Reading (b) therefore tests EPSPs that the paper would not call LANDD, and any positive outcome must say so. One cell also shows no failures in control.

4. **[affects a conclusion]** Cells 45 and 48. fig5a's criterion names SWEEPS, and fig5c and fig5e inherit it, but only all sweeps were run. For fig5e a last-half reading could move the CCPA mean. For fig5c a change of outcome is unlikely.

5. **[affects a conclusion]** Cell 22. The fig1ef result depends on the reading (paired raw against percent, all against last-half sweeps). A plain "unaffected" would overstate it, given a 15–36% fall in slope.

6. **[does not affect a conclusion]** `rise_slope`, reading (a). If the trace already starts above 5% of the peak, it still divides 45% of the amplitude by the shortened time. For a true 1000 mV/s ramp it returned 1125, 2250 and 11250 when starting at 10, 30 and 45%. `evoked_epsp` can create this case for onsets under 2.5 ms. Regression was unaffected and gives similar values in cells 42 and 46.

7. **[does not affect a conclusion]** Cell 59, reading (b). It compares a minimum in CCPA with a mean in control, which biases towards hyperpolarization. The author's like-for-like version removes the mTC effect (p=0.12).

8. **[does not affect a conclusion]** Cell 18. One cell spikes on the EPSP. The integral and slope are shown without it, but the peak is not. Its ratio (74%) is above the mean, so removing it would still leave the 200 ms all-sweeps peak near 63%.

9. **[does not affect a conclusion]** Cell 15. With the whole baseline, one latency is −0.64 ms, which is impossible. The 10 ms baseline has no such value and gives the same outcome.

10. **[does not affect a conclusion]** Cell 7. The files label the Figure 2E cells MC, while the paper calls them mTC. The notebook reports this; the fig2e outcomes rest on the panel name.

11. **[does not affect a conclusion]** Cell 59 prints "10 or more sweeps after the control ones" as fixed text, not computed.

**Checked and found correct**
- The detector settings match Larimer and Strowbridge 2008 (1 ms average, second-order 1.4 ms filter, 0.1 mV), which I read.
- Early and late windows and paired tests follow the claims file.
- Units are consistent.
- There is no train/test split, so no leakage, and no selection claim with a chance level.
- I found no misreading of the paper in the passages I compared with the claims file. I did not compare every claim.

## C. What I could not check

- **Command stored as response (cell 5).** I did not open the files. A listing of every HDF5 dataset with its shape for one Figure 7F, 8H and 9F file would settle it.
- **Granule cell noise.** Event rates and noise SD from event-free granule cell stretches, or example traces with detections marked at 0.1, 0.25 and 0.5 mV, would let me judge the threshold.
- **Stimulus times.** `stim_sample` picks from five fixed times. Overlaid traces for each Figure 5E and 3C cell would show whether any steep EPSPs or stimuli were missed.
- **Leak subtraction.** Per-sweep command amplitudes and the result with the correct factor are needed for fig2d.
- **fig5c and fig5e last-half probabilities.** Not printed.
- **Current steps.** A table of injected step amplitudes and durations per condition would confirm that no suprathreshold steps exist for fig6b and fig7d.
- **Protocol rule for conflicting readings.** `docs/protocol.md` and `docs/archives/` were not among my materials. Where readings conflict I used the one the claims file or the printed statistics best support.
