**A. Outcomes** (all 21 claims in `liu-2025.yaml`)

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-oblique-vessel-contamination | blocked (data_missing) | The archive's 12 assets are only FSD/SSD Contrast and Fitting files (API asset list, cell 19). There is no oblique-illumination recording. |
| fig1c-tau-c1-means | blocked (data_missing) | Oblique data are absent. The epi value of 0.36 ± 0.036 ms is matched only by sub-001 (0.373 ms over all pixels). sub-002 (0.264) and sub-003 (0.445) do not match (cell 24). |
| fig1c-tau-c2-epi-vs-oblique | blocked (data_missing) | Oblique data are absent. The epi part can be computed, and it fails in every mouse: mean tau_c2 is 2.25, 2.98 and 2.92 s against 1.8 ± 0.18 (cell 24). This only counts if Figure 1 uses one of these baselines. |
| fig1d-fit-accuracy | blocked (data_missing) | Oblique data are absent. The epi part holds: median R is 0.98 to 0.999, and the median correlation is higher still (cells 15, 24). |
| fig1d-epi-higher-kssd | blocked (data_missing) | There is no oblique recording. |
| beta-calibration | blocked (data_missing) | There is no phantom recording in the archive. The stored FSD beta is 0.6992 (cell 9), but that is a fitting constant, not the phantom measurement. |
| fig2a-fsd-highest-in-vessels | reproduced | For 3 mice × 2 masks, vessel medians exceed parenchyma medians for both rho1 and 1/tau_c1 (cell 28). The 1/tau_c1 half is true by construction (problem 3). |
| fig2b-rho2-lower-in-vessels | partially_reproduced | Mean rho2 is lower in vessels in 6 of 6 cases. The two compartments' 1/tau_c2 differ by +10.9% to +27.4%, so none is within the 10% bound (cell 30). |
| fig2c-rho2-means | partially_reproduced | Both means fall within tolerance only for sub-003 with mask b (0.0260 / 0.0386). The parenchyma mean matches in 4 of 6 cases, the vessel mean in 1 of 6 (cell 32). The paper does not say which mouse Figure 2 shows, and the vessel mask is an assumption. |
| fig2c-rho2-not-zero-in-vessels | reproduced | At least 99.99% of vessel pixels have rho2 above 0.0028 in every mouse and mask (cell 34). |
| fig3a-permanent-fsd-reduced | reproduced | Reading (b) holds for sub-001 in all 6 boxes. This includes the box centred on the SSD minimum, which was not chosen on FSD: 0.188 at 0.5 h, and below 0.3 throughout (cell 41). Reading (a) fails everywhere, because values reach 0.21 to 0.29 by 48 h. |
| fig3c-permanent-core-expands | blocked (data_missing) | The archive holds no OCT data (asset list confirmed). |
| fig3b-permanent-ssd-fourfold-1h | reproduced | For sub-001 the 1-h ratio is 0.18 to 0.23 in all 6 boxes, including the FSD-chosen boxes (cell 43). For sub-002 it fails with the FSD-chosen centre (0.94 to 0.98), so the result depends on the mouse choice (problem 2). |
| fig3b-permanent-ssd-region-contracts | blocked (data_missing) | The OCT-overlap part cannot be tested. The area part holds for sub-001 and sub-002 at both thresholds (cell 45). |
| fig3d-permanent-ssd-half-baseline | reproduced (fragile) | For sub-001 under reading (a), the mean from 3 h on is 0.482 to 0.493 in the SSD-centred boxes and 0.457 in the 300-px FSD box. It exceeds the 1-h value, and FSD stays below baseline (cell 47). It fails for the 75/150-px FSD-centred boxes (0.424, 0.438), under reading (b) everywhere, and for sub-002 (0.87 to 1.45). |
| fig4a-transient-fsd-reduced | partially_reproduced | The value is below 0.2 at 0.5, 1 and 1.5 h only in the box centred on the FSD minimum, which was chosen on the tested quantity. It fails in the notebook's main SSD-centred box (0.23 to 0.30). Field-wide the median is 0.24 to 0.34, and only 8 to 26% of pixels are below 0.2, so "widespread" is not supported (cell 49). |
| fig4b-transient-ssd-region-contracts | reproduced | The region is present at 30 and 60 min, and the 90-min area is smaller than the 60-min area for both thresholds and all three variants (cell 51). |
| fig4-reperfusion-fsd-recovers | not_reproduced | With the first post-release map, which is the claims file's rule, vessel 1/tau_c1 is 0.48 to 0.53 of baseline, far from within 10% (cell 53). The second post-release map passes (0.96 to 1.27). See problem 5. |
| fig4b-transient-ssd-falls-then-recovers | partially_reproduced | The core value is lower after release in all boxes. The region returns to baseline by 5 h only at the 0.5 threshold with registration (ratio 0.0995, on the edge) or with smoothing. It fails unregistered (0.138) and at 0.75 in every variant, where the 5-h area is 0.63 to 0.70 against 0.61 to 0.63 at 1.5 h (cell 55). |
| fig4d-transient-ssd-half-to-quarter | not_reproduced | No box has both values within tolerance. The FSD-centred box gives 0.75 to 0.78, then 0.25 to 0.28. The SSD-centred box gives 0.46 to 0.58, then 0.42 to 0.48 (cell 57). |
| fig4d-transient-above-baseline-late | reproduced | In the core, both rates are above 1 at 7, 24 and 48 h in all boxes. Outside the 300-px box, the median ratio is 2.1 to 2.2 for 1/tau_c1 and 1.05 to 1.53 for 1/tau_c2 (cell 59). |

