**A. Outcomes** (16 claims, from the claims file)

| Claim | Outcome | Reason |
|---|---|---|
| sim-detection-accuracy | not_reproduced | Pooled recall is 97–99.5%, inside tolerance, but pooled precision is 69–81% under every reading and seed, against 100 ± 10 (cell 22). At 5 dB precision falls to 51–63%. |
| sim-ae-5db-higher | reproduced | Reading a with the claim's seed gives 6 of 6 comparisons p < 0.05 with 5 dB higher (cell 24). This is fragile: other seeds and readings give 4–5 of 6, and the 10 dB offset tests sit at p 0.02–0.06. |
| sim-ae-decreases-with-snr | reproduced | With the claim's seed, mean and median AE fall at every step for onset and offset under readings a, b and c (cell 26). Under other seeds, 20 dB is still below 5 dB in every run. |
| sim-ae-stable-above-5db | not_reproduced | The 10/15/20 dB Kruskal-Wallis test is significant for offset in all 15 reading×seed runs, and for onset in 12 of 15 (cell 28). |
| sim-td-within-5ms | partially_reproduced | Reading a with the claim's seed gives 12 of 16 values within ±5.5 ms, which meets the partial cut-off (cell 30). Every other seed and reading gives 7–11, and the 5 dB values reach about ±19 ms. |
| table1-td-values | not_reproduced | At most 6 of 8 means are within the reported SD, and 0 of 8 SDs are within 10% in every run (cell 32). The simulated TD SDs (11–76 ms) are 3–10 times the paper's. |
| snr-denoising-improves | reproduced | In all 36 readings all 60 signals rise, and both non-paired tests give p < 0.05 (cell 36). The SNR levels themselves do not match the paper (see the next row). |
| table2-snr-summary | not_reproduced | The best reading has 2 of 6 means and improvements within tolerance and 5 of 14 values overall. No reading reaches half (cell 38). |
| table2-per-subject-snr | not_reproduced | The most subjects with all four values within 10% is 1 of 30, under any reading or matching (cell 40). |
| stride-count | not_reproduced | Both legs give 13,917 cycles (12,854 kept), below the 14,683 lower bound; per leg about 6.9k. Bursts per subject (at least 180) do pass (cell 43). |
| fig8-cwt-dt-population | not_reproduced | 0 of 24 readings have both subject-mean tests non-significant. The CWT early-stance offset is about 370 ms against 70–115 ms by DT (cell 47). The DT reference is miscalibrated (problem 1), so confidence is low. |
| fig8-cwt-dt-each-subject | not_reproduced | 48–59 of the 60 per-subject tests are significant in every reading, and 43–56 after Bonferroni (cell 49). |
| same-number-of-intervals | not_reproduced | CWT finds 41–65% fewer intervals than DT under the claims-file readings, and the closest of any variant is 41.5% (cell 45). |
| fig7-early-stance-late-swing | reproduced | Late swing has the highest mean occurrence, and early stance and late swing appear in 29–30 subjects, for cwt_a, cwt_b and cwt_c (cell 51). This carries little weight: occurrence is 0.84–1.00 in every phase (problem 4). |
| fig9-max-frequency-swing-higher | partially_reproduced | Read literally, 9 of 48 readings meet both conditions, which would count as reproduced. But each "peak higher" in those rows is 449.x against 450.0 Hz at the top of the scale grid. "Mean higher in swing" holds in most fmax_b readings (cell 53). |
| fig10-min-frequency-variable-in-stance | not_reproduced | Stance SD exceeds swing SD in 1 of 48 readings, and fmin is pinned near the 20 Hz bottom of the grid (cell 55). |

None of the claims is treated as blocked. The six simulation claims are tested on signals the notebook generates, which the claims file allows (`data: elsewhere`). The paper gives no chance levels.

**B. Problems**

1. **The primary DT reference sets its noise level from the denoised signal** [affects a conclusion]. This is in `process_leg` and `noise_sigma`, through `DT_CONFIGS["dt"]` and the SNR mask `"denoised"`.
   - On a synthetic test (40% true activity, 15 dB), noise_sigma from the denoised signal was 0.052 against a true 0.637. The DT active fraction came out 0.69 against 0.40.
   - Taking the noise from the band-passed signal gave 0.41, with 98.9% agreement.
   - The walking data shows the same failure: DT marks 75–84% of samples active (cell 45).
   - The "denoised" mask drives the primary readings of fig8, same-number-of-intervals and table2. Only the "bandpassed" variant is sound, and its active fraction is never printed.
   - The detector is also not Bonato's procedure as the claims header names it ("m and r0 set from the measured noise variance and SNR"). It fixes m = 15 and p_zeta = 0.05, with no dependence on SNR.
