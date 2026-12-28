**Verifier report, round 1: Yang & Xiao (2026) on DANDI:000020**

The claims file has 21 claims. The notebook tests all 21 and treats none as blocked. My count: 13 reproduced, 4 partially reproduced, 4 not reproduced. Several "reproduced" outcomes hold only under one reading and depend on choices I question below.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1c-cells-per-protocol | partially_reproduced | Cell 9: ramp 3275 (paper 3220±322) and brief 2166 (2154±215) are within tolerance. Long pulse is outside under both readings: 3278 with all long families, 1878 with X4PS only (paper 2270±227). |
| fig1d-driver-line-coverage | reproduced | Cell 11: with all long families, the 9 largest lines for long pulse and ramp, and the 11 largest for brief, are exactly the paper's lines. One threshold (at least 3.3–3.5% of a protocol's cells) gives all three sets, and 8 lines are shared. Under the X4PS-only reading the line set does not match (see B1). |
| fig2a-longpulse-low-dimensional | reproduced | Cell 16: 16 of 32 readings match, all of them X4PS-only. The main reading gives 42.7 / 15.7 / 82.8%, with PC1 at the edge of 39±3.9. No all-families reading matches. |
| fig2b-longpulse-continuous-biased | reproduced | Cell 18: the embedding overlaps (silhouette −0.21). In the permutation test the observed centroid distance is 1.86 against a null maximum of 0.72, so p < 0.001 for all PCs, 5 PCs and 2 PCs, across 5 seeds. |
| fig2c-longpulse-centroid-distances | reproduced | Cell 20: the two largest distances are Pvalb–Sncg and Pvalb–Vip in 43 of 48 readings, including the main one (4.54 and 4.11). |
| fig2d-longpulse-loadings | not_reproduced | Cell 22: no reading has at least 6 of the 8 Figure 2D features in the top 8 of either PC; the best is 5 of 8. In the main reading PC2 is spiking and subthreshold fraction (±0.62) plus peak-response slope (0.42). First-spiking current loads only 0.16. |
| fig2e-longpulse-pc2-pvalb-high-vip-low | reproduced (fragile) | Cell 24: it matches only with 0 mV spike detection, X4PS only, and the median summary. Under dV/dt detection, including the main reading, Sncg is lowest and Vip second. Pvalb leads Slc32a1 only by 0.054 against 0.039. |
| fig3a-ramp-variance | not_reproduced | Cell 26: 0 of 16 readings match. Set (b) gets PC1 about 30–31% and PC1–5 about 83–85% right, but PC2 is about 18% (needs 18.9–23.1). Set (a) gives a PC1 of about 51%. |
| fig3b-ramp-continuous-biased | reproduced | Cell 28: both feature sets overlap (silhouette about −0.2) and the bias test gives p < 0.001 in every PC setting. Note the geometry itself fails fig3a. |
| fig3d-ramp-loadings | partially_reproduced | Cell 30: PC1's top 4 are the recruitment and latency features in all 16 readings. PC2 matches only in the "all cells" variant (all 40 lines). That variant is not a claims reading, and its 4426 cells contradict the paper's 3220 (B2). With the 9 paper lines, PC2 fails in every reading. |
| fig3e-ramp-recruitment-current-order | reproduced | Cell 32: Pvalb 267.7 pA is highest; Vip 56.9 and Sncg 75.3 pA are lowest. Same with both detections and in the X-only subset. |
| fig4a-brief-response-variance | reproduced | Cell 34: matches only for set (b) with the gain features and the pulse+50 ms window: 47.3 / 18.0 / 91.7%. The other 28 readings fail. |
| fig4b-brief-continuous-biased | reproduced | Cell 36: overlapping embedding, bias test p < 0.001, and the 55 centroid distances range from 0.46 to 4.11 (all separated). |
| fig4c-brief-response-pc1-loadings | reproduced | Cell 38: under reading (b) the top loadings are amplitude features, all with one sign; the first non-amplitude feature ranks 10th. Under reading (a) the amplitude features do not share one sign. |
| fig4e-brief-response-base-alignment | reproduced | Cell 40: with the 11 paper lines, \|r\| against base PC2 is 0.88–0.97 (Pearson) and 0.87–0.97 (Spearman), n = 2166, and base PC2 is the best-matching base PC. All-cell variants fail only on n (2595). |
| fig4f-brief-gain-vip-cck-high | reproduced | Cell 42: Cck (0.085) and Vip (0.081 mV/pA) have the two highest line medians, and Pvalb ranks 10 of 11 (0.048, below the 0.057 median of line medians). |
| disc-brief-gain-sncg-cck-non-pvalb | reproduced | Cell 44: Cck ranks 1 and Sncg 3, both above Pvalb (rank 10). |
| fig5a-longpc2-ramppc1-centroids | reproduced | Cell 46: with dV/dt detection, Spearman r = 0.817–0.867 with p ≤ 0.007 (8 of 16 readings). With 0 mV detection r = −0.12 to 0.40. The statement's "Pvalb high … on both" fails: the top of long PC2 is Slc32a1 in every matching reading. |
| fig5b-long-ramp-distance-alignment | reproduced | Cell 48: the main reading gives r = 0.707, p = 1.4e-6, 36 pairs; 24 of 48 readings match. |
| fig5c-balanced-correlations-positive | partially_reproduced | Cells 50–51: every median is positive under every setting, but at most 1 of 6 pairs is within tolerance. Long vs brief gain is 0.30 against 0.62, and long vs ramp 0.65 against 0.79. Stable over 5 seeds. |
| fig5d-f-true-above-shuffle-null | not_reproduced | Cells 53–54: null medians are about 0 (−0.04 to 0.01), matching the paper's null near zero. Five pairs have p < 0.05, but long vs brief gain has p = 0.10–0.39 under every reading and seed. The criterion requires all six. |

