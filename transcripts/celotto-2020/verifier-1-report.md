**Verifier report, round 1: Celotto et al. 2020 (doi:10.3390/mps3010014) on EBRAINS:QFZK-FXS v2**

The claims file has 18 claims. The notebook tests all 18 and treats none as blocked. I did not have the attempt record, so all counts here come from the claims file and the notebook's outputs. The paper states no chance levels.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig5-mask-counts | reproduced | Cell 16: 9 of 16 sets pass under O4 (a) and 5 of 16 under O4 (b). Keta2 t6 has 5564 pixels and 1441/1338 macro-pixels (any/all), both within tolerance. The mask level (Otsu) is the author's assumption. Cell 17 shows the counts move about ±5% when the level changes by ±10%. |
| fig12a-keta1-peak | reproduced | Cell 21: one set out of eight, Keta1 t8, peaks at 1.725 Hz under every O2/O3 reading. That passes the criterion's reading (a), "any single set". The other sets peak at 0.55–1.4 Hz, and the eight-set average peaks at 1.0–1.225 Hz, which fails reading (b). Figure 17's legend says Figure 12b is a single set, which supports reading (a). |
| fig12b-keta2-peak | not_reproduced | Cell 21: no Keta2 set reaches [1.71, 2.09] Hz under any reading. The highest is 1.5 Hz (t4) and the average is 1.3 Hz. |
| fig12-spectra-similar | reproduced | Cell 23: under every reading both peaks lie in 0.5–4 Hz. They differ by 0.075–0.30 Hz (averages) and 0.15 Hz (medians), all under the 0.56 Hz threshold. |
| sec31-low-frequency-band | reproduced | Cell 25: readings (a) and (b) both hold for every set and for the averages of both mice. The 3–12.5 Hz maximum is at most 0.37 of the peak, and the power ratio is at most 0.137. |
| fig10-collective-waves | reproduced | Cell 27: each mouse has 422–487 global waves under every O1/O5/lag-rule reading. The median interval is 0.654–0.702 s, inside 0.3–2 s. |
| fig13-origin-frontal | reproduced, but it depends on orientation | Cell 30, "mirrored" orientation (anterior on the left, which follows from the paper calling the imaged hemisphere "left", with medial up): the anterior third holds 0.57/0.65 of origins and the anterior half 0.67/0.81. 12 of 12 readings pass, and Keta1 has a posterior-medial local maximum. Under the descriptor's literal "left = caudal", 0 of 12 pass (0.27/0.11). See problem 1. |
| fig14a-keta1-speed | reproduced | Cell 34: Keta1 means are 19.7–27.0 mm/s across all 72 readings, all within 26 ± 8. The main reading gives 27.0 ± 11.6, so the SD is larger than the paper's 8. |
| fig14b-keta2-speed | reproduced | Cell 34: Keta2 means are 24.2–30.6 mm/s, all within 30 ± 8. The main reading gives 30.6 ± 9.8. |
| fig14-speeds-consistent | reproduced | Cell 34: the difference between mice is 1.2–5.0 mm/s, below the smaller SD in 72 of 72 readings. |
| fig15-excitability-means | not_reproduced | Cell 36: no reading matches as printed or on a shared power of ten (0 of 24). Means are about 17–37 s⁻² (0.03–0.06 per frame²). The ratio Keta2/Keta1 is 1.00–1.26, so "compatible" holds, but the values themselves fail. |
| fig15-excitability-skewed | not_reproduced | Cell 38: no reading has positive skew with median below mean in both mice. Skew runs from −0.35 to 0.19, and the median is above the mean in 15 of 16 rows. |
| fig16-excitability-map-central | not_reproduced | Cell 40: readings (a) and (b) fail for every mouse and reading. The maxima sit on the top edge (row 0), and a variant without a two-pixel border also fails. The maps show gradients toward the top/right, not a central peak. |
| fig17-simulated-spectrum | reproduced | Cell 44: reading (a) holds for 6 of 8 Keta2 sets (t2 and t9 fail) under every seed and both Down rates. Reading (b) holds for 3–5 of 8. The match is close to built in, because the simulation is driven by the set's own minima. |
| fig18-simulated-signal | not_reproduced | Cell 47: 0 runs fall within 2.93 ± 0.293 ms. Median absolute lags are 5–519 ms; the closest set is t6 at 5.4 ms. |
| fig19b-simulated-speed | not_reproduced | Cell 49: pooled simulated speeds are 2.96–8.16 mm/s; 0 of 24 readings pass for every seed. Per set (cell 50) the range is 3.8–8.7 mm/s. See problem 2. |
| fig19a-simulated-excitability-gaussian | not_reproduced | Cell 52: reading (a), against Keta2's Figure 15b distribution (skew −0.037), passes 0 of 8 sets under all seeds, because simulated \|skew\| is about 0.2–0.5. Reading (b) passes 3–4 of 8 sets, which is no better than a coin flip across sets. |
| sim-excitability-map-random | partially_reproduced | Cell 54: under Down rate 1 (O9 a), 4–6 of 8 sets show no significant structure. Under Down rate 5 (O9 b), only 1 of 8 does. Simulated Moran's I is at most 0.32, against 0.83–0.95 for Keta2. |