2. **The frequency measures saturate at the edges of the scale grid** [affects a conclusion]. In `scales_for` (32 scales, 20–450 Hz) and `coscalogram_intervals`, fmin_b averages 20.00 Hz, fmin about 21 Hz, and fmax_b is often exactly 450 Hz. The fig9 and fig10 outcomes are therefore set by the grid limits, and no other scale range is run, so the outcome could change under a different scale choice.
3. **The simulation design was run under one reading only** [affects a conclusion]. In `simulate_muscle` and `simulate_pair`, σ is treated as the SD of the time envelope. The paper says "the variation in σ was achieved according to the desired value of the SNR", which suggests σ is an amplitude parameter. The overlap and duration ranges are also the author's own values. The TD SDs are 3–10 times Table 1's, so all simulation outcomes depend on this one design.
4. **Seed dependence decides two outcomes** [affects a conclusion]. Cells 24 and 30 show that only the claim's seed gives sim-ae-5db-higher 6 of 6 and sim-td-within-5ms 12 of 16. The other four seeds give 4–5 of 6 and 10–11 of 16, which would downgrade both claims. The notebook does not say this.
5. **fig7 passes trivially** [affects a conclusion]. Every phase has occurrence 0.84–1.00 (cell 51), so the late-swing ranking rests on differences of about 0.003. In the synthetic test, the 1% |C| rule found three intervals for a single true overlap (`coscalogram_intervals`): it marks regions where one muscle is active and the other carries only residual noise. This is the paper's rule, but it means the fig7 pass is not evidence that co-contraction is specific to those phases.
6. **The 30 ms merge-and-drop rule is the author's own** [does not affect a conclusion]. It is stated as an assumption (`clean_mask`, `CWT_CONFIGS`) and is applied in every simulation. The unmerged variant is run only on walking data, where it gives about 42 runs per stride, and no outcome would flip.
7. **Subject selection** [does not affect a conclusion]. Cells 6 and 40 show:
   - The paper's Table 2 gives different values for subjects 13 and 28, so the paper had a distinct subject-28 recording.
   - The archive's S28.dat is byte-identical to S13.dat in both 1.0.0 and 1.0.1, so that recording is missing from the archive (data_missing for that row of table2-per-subject-snr).
   - The notebook keeps S31, which has no age, height or weight in Subject_info.csv and may be the subject the paper excluded on BMI.
   - No outcome changes, because at most 1 of 30 subjects matches.
8. **"Raw" SNR is measured after the 20–450 Hz band-pass** [does not affect a conclusion]. This is in `process_leg`. The paper does not define raw, and Table 2 fails under all readings anyway.
9. **The CWT has a small time shift** [does not affect a conclusion]. In `cwt_db4` and `CWTBank`, an impulse peaks 0–6 samples (up to 3 ms) early at the larger scales. This is small next to the AE values.
10. **Precision counts split detections as true positives** [does not affect a conclusion]. In `run_simulation` and `sim_summary`, every fragment that overlaps the ground truth counts (101 true positives from 100 pairs at 5 dB, reading c). This is lenient, and precision still fails.

I found no place where the claims file misreads the paper. I checked the methods, quotes and statistics passages against `paper/`.

**C. What I could not check, and the output that would settle it**

- **Any plausible DT setting.** I could not tell whether any DT reading reproduces fig8 or same-number-of-intervals. The notebook needs the active fraction for `dt_rawsigma`, and the per-subject TA and GL activation timing as percent of gait cycle compared with known patterns.
- **How much of each stride CWT marks.** The notebook needs the fraction of each stride covered by CWT intervals for every reading.
- **Frequency saturation.** The notebook needs the share of co-contractions whose fmax is 450 Hz or fmin is 20 Hz, and fig9/fig10 rerun with a wider scale range such as MATLAB's default scales.
- **Strides from all 31 records.** The notebook needs the stride count with S28 included (from `strides_all`) and strides per minute per record. As a rough check, 129 minutes at 1.07 s per stride is about 14,500 over both legs, which suggests 16,315 cannot be reached from these files.
- **Simulation alternatives.** The notebook needs simulation precision without the 30 ms rule, a run under the amplitude reading of σ, and a plot of one simulated pair to compare with Figure 2.
- **The paper's figures.** Figures 4 and 7–10 were not available as images, so no plotted values could be compared.
