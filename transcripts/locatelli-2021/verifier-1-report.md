**A. Outcomes** (the claims file has 30 claims: the notebook tests 7 and blocks 23)

| Claim | Outcome | Reason |
|---|---|---|
| golgi-passive-properties | not_reproduced | IV files, 6 cells kept after the basal-current exclusion (cell 21): tau 326–867 µs and Rin 228–252 MΩ. None of the 20 reading combinations has either value within tolerance, and neither does the all-cells variant (cell 22). One variant is on the edge (problem 2). |
| golgi-resting-potential-firing | blocked (data_missing) | The archive holds only voltage-clamp IV and EPSC files; I checked the data-proxy listing (26 objects) and the descriptor. There is no current clamp. |
| golgi-morphology | blocked (data_missing) | There are no images in the archive. |
| sepsc-frequency-poisson | blocked (other) | Every reading gives about the same rate on the inverted trace (cell 26: rate minus inverted is −10.8 to +2.8 Hz). The detector is counting noise, so it does not measure sEPSC frequency. The 2–94 Hz rates cannot support not_reproduced. The p(1) formula is right (0.0407 at 3.4 Hz). |
| fig1c-isolated-mepsc-latency | blocked (data_missing) | None of the 3 eligible cells is an isolated m-EPSC cell under any reading (cell 33), so there is no peak latency to compare. At the paper's rate, the chance of finding none in 3 cells is 0.48, which the notebook computes correctly. Only the variant that treats each file as a unit finds one (130519_0022, onset 2.16 ms), and the other files of that same cell are multimodal. |
| fig1c-multimodal-latency | not_reproduced | The mean first peak over the 3 cells is 1.83–1.90 ms (onset) or 2.72–2.82 ms (peak), against 2.04 ± 0.05. That is 0 of 32 readings (cell 36), and 0 of 16 in the per-file variant (cell 38). Low power: the tolerance is an SEM over 85 cells, while the mean here is over 3 cells, two of which are individually 2.02 and 2.08 ms. |
| fig1c-isolated-depsc-latency | blocked (data_missing) | No eligible cell falls in this class. Only Subject06 does, and it was excluded for a basal current of about −310 pA. Under peak latency its peaks are 4.07 and 6.6 ms, both within tolerance (cell 41). |
| 23 plasticity/Table 1 claims (fig2ab-ltd-tbsdep … table1-vhold-not-different) | blocked (data_missing) | I checked the archive: 8 IV and 9 EPSC voltage-clamp files only, with 30 sweeps at 0.1 Hz per EPSC file. There is no TBS, current clamp, drug, imaging, 10–15 min baseline or 30 min follow-up. No part of these claims can be tested. |

**B. Problems**

1. [affects a conclusion] `golgi.detect` and `spontaneous_rate` (cells 25–27):
   - The detector measures amplitude from the highest point in the preceding ≤2 ms to the trough, which is effectively peak-to-peak.
   - The noise SD is taken after clipping at 3 SD, which shrinks it.
   - On synthetic white noise, filtered at 1.5 kHz with no events, I get 66 Hz at k=3 (108 Hz unfiltered).
   - On the real data, every reading's rate roughly matches its inverted-trace null.

   The sEPSC readings are therefore not measurements, and the claim should not be scored as not_reproduced.
2. [affects a conclusion] Passive properties, cell 22. The 1, 2 and 5 ms single-exponential fit windows were run only on the 20 kHz IV files, never on the 50 kHz EPSC test step. The paper says currents were digitized at 50 kHz; cell 18 shows the IV files are 20 kHz.
   - The EPSC-step variant prints Rin−Rs = 187 MΩ (cells with basal current ≥ −150 pA, reading f, n = 3) with no tolerance flag. From the per-file values I get 187.4, inside 176.7 + 10.8 = 187.5.
   - Under the criterion ("from responses to voltage steps"), this combination would make the claim partially_reproduced.
   - I rate it not_reproduced only because the descriptor ties the passive parameters to the IV protocol, and this result rests on n = 3 and a 0.1 MΩ margin.
3. [does not affect a conclusion] `evoked_latencies` uses the zero-phase (filtfilt) 1.5 kHz Bessel filter for detection, and no unfiltered latency reading was run (cell 29). On synthetic EPSCs this filter moves the onset up to 0.1 ms earlier and the peak up to 0.16 ms later. That is not enough to close the gap from 1.85 to 2.04 ms.
4. [does not affect a conclusion] `classify` uses mono_range = (1, 3) ms, which is the author's own choice. Subject06's first onset peak is at 3.2 ms (SD 0.36), so a 3.5 ms bound would make that cell multimodal. Subject06 is excluded anyway.
5. [does not affect a conclusion] `multimodal_means` (cell 36) takes cs[0] as the "first narrow peak" without checking its width or the 1–3 ms range. For the BIC fits, the class was decided from a different fit (visible-peaks rule, onset).
6. [does not affect a conclusion] Unit of analysis: the files of a subject folder are pooled as one cell. This assumption is stated, and the per-file variant gives the same outcome. Subject02's holding current drifts from −35 to −99 pA and its Rin from 187 to 142 MΩ across its files.
7. [does not affect a conclusion] The IV files record a DAC holding of 0 mV. The notebook assumes −70 mV from the protocol name "Iv-70s"; that is reasonable, but the basal-current exclusion depends on it.
8. [does not affect a conclusion] sEPSC stretch (a) includes 64.5–150 ms after the stimulus, where late evoked activity may persist. Stretch (b) covers this.
9. [does not affect a conclusion] I tested `passive` on a synthetic step (tau 250 µs, Rin 180 MΩ, Rs 10 MΩ) and it recovers all three exactly. Units (mV/pA × 1e3 → MΩ) and `poisson_p1` are correct. Note the paper's Rs is 7.8 ± 0.5 MΩ, while the IV files give 10–36 MΩ, so these may not be comparable recordings.

**C. What I could not check**

- **sEPSC detector recovery:** I could not test how well it recovers synthetic events injected into the real noise. A notebook cell doing that would settle whether any threshold gives a usable sEPSC rate.
- **Short-window fits on the 50 kHz test steps:** tau_vc fits (1, 2, 5 ms) and tolerance flags for the EPSC-step passive variant were not run. Printing them, with the exact Rin−Rs mean, would settle problem 2.
- **Unfiltered latency histograms:** the first-peak means without the 1.5 kHz filter were not shown.
- **Other dataset versions:** I did not query the Knowledge Graph to confirm v1 is the only version; I checked only the data-proxy listing and the descriptor.
- **Figures:** the latency histogram plots were not visible to me (they are image outputs), so I relied on the printed fits.
