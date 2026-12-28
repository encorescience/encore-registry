**A. Outcomes**

| Claim | Outcome | Reason |
|---|---|---|
| table1-cohort-link | reproduced | All 29 Table 1 rows match exactly one distinct dataset subject (cell 21). The subject left over, dataset 16, has no processed 4 cmH2O deep file. Its raw InhaleDeltaP has a median of 0 ADC and is zero in 77% of samples, against medians of 1568 or more in all others (cells 15, 21). Asthma and smoking flags agree 29 of 29. |
| fig1-single-tape-poor | reproduced | In all 8 B/V/P combinations, chest R2 (0.67–0.70) and abdomen R2 (0.56–0.59) are below the scaled-sum R2 (0.71–0.74) (cell 28). |
| fig3-scaled-sum-weight-r2 | reproduced | R2 is 0.774–0.801 against the paper's 0.79 ± 0.079, 8 of 8 combinations (cell 30). |
| fig2-scaled-sum-r2 | reproduced | R2 is 0.706–0.735 against 0.72 ± 0.072, 8 of 8 (cell 32). |
| unscaled-sum-r2 | reproduced | Per kg 0.751–0.778 (paper 0.75) and in L 0.697–0.727 (paper 0.69). Both are within tolerance in 8 of 8 (cell 34). |
| weight-normalisation-improves | reproduced | Weight normalisation raises R2 by 0.066–0.073 for the scaled sum and 0.052–0.059 for the unscaled sum, 8 of 8 (cell 36). Scaled beats unscaled everywhere (reported, not judged). |
| fig3-offset | reproduced | Reading (a), the zero-motion crossing, gives 0.73–1.20 mL/kg, within 1 ± 0.5 in 8 of 8. Reading (b) gives 1.56–1.90 and fails everywhere (cell 38). One reading is enough. |
| fig5-subject-specific | reproduced | Median per-subject R2 is 0.835–0.899 against a pooled 0.774–0.801. Between 19 and 22 of 29 subjects are above the pooled value (cell 40). |
| fig4a-women-less-variable | reproduced | Women are less variable under all three readings and all combinations (cell 43). Residual SD is 1.7–2.0 mm for women and 4.2–4.7 mm for men, a factor of about 2.4. That is larger than the paper's "slightly". |
| fig4b-asthmatics-differ | reproduced | Subject 6 has R2 0.83–0.89 and subject 15 has 0.92–0.93, both at or above the pooled R2. Their slopes are 2.2–2.3 and 0.85–0.89; the gap (1.34–1.43) exceeds the IQR of the other 27 subjects' slopes (0.41–0.61) in 8 of 8 (cell 45). |
| fig4c-vapers-lower-expansion | reproduced | The dataset separates vapers, so the criterion's group is Table 1 subjects 3, 8, 15, 27 and 28. They are lower under measures (i), (ii) and (iii) in all combinations (cell 47). Reading (a) (15, 17, 25) fails measure (i), but it is not the group the criterion directs. |
| fig6-8-consistent-within-subject | reproduced | In all three ZEEP trials the Kruskal-Wallis p is at most 2.6e-23 and the within-subject IQR is below the between-subject IQR, for all 4 B/P combinations (cell 51). Among the other trials, 4 cmH2O panting fails in 3 of 4 combinations. |
| fig8-panting-dominance-varies | reproduced | In ZEEP panting, 21 subjects have a median ratio above 1 and 8 below, in every combination. The 4 and 8 cmH2O trials are similar (cell 53). |
| fig9-11-amplitude-by-breath-type | reproduced | For Subject 3, deep > normal > panting holds for chest, abdomen and the sum, at all three PEEP levels and under all B/M readings (cell 57). |
| fig9-11-panting-chest-lags | reproduced | Subject 3's panting lag is 0.17–0.25 of breath duration and exceeds the absolute normal and deep lags (0.045 or less) at every PEEP and reading. In ZEEP panting, 24 of 29 subjects have a positive median lag (cell 61). |
| fig12-loops-wider-in-active | partially_reproduced | Under width (a), panting is widest at every PEEP. Deep is narrower than normal at ZEEP (0.017 against 0.156), so the full ordering fails under (i) ZEEP and under (ii) read as "all three levels" (cell 63). See problem 1. |
| fig13-normal-ratio-falls-with-peep | reproduced | The median ratio is lower at 8 cmH2O than at ZEEP in all 4 combinations and falls monotonically in 3 (B1P1: 1.35, 1.06, 0.86) (cell 66). |
| fig14-deep-more-chest | reproduced | Deep is below normal at all three PEEP levels in 4 of 4 combinations (cell 68). The margin at 8 cmH2O is small (0.84 against 0.86 under B1P1). |
| fig14-deep-spread-grows-with-peep | reproduced | The IQR at 8 cmH2O (0.65–0.94) exceeds the IQR at ZEEP (0.46–0.47), and the Friedman p is 0.37–0.78, in 4 of 4 (cell 70). |
| fig15-panting-more-abdominal | reproduced | The panting median is above both normal and deep at every PEEP in 4 of 4 combinations. The panting IQR is widest at all 3 PEEP levels in 3 of 4 combinations (cell 72). |
| normal-abdomen-exceeds-chest | reproduced | Reading (a), ZEEP: the median is 1.28–1.35, with 22 of 29 subjects above 1, in 4 of 4. Reading (b) fails at 8 cmH2O (cell 74). |