### B. Problems

1. **[affects a conclusion: fig13]** `origin_stats`, cells 29–30: orientation decides the outcome. The data descriptor says both "left = caudal, up = medial" and "specular". The paper calls the imaged hemisphere the left one, which puts anterior on the left. The notebook runs both orientations but states no choice. I chose "mirrored" based on the paper's own wording, not the data. Two further issues in the same cell:
   - The posterior-spot test (any raw 3×3 local maximum in the posterior-medial third) cannot separate the mice. Keta2, which the paper says has no spot, has 20–34 such maxima. The statistic that does separate them is the posterior-medial peak relative to the map maximum: 0.46–0.76 for Keta1 against 0.14–0.30 for Keta2. This is a weakness in the claims file's criterion.
   - Origins concentrate on the edge of the illumination mask (cell 31 figure).
2. **[affects a conclusion: fig19b, also fig19a and sim-excitability-map-random]** `toy_model`, cells 42 and 49: simulated speed doubles when the Down rate goes from 1 to 5 spikes/s (about 4 to 8 mm/s), because with about 10 neurons per pixel Poisson noise dominates the transition times. The paper does not give the rate. The claims file's O9 allows only 1 and 5, and speed was still rising at 5. The not_reproduced outcome therefore rests on a range of readings that may not include the paper's value. I am reporting this as a limit of the claims file, not an error in the notebook.
3. **[does not affect a conclusion]** `normalize`: it divides by the maximum, while Section 3.1 says "absolute maximum". The docstring says the notebook reports both; it reports neither. This changes excitability only by a factor of up to about 2, far short of the roughly 30× gap in fig15. It does not change transition times.
4. **[does not affect a conclusion]** `lags_for`, cell 47: the cross-correlation peak search is clipped to ±10 frames. Peaks that hit the boundary (t9 reaches 400 ms, the cap) are reported as if they were real lags. This does not change the outcome.
5. **[does not affect a conclusion]** Cell 52: reading (a) uses only one Keta2 distribution (N = 6, O2 a, all minima), although fig15 spans O1/O2/O7 readings. Keta2's \|skew\| under the other readings (at most 0.35, cell 38) is still mostly below the simulated values, but kurtosis for those readings is not shown.
6. **[does not affect a conclusion]** Cells 4 and 11: the archive metadata disagree with the paper: strain GP5.5 vs GP5.17, "3 subjects", TissueSample "Ketamine II t3" vs file t4, and "field of view of 5,2 mm2". These are printed but not discussed. If 5.2 mm² were an area, pixels would be about 23 µm and every speed would scale by about 0.46, moving fig14 out of tolerance. The notebook uses the paper's 50 µm. That is the right choice for testing the paper, and the visible anatomy is consistent with it.
7. **[does not affect a conclusion]** fig12a passes on one set out of eight. The criterion allows this, but the result is fragile: the eight-set average is 1.0–1.225 Hz.

I re-tested `minima`, `wave_speed`, `wavehunt`/`wavehunt_local` and `lognormal_kernel` on synthetic inputs, and all behave correctly:
- `minima` recovers the vertex and the coefficient a exactly.
- `wave_speed` returns 25 mm/s for a planar wave, including a diagonal one.
- Both WaveHunt variants split 5 synthetic waves correctly.
- The kernel's mode is at 4 steps, and it falls to half its peak by about 480 ms, consistent with the paper's t_half of 0.5 s.

Reusing global-wave indices from the normalize-after run for the normalize-first excitability (cell 36) is valid, because both are positive rescalings of the same filtered signal and so have the same minima.

### C. What I could not check

- **The true image orientation (fig13).** I would need the descriptor's orientation figure or the paper's Figure 1 atlas overlay set against a mean image. Missing output: a mean image with the vasculature annotated, or the descriptor figure placed next to the mask.
- **Whether WaveHunt stopped at `min_lag` without reaching unicity.** `final_lag` is computed but never printed. Missing output: final lag per set and reading.
- **The absolute-maximum normalization variant**, promised in the helper docstring and not in the notebook.
- **Keta2 excess kurtosis under the other O1/O2/O7 readings (fig19a).** Missing output: kurtosis columns in cell 38.
- **Simulated speed at Down rates above 5 spikes/s (fig19b).** A sweep would show whether the paper's 18 mm/s can be reached at all.
- **Item 4 (blocked claims):** there are none, so I did not query the archive. The notebook's v2 file list (cell 3: 8 + 8 RAR sets, plus descriptor and metadata) matches the claims file's data description.