**B. Problems**

1. [affects a conclusion] `lsci.core_center` / cell 36. The stroke-core box is placed at the minimum of the smoothed ratio of the very rate being tested. Centre (a) is used for the FSD claims fig3a and fig4a, and centre (b) for the SSD claims fig3b and fig3d. This selection pushes the outcome towards reproduction. fig4a passes only under the FSD-chosen box.
   - Separately, 4 of the 6 centres sit at column 919, exactly the 160-px edge limit (sub-001 b, sub-002 b, sub-003 a; sub-001 a is at 904). The true minimum lies outside the allowed area, so the box position is set by the edge constraint and not by the data.
   - The two readings put the core up to 520 px apart (sub-003: columns 919 vs 401).
2. [affects a conclusion] Cell 4: sub-001 is taken as the paper's permanent-occlusion mouse. The only evidence is that its mean tau_c1 (0.36 ms) matches Figure 1. Against that:
   - The same baseline's mean tau_c2 is 2.2 s, against the paper's 1.8 s.
   - Neither female's recorded age (P31W, P32W) matches the paper's 21-week female.
   - The archive has 3 subjects while the paper has 2, and the notebook does not explain the third.
   
   With sub-002, fig3d fails, and fig3b fails under the FSD-centred box.
3. [affects a conclusion] `vessel_masks` (both readings). Vessels are defined as pixels with high 1/tau_c1, so the 1/tau_c1 half of fig2a holds by construction. Only the rho1 half is an informative test. The vessel-side rho2 mean in fig2c also depends on this definition, and no percentile other than the 90th was run.
4. [affects a conclusion] `register`, and AREA in cells 39 and 55. fig4b-falls-then-recovers passes at 0.0995 against a 0.1 cut-off only after registration, which is the author's assumption. Without registration the ratio is 0.138 and the claim fails.
5. [affects a conclusion] Cells 10 and 48. The chronological order of sub-003's three maps stamped 1.5 h is assumed to be the stored order. The only support is that FSD rises across them (0.24, 0.54, 1.04). Nothing in the metadata confirms the order. fig4-reperfusion flips between the first and second post-release map, and fig4d and fig4b-falls also use index 4.
6. [does not affect a conclusion] Cells 9 and 15. The deposited FSD fits use beta 0.6992, while the Methods give 0.72. The refitted SSD tau differs from the stored value by a median of +15% for sub-001 (up to +30%). So the deposited maps do not exactly follow the stated Methods. The notebook prints both facts but does not discuss them.
7. [does not affect a conclusion, apart from item 4] `register`. Several time points return a shift of (0, 0) with peak correlation of only 0.14 to 0.36 (sub-001 at 5, 7 and 24 h; sub-002 at 3 to 24 h). These may be failed estimates and not true zero shifts. No overlay or before/after alignment check is shown. The docstring says "ROI means barely move" without registration, but no unregistered ROI values are printed. On synthetic shifted maps, `estimate_shift` and `shift_map` recover shifts exactly (my test: (10, -18), (-26, 0), (44, -24), (0, -46)). `k_fsd`, `k_ssd` and `fit_pixel` give the correct limits and recover their parameters.
8. [does not affect a conclusion] Cell 26. The claims file's field-mean beta' reading was not run for fig2c-rho2-means. Using the deposited per-pixel beta' is defensible, because cell 15 shows it equals K² at 1 s per pixel.
9. [does not affect a conclusion] Cell 59. "Outside the 48-h OCT outline" is replaced by "outside a 300-px box", a stated assumption. Ratios there are around 2, so the choice cannot change the result.
10. Claims-file readings, reported and not corrected:
    - fig4-reperfusion: the file fixes "first measurement after release" as the paper's 1.5 h post-reperfusion map. The data hold two post-release maps, both stamped 1.5 h, and the paper's Figure 4 shows one of them without saying which. The outcome depends on this choice.
    - fig4a: the criterion tests only the core ROI, while the quoted statement says "widespread".
    - Header: the paper's 21-week female matches no subject in the archive.

**C. What I could not check, and the output that would have let me**

- Where the boxes sit relative to the visible stroke territory. Needed: the box outlines drawn on the 48-h and 1-h maps, and the location of the ratio minimum with no edge limit.
- ROI ratios without registration. Needed: the cell 36 table computed on the raw Tau maps.
- Registration quality. Needed: band-passed correlation before and after the shift for each time point, plus an overlay at the time points where the shift was (0, 0) with a low peak.
- The order of the three 1.5-h maps. Needed: any per-frame acquisition time or description in the NWB files, or a statement that none exists.
- Whether sub-001 and sub-002 are the same animal. Needed: cross-correlation of their baseline vessel patterns.
- How sensitive fig2c is to the mask. Needed: vessel and parenchyma mean rho2 at the 85th and 95th percentile vessel thresholds.