No claim is blocked, so step 4 did not apply. Nothing in the notebook involves training or test data, so leakage does not arise. The paper states no chance levels.

**B. Problems**

1. [affects a conclusion] fig12, cell 63. The claims file gives PEEP reading (ii) as "each of the three". The notebook reads this as "at all three levels". Read as "at any one level", which is defensible because the paper never says which PEEP Figure 12 shows, width (a) gives panting > deep > normal at 4 cmH2O (0.841 > 0.151 > 0.001) and at 8 cmH2O (0.771 > 0.298 > 0.067). That would make the claim reproduced. The claims file's wording is ambiguous here, and the notebook did not report per-PEEP verdicts for the full ordering.
2. [does not affect a conclusion] `loop_area` and `mean_breath`. Mean breaths do not close: the end gap is up to 3.4 mm under M2 (deep breathing). The shoelace formula closes the loop with a straight chord, which adds or removes area. Normal and deep loops at ZEEP are small (0.016–0.156 normalised), so this chord could matter there. M1 has gaps under 1 mm and gives the same verdicts.
3. [does not affect a conclusion] Cell 17 and everything downstream. 26 of 269 trials have expired volume under 20% of inspired, and several have no negative flow at all. They are kept without checking whether the expiratory signal is missing (V1 is then still valid) or the flow has a positive offset (V1 is then inflated). No sensitivity run excludes them. The pooled R2 values match the paper closely, so a large effect is unlikely, but this was never checked.
4. [does not affect a conclusion] `starts_b1` and `starts_b2`. Every trial's first breath starts at sample 0: InspInd's first index is 1 in every file, and B2 starts already armed. The notebook never checks that the processed files begin at an inspiration. If they do not, about 269 of roughly 6000 breaths are partial.
5. [does not affect a conclusion] Cells 49, 66 and 70. Ratios of 0/0 (72 breaths under B1P1) are dropped from subject medians without comment. `cb.iqr` drops infinite subject medians, which occur in panting at 4 and 8 cmH2O under P1. This narrows the panting IQR, which works against fig15's spread criterion, so it is conservative. It is not stated next to "all breaths are kept".
6. [does not affect a conclusion] fig4c, cell 47. The main vaper group includes subject 8, labelled "Y (Both)", who also smokes. The vape-only variant (3, 15, 27, 28) gives the same result.
7. [does not affect a conclusion] fig4a, cell 43. Residual SD in mm is not scaled to each group's expansion size, so men's larger SD may partly reflect larger expansions. Reading (b), R2, is scale-free and agrees.
8. [does not affect a conclusion] EPS_FLOW = 0.05 L/s for B2 is the author's assumption. It is justified by the literal crossing counts in cell 6 (18, 82 and 122.5 per trial at 0, 4 and 8 cmH2O), and B1 provides an independent reading. Other values were not tried.
9. Claims file misreadings: none found. Table 3 does give use in "inhales" for subjects 15, 17 and 25 only, and the Figure 12 legend names no PEEP, as the claims file says.

Helper checks on synthetic breaths: `running_volume`, V1/V2, P1/P2, peak times, `r2`, `line`, `loop_area` (unit circle gives π) and `mean_breath` M1/M2 all returned the expected values. `starts_b2` returns no complete breath for a trace without expiratory flow, so B2 silently drops such trials.

**C. What I could not check**

- The figures. I did not view the notebook's plot images, so I could not compare their shapes with the paper's figures. The paper's own figures were not available either (no PDF).
- The low-expiration trials (problem 3). Adding the cell 25 R2 table recomputed without the 26 trials flagged in cell 17 would settle it.
- Whether each processed file begins at an inspiration (problem 4). Plotting or printing flow over the first second of each trial, or comparing processed against raw start times, would settle it.
- fig12. A per-PEEP table of the full panting > deep > normal ordering, and loop areas from mean breaths forced closed (for example, with linear detrending to the start value), would settle the PEEP reading and the closure effect.
- fig15 and fig14. IQRs computed with infinite subject medians kept (rank-based), alongside the present ones.
- The archive. The PhysioNet API answered (version 1.0.0, published 2023-01-25), but its metadata gave nothing on how InspInd was derived or how files were cropped, and the README download returned empty. I did not download data or re-run the notebook.
