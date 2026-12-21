**Verifier report, round 1: Miranda et al. 2018 (doi:10.1038/s41598-018-29470-y) on PhysioNet culm 1.0.0**

The claims file has 19 claims. The notebook marks all 19 as tested and none as blocked. One of them, figs1-noise-robustness, has `data: elsewhere` and was tested by simulation.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-one-third-power-law | not_reproduced | Cell 18: the median slope is 0.358 with x and y (inside 0.30–0.37) but 0.42 with x, y and z. Under every reading, no subject has 4 of its 5 ellipses in range (best is 3). Per-trial slopes run from 0.17 to 0.83. |
| fig1c-two-elements-per-repetition | reproduced | Cell 20: the median is 2.0 x-axis elements per repetition under every reading. |
| ellipse-group | partially_reproduced | Cell 22, main reading: r 0.805, α 0.640 and regression r 0.939 are inside the tolerances. K is 1.20 with D in m, against 0.43 ± 0.38. Regression r passes by only 0.001, and fails under the peak-velocity rule (0.941). |
| purefreq-shape | reproduced | Cell 24: with the per-subject mean of element correlations (O6a), 4 of 4 match under every filter and velocity rule. With the median (O6b), 2 or 3 of 4 match. Depends on O6; see B6. |
| purefreq-scaling | partially_reproduced | Cell 26: all 4 α match. All 4 regression r are high (0.90–0.94 against 0.79–0.91). K with D in m matches 2 of 4. |
| handwriting-shape | partially_reproduced | Cell 28: 2 of 4 match (Boston capitals 0.796 and Harvard capitals 0.732 are low). With the median reading, 1 of 4. |
| handwriting-scaling | partially_reproduced | Cell 30: α 4 of 4, regression r 3 of 4 (Boston capitals 0.834 against 0.68 ± 0.11). K with D in m is 0 of 4, about 3 to 8 times the paper's values. The 11/12 shown for K in cm or mm is not a real match (B4). |
| threed-shape | reproduced | Cell 32: O6a gives 0.754 and 0.825, both inside. O6b gives 0 of 2. Reading O3 (pen tip or hand) cannot be run because each file holds one marker. |
| threed-scaling | partially_reproduced | Cell 34: 4 of 6. Random-movement regression r is 0.910 against 0.72 ± 0.05; can K is 9.6E-3 against 3.1E-3 ± 2.3E-3. |
| oned-with-targets | partially_reproduced | Cell 36, main reading: 1 of 4 (regression r 0.921). Shape r is 0.832 against 0.89 ± 0.03. α is 0.581 against 0.55 ± 0.03, out by 0.001. K is 1.78E-2 against 7.03E-3 ± 7.24E-3. |
| oned-without-targets | partially_reproduced | Cell 38: shape r 0.131 matches 0.13 ± 0.13. The velocity–displacement correlation is 0.28 (log) or 0.20 (linear) against 0.08 ± 0.08, under every reading. |
| fig6a-friedman | partially_reproduced | Cell 40: p is about 4E-9 under every reading, so the difference across tasks is reproduced. χ² is 64.30 under the main reading, just below the 64.50 bound; only 1 of 10 readings falls in the band. The paper's test apparently had a 14th group, which raises χ². |
| fig6a-tables1-conover | reproduced | Cell 42: 1D without targets differs from 12 of 12 tasks (11 of 12 under two variants). The other task means lie in 0.73–0.87. See B7 on "a few". |
| fig6bc-scaling-range | reproduced | Cell 44: all 12 α lie in 0.573–0.752 and all regression r in 0.755–0.957, inside the criterion's bands. Judged against the claims file's `expected` entries, the lowest regression r fails (0.755 against 0.64 ± 0.064); see B8. |
| tables4-exponent-ttests | reproduced | Cell 46: the interval includes 2/3 for 7 of 12 tasks and 0.66 for 8 of 12. The largest gap is 0.054, under the 0.15 limit. Same result under all readings. |
| table1-k-varies-across-subjects | partially_reproduced | Cell 48: the coefficient of variation is at least 0.68 for 12 of 12 tasks. The range, 3.3E-4 to 1.20 with D in m, misses 6.45E-4 to 0.43 under every unit, although the extremes fall on the right tasks (random movements lowest, ellipses highest). |
| tables2-x-y-profiles | partially_reproduced (the notebook says not_reproduced) | Cell 50 uses exact Wilcoxon p-values; the paper's are normal-approximation values (B1). With the normal approximation the significant set is {ellipse, ν = 4/3, Boston capitals} under all four readings, one off from the paper's, which the criterion calls partial. The ellipse percentage difference matches under reading (b) (10.3 and 10.8 against 11 ± 1.1); ν = 4/3 (4.6–4.9) misses 4 ± 0.4. |
| tables3-xyz-profiles | reproduced | Cell 52: p is 0.12–0.17 for the can and 0.86–0.95 for random movements under all readings. The can χ² of 3.6–4.3 is close to the paper's 3.9. |
| figs1-noise-robustness | partially_reproduced | Cell 54: the element count stays within 10% of 30 everywhere. The slope stays within 10% except at t_f = 1 s, Dmax = 0.2 m and 1 mm noise (0.883). Peaks per element reach 1.1–5.0, but the peak detector is the author's own and the paper does not define one (B2). |

