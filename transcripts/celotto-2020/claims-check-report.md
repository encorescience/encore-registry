The checker passes before and after my edits: `claims/celotto-2020.yaml: 18 claims, 18 quotes, 0 statistical values, 0 problems`. The YAML still parses. I changed only the criteria, which are the parts that say how each claim is judged. No claim id, statement, expected value or quote was touched. Nothing is committed.

**Changes, by claim**
- **fig19b-simulated-speed:** This criterion failed on the paper's own numbers. It read "within 1 σ" as a difference smaller than the larger SD, but the paper's 18 ± 6 and 30 ± 8 mm/s differ by 12, which is more than 8. I now read it as the two mean ± SD ranges overlapping, so the difference must be less than the sum of the SDs (12 < 14). The Keta2 value to compare with is now the Figure 14b one, as Section 3.4 says, with the set that drove the simulation as a variant.
- **fig12-spectra-similar:** Arithmetic slip. 0.2 Hz widened by 10% of each peak is 0.56 Hz, not 0.38 Hz. I also marked the threshold as a reading, since the paper gives no measure of "similar".
- **fig12a-keta1-peak** (fig12b uses the same criterion): Taking the peak only above 0.5 Hz is not in the paper. It is now named as a choice, and the peak over all frequencies is reported too.
- **fig10-collective-waves:** Requiring waves in every set of both mice asked for more than the paper says, so it is now per mouse. "Not stereotyped" has no measure in the paper and is now stated to be outside the verdict.
- **fig13-origin-frontal:** The paper does not say whether Figure 13 pools the eight sets, so pooling is now a named reading with per-set maps as a variant. The wider frontal spread in Keta1 is reported but not judged.
- **fig18-simulated-signal:** The paper does not say whether Figure 18 compares filtered signals, so filtered and unfiltered are now both readings. It also gives no direction for the 2.93 ms shift, so the absolute lag is compared.
- **fig19a-simulated-excitability-gaussian:** Section 3.4 compares with Keta2 as shown in Figure 15b, so that is now reading (a). The Keta2 set that drove the simulation, which was the only comparison before, is reading (b).

**Still open** (recorded under `checks`)
- **fig18:** A 2.93 ms lag with a 10% tolerance is far below the 40 ms frame step. The paper names neither the pixel nor how it found the lag, so the outcome rests on the readings in the file.
- **fig15-excitability-means:** The printed scales (10^-3 for Keta1, 10^2 for Keta2) cannot both be right, and the text gives no way to choose between the readings.
- **sim-excitability-map-random and sec31-low-frequency-band:** The paper judged these by eye and names no test. The criteria use measures that are not in the paper (Moran's I, half-peak, power ratio), and they are marked as such.
- **Toy Model:** Equations 4 to 6 are missing from the text read, and the Down firing rate is not given. The file's assumed values for these stand.

Every main finding has a claim, and all claims come from this paper. The file is ready for an attempt: the last check has `ready: true`.