### B. Problems

1. **[affects a conclusion]** `patchseq.LONG_SUPRA`, cells 9, 11 and 14 onward: the "suprathreshold step family" reading is X4PS_SupraThresh alone. That silently drops every C1-era cell (1397 in the kept lines) from the long-pulse set, although C1-era files have their own long steps (C1LSCOARSE). The data contradict this reading:
   - Under it, the 9 largest long-pulse lines are not the paper's: Cck, Calb2 and Crh replace Htr3a and Slc32a1 (cell 11; Slc32a1 has only 48 cells).
   - The paper's long-pulse line set appears only when C1-era cells are included.
   - The notebook forces the paper's 9 lines onto the X4PS-only set instead (`cells="kept"`).

   The paper's 2270 sits between 1878 (X only) and 3278 (all). A reading with X4PS plus C1LSCOARSE was never run, and could land near 2270. Every long-pulse claim (fig1c, fig2a–2e, fig5a–5d) rests on a cell set the paper's own line list argues against. Under the all-families reading, fig2a, fig2d and fig2e all fail.
2. **[affects a conclusion]** `long_geo`, `ramp_geo` and `brief_geo` (`cells="all"`), cells 16–40: the "all QC-passed cells" variant is the author's own, not a claims reading. Its cell counts (4426 ramp, 2595 brief) are outside Figure 1C's tolerance. It is the only variant in which fig3d's PC2 condition holds, so fig3d should be partial, not reproduced.
3. **[affects a conclusion]** No single reading carries the dependent claims together:
   - fig2e matches only with 0 mV detection.
   - fig5a matches only with dV/dt detection; with 0 mV, r = 0.22.
   - fig2a matches only X4PS-only, and fig1c/fig1d only all-families.

   Each "reproduced" is a pick among readings, and fig5a's stated extremes (Pvalb top on long PC2) hold in none of them.
4. **[affects a conclusion, plausibly]** `qc`: there is no bound on voltage inside the response window. Loaded windows reach −7713.7 mV (cell 4), and it is not shown whether any such sweep passed QC. Long PC2 is heavy-tailed: cell scores run −1.28 to 19.51, and Slc32a1's mean is 1.478 against a median of 0.039 (cell 24). Mean centroids (fig5a, fig2c, fig5b–d) may be driven by a few outlier cells via "peak-response slope", which loads 0.42 on PC2.
5. **[does not affect a conclusion]** `brief_sweep`: the fast-response window (pulse offset + 2 ms) is a single choice of this attempt and was not varied, although the paper leaves it open. It is stated as a choice. The fig4a, fig4c and fig4e matches rest on it.
6. **[does not affect a conclusion]** `long_cell`: the thresholds for strong depolarization (20 mV), high spiking (20 Hz) and the 50 pA bins are the author's choices, stated as such. Under the X4PS reading the binned features are mostly dropped for missingness, so the "full" and "nobin" readings collapse into one.
7. **[does not affect a conclusion]** Cell 12: two files from different subjects and genotypes (Ndnf vs Vip) contain sample-identical traces with the same start time. This is a duplicate deposit and was not removed. It is one pair among thousands of cells.
8. **[does not affect a conclusion]** fig4f, cell 42: the w10 and w50 gain tables are identical. A synthetic test confirms why: subthreshold peaks fall at pulse offset (median peak latency 3.08 ms), so both windows find the same peak. The window reading is effectively moot for gain.
9. **[does not affect a conclusion]** `bias_test` (cells 18, 28, 36): it prints p = 0.0 where it should report p ≤ 1/1001.
10. Synthetic checks of the helpers:
    - `detect_spikes`, `_epoch`, `ramp_sweep` (recruitment current, latency, R²) and `brief_sweep` behave as documented.
    - `balanced` gives a true median of about 0.99 and a shuffle median of about 0 on separable synthetic data.
    - Units are right: mV from the 0.001 conversion, pA from 1e-12.
    - There is no training/test split, so leakage does not apply.

No claim is blocked, so there was nothing to check in the archive for step 4.

### C. Not checked

- **Figure-read lists and values.** The PDF figures could not be rendered here, so I could not confirm the notebook's lists of the 8 features shown in Figure 2D (`D1` and `D2`) or any other figure-read value. fig2d's outcome depends on those lists.
- **The suprathreshold reading with C1-era cells.** Needed output: per-stimulus file counts for the C1-era long families (C1LSCOARSE and its MICRO variant), which `inv` holds but cell 4 prints only to the top 30. Also needed: the cell count and line ranking for a reading of X4PS plus C1LSCOARSE. These would test whether that reading meets fig1c and fig1d, and rerunning fig2a–2e and fig5 on it would settle B1.
- **Outliers.** Needed: the minimum and maximum voltage of QC-passed sweeps, and the 20 cells with the highest long PC2 scores with their lines and features. These would settle B4.
- **Overlap between protocol cell sets.** Methods 5 says the brief-pulse set had "limited overlap" with the long-pulse and ramp sets. Under the notebook's readings, 1878 of the 2166 brief cells (in the kept lines) are also in the ramp set, which suggests the paper's sets differ from the notebook's. A table of the cells shared between protocols would show this.