### B. Problems

1. **[affects a conclusion] Cell 50, Wilcoxon p-values.** The cell calls `stats.wilcoxon` with its default, which for n = 20 is the exact test. Table S2's p-values are the normal approximation without continuity correction: W = 10 gives 3.9E-4, W = 4 gives 1.6E-4, W = 44 gives 0.023, all matching to the printed digits. Under that approximation the notebook's W = 32 (ν = 3, ν = 4/5) gives p = 0.0064 and W = 33 gives p = 0.0072, both above 0.05/9 = 0.0056. That changes the outcome from not_reproduced to partially_reproduced.
2. **[affects a conclusion] Cell 54, `analyse`.** Peaks are counted as every strict local maximum of the filtered |v|, with no minimum prominence or amplitude. The paper gives no peak definition, so the peak failure comes from an author choice that is not stated as an assumption. The element durations (0.5 and 1 s), the rest gaps (0.1–1 s) and the random directions are also the author's choices. These are stated in the cell's text, but their effect on the result is not explored.
3. **[does not affect a conclusion] Cell 20.** `abs(med - 2) <= 0.2` is False for med = 2.2 because of float rounding, so the files'-X variant is wrongly marked not_reproduced; 2.2 sits exactly on the tolerance edge. `judge` in cell 16 has the same edge risk; for example, the forward-difference α for 1D with targets is 0.5800 against 0.55 ± 0.03.
4. **[does not affect a conclusion] Cells 26, 30, 34 and 36, K tolerances.** Where the paper's SD exceeds its mean (handwriting, random movements, 1D with targets), any K near 0 passes. The cm and mm readings shrink K by 1E4 and 1E6, so they "match" automatically (handwriting shows 11/12 in cm). The files are in metres and the figures plot metres, so only the m reading is meaningful.
5. **[does not affect a conclusion] Cell 5, data scale.** Ellipse extents are 1.27–1.41 times the stated major axes in every subject. This is left unexplained and never checked against a known length, such as the 2.5 cm ruler marks in the 1D task. A scale error would move K, which goes as D⁻², but not the slopes or correlations.
6. **[affects a conclusion] Cells 24, 28, 32 and 38, reading O6.** O6a and O6b disagree: purefreq-shape and threed-shape are reproduced under O6a only. The notebook picks O6a as its main reading without saying which reading governs the outcome. I took O6a, because the paper averages over elements elsewhere (K).
7. **[does not affect a conclusion] Cell 42, Conover "few other differences".** 31 of 66 other pairs are significant here. Table S1 has 27 of about 78 values below 0.05, about 16 of 66 once the 1D-without-targets pairs are removed. The claims criterion tests "small" only through the range of task means, so this gap goes unjudged. Separately, 1D with targets against 1D without gives p = 1.2E-7 here against 0.02 in the paper.
8. **[claims file; does not affect the criterion's result] fig6bc-scaling-range.** The claim's `expected` entries (lowest regression r 0.64 ± 0.064) and its criterion (every task mean in 0.576–1) disagree. The notebook followed the criterion.
9. **[does not affect a conclusion] Cell 31, reading O3.** Pen tip against hand, and positions relative to the sternum, cannot be run: each of the 431 files has columns t, x, y, z for a single marker. The notebook says this only for the random movements and does not mention the sternum variant.
10. **[does not affect a conclusion] Fragile matches.** Ellipse regression r passes by 0.0014, the Friedman χ² misses by 0.2, and the 1D-with-targets α misses by 0.001. These outcomes flip between readings.

I tested the helpers on synthetic inputs. On sinusoids and on minimum-jerk sequences, `element_table`, `elements` and `keep` recover D and t_f, give r ≥ 0.98 and give K within about 10% of the true value. The power-law formula in cell 18 returns 0.332 on a clean ellipse. The SHA256SUMS.txt hash matches the archive, and the file-name parsing correctly leaves out the rotated ellipses and the circles. The data are only descriptive, with no training or test split, so leakage does not apply.

### C. What I could not check

- **Rendered PDFs.** No renderer was available. I checked Equation 4 only through its consistency with Equation S2, which gives K = t_f⁶/(60D)², and I could not see which Table S1 cells are highlighted.
- **Blocked claims.** None were blocked, so there was nothing to check in the archive. The file list and metadata confirm 10 subjects, the 13 task prefixes and one marker per file.
- **Outputs that would have settled points above:**
  - normal-approximation Wilcoxon p-values in cell 50 (I derived them from the printed W);
  - peak counts with a minimum prominence in cell 54;
  - the distribution of element D in 1D with targets compared with 2.5 cm multiples, to check the position scale;
  - the full per-subject scaling table (my extraction truncated it).
