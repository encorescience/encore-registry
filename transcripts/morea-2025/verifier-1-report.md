**Verifier report, round 1: Morea et al. 2025 (OSF 4rn7p)**

The claims file lists 24 claims. The notebook marks none as blocked. I confirmed the archive contents through the OSF API: `OSFfiles.zip` is at v2 (690,895 bytes), `Behavioral Data/EXP1–4.csv` are at v1, v1, v2 and v1, there are no child components, and the project's date_modified is 2025-07-16T08:14:56.242640. This matches the notebook. I checked the helper statistics on synthetic data: `bh`, `rm_anova`, `rm_anova2` and the Greenhouse-Geisser epsilon all agree with statsmodels to machine precision. I also derived the `rm2_contrast` variance and Satterthwaite formula by hand. It reproduces the paper's printed degrees of freedom (51.8, 37.2, 35.9) and t values exactly. The paper gives no chance level for any selection: the measure is a 75% threshold on a two-alternative task.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| exp1-crowding-160ms | reproduced | Cell 11: t = −8.22, −3.96, −4.59 and d = 2.20, 1.06, 1.23. Bonferroni p is 2.5e-6, 0.0024 and 0.00076 for the 3-test family, and below the printed bounds for the 6-test family too. |
| exp1-interaction | reproduced | Cell 13: F(2, 26) = 11.98, partial η² = 0.479, uncorrected p = 2.1e-4. The Greenhouse-Geisser variant gives p = 0.0012, but the uncorrected test is the main reading. |
| exp1-uncrowding-160ms | reproduced | Cell 16, reading (P)(b) with the 15-pair family: Lines vs Cubes t(51.8) = 4.81, p = 2e-4, d = 1.29. Lines vs Rectangles t = 4.02, p = 0.0028, d = 1.08. Cubes vs Rectangles p = 1. |
| exp1-crowding-20ms | partially_reproduced | Cell 18: all adjusted p < 0.001 and Lines d = 2.59 matches. The Rectangles and Cubes d values (2.80 and 2.35) fall outside tolerance of the printed 2.34 and 2.80. The data values are exactly the paper's values with the two labels swapped, so this looks like a labelling error in the paper. |
| exp1-no-difference-20ms | reproduced | Cell 20: all three adjusted p = 1 under (P)(b), and under every variant. |
| exp1-duration-effect | reproduced | Cell 22: Cubes t(37.2) = 5.95 (d = 1.59) and Rectangles t = 5.86 (d = 1.57), adjusted p ~1e-5. Lines t = 0.40, p = 1. |
| exp1-model | reproduced | Cell 24: from 20 to 160 ms, Rectangles go 1.72 → 3.13 and Cubes 1.75 → 3.15; Lines go 1.74 → 2.00. All three conditions hold. |
| exp1-model-segmentation | reproduced | Cell 26: at 160 ms, 0.988 of Cubes flanker activity is in Layer 1 and the vernier share in Layer 1 is 0.000. Lines flanker share in Layer 1 is 0.000. The result is the same at 0, 2 and 4 px dilation. |
| exp2-crowding-20ms | reproduced | Cell 30: d = 3.84 and 3.16 (printed 3.83 and 3.15); p < 0.001 under both Bonferroni families. |
| exp2-interaction | partially_reproduced | Cell 32: interaction F(2, 18) = 15.12 is outside 25.26 ± 2.53. Partial η² = 0.627 and p = 1.4e-4 meet the criterion. The printed F = 25.26 is exactly the design main effect (η² 0.737), so the paper appears to mix two effects. |
| exp2-cubes-preview-uncrowding | reproduced | Cell 34, reading (b): t(35.9) = 7.44, d = 2.35, adjusted p = 1.4e-7. |
| exp2-lines-preview-no-effect | reproduced | Cell 36: adjusted p = 1. The data give t = 0.162 and d = 0.05, against the printed 1.62 and 0.51; the absence holds either way. |
| exp2-postview-no-effect | reproduced | Cell 38: t = −0.37 and −1.09 (as printed), adjusted p = 1. |
| exp2-preview-comparable-to-160ms | reproduced | Cell 40: mean relative reductions are 0.586 and 0.606 (ratio 1.04); Welch p = 0.85. Both measures are the claims file's own choices, as it states. |
| exp2-model | reproduced | Cell 42: preview advantage is +0.90 for Cubes and −0.04 for Lines; both postview advantages are 0. |
| exp3-isi-effect | partially_reproduced | Cell 46: F(7, 63) = 5.69 and η² = 0.387 are outside 4.03 ± 0.40 and 0.31 ± 0.031. p = 4e-5 is within the 0.0015 bound. Readings (a) and (b) give the same result. |
| exp3-preview-up-to-1000ms | reproduced | Cell 48, reading (b), paired tests: t = 2.56, 6.82, 2.33, 2.00, 3.76, 1.36, 0.28 and FDR p = 0.036, 3e-4, 0.039, 0.054, 0.008, 0.12, 0.39 match the printed values. The significance pattern matches and d = 2.16 and 1.19 are within tolerance. Reading (a) fails. |
| exp3-model | reproduced | Cell 50: r = −0.798 with 8 points and −0.829 with 7, both within tolerance. The model advantage is 0.80 at 20 ms and 0.90 at 120 ms, and ≤ 0 at 260, 600 and 1,000 ms. |
| exp4-flanker-effect | reproduced | Cell 54: F(6, 66) = 11.33, η² = 0.507, p = 1e-8. |
| exp4-cubes-rectangles-uncrowd | reproduced | Cell 57: t = 6.43 (d = 1.86) and t = 11.46 (d = 3.31); FDR p < 0.001 under all four readings. |
| exp4-gestalt-uncrowd | reproduced | Cell 59: t = 3.46 (d = 1.00) and t = 3.11 (d = 0.90); FDR p ≤ 0.023 under all readings. |
| exp4-scrambled-lines-no-uncrowd | not_reproduced | Cell 61: under the main reading (a), Scrambled has FDR p = 0.0471 < 0.05, and p < 0.05 under readings (b)–(d) too. The criterion says absence holds only at p ≥ 0.05. The statistic matches the printed t = 2.60, p = 0.05 exactly, so it is the paper's inference that fails, not the data. Lines is not significant (p = 0.18). |
| exp4-table1-pairwise | reproduced | Cell 63: 20 of 21 pairs fall on the same side of 0.05 as Table 1; the one off is Scrambled, for the reason above. Both Triangles pairs match, and all 21 \|t\| values are within 10%. |
| exp4-model | reproduced | Cell 65: r = −0.745 with 7 points and −0.807 with 6, both within ±0.081. Central-Rectangle evidence (1.1641) is below Lines (1.1684). |

### B. Problems

1. **[affects a conclusion] exp2-interaction, cell 32.** The printed F(2, 18) = 25.26 equals the design main effect, while the printed η² = 0.63 equals the interaction. The partial outcome comes from this inconsistency in the paper, not from the data. The claims file takes the paper's text as written, which is defensible, but it does not flag the inconsistency.
2. **[affects a conclusion] exp4-scrambled-lines-no-uncrowd, claims-file criterion.** The clause "an adjusted p within 0.045 to 0.05 is reported as agreeing with the printed value" can be read as counting 0.047 as not significant. That conflicts with "absence holds when adjusted p is 0.05 or more". I applied the strict rule. Under the lenient reading the outcome would be reproduced.
3. **[affects a conclusion] exp3-isi-effect, cell 46 and `mixed_oneway_F`.** The claims file's readings (a) and (b) are identical on complete, balanced data. The helper also hard-codes df2 = (n−1)k rather than estimating it. So the open model question behind F(7, 64) was in effect run under one reading only. The notebook's exploratory between-subjects ANOVA (F(7, 72) = 3.93, η² 0.277) comes closer to the printed values, but it is not a reading in the claims file. Nothing tried yields 64 error degrees of freedom.
4. **[does not affect a conclusion] exp1-crowding-20ms, cell 18.** The data match the paper exactly with the Rectangles and Cubes labels swapped. The notebook shows this; under the criterion the result is partial.
5. **[does not affect a conclusion] exp2-lines-preview-no-effect, cell 36.** t = 0.16 against the printed 1.62 is a tenfold gap. The printed d = 0.51 equals 1.62/√10, so the paper's d was computed from the wrong t. The notebook does not flag this explicitly.
6. **[does not affect a conclusion] exp2-model, cell 42.** The postview evidence equals the 20 ms baseline by construction. The evidence window (40–140 ms) ends before the postview flankers appear at 160 ms, so "no postview advantage" is guaranteed by the window and does not test the model.
7. **[does not affect a conclusion] exp3-preview-up-to-1000ms.** The paper's "t(64)" contrasts are in fact paired t-tests with df 9 (reading (b) matches every value). This is a labelling error in the paper.
8. **[does not affect a conclusion] Readings (a) and (P)(a), `rm2_mixed_contrast`, cell 28.** None of the 4 Experiment 2 mixed-model fits converged. The function also borrows reading (b)'s degrees of freedom, so (a) is not an independent check of the printed df. Reading (b) carries the outcomes.
9. **[does not affect a conclusion] Header (T), log-threshold variant.** It was not run. Arcsec values reproduce the paper's ANOVAs and Table 1 exactly, so the paper used arcsec.
10. **[does not affect a conclusion] exp3-model criterion.** "Does not exceed it by more than the 120 ms advantage" is lax: the paper says there is no advantage at 260–1,000 ms. The observed advantages are ≤ 0, so the outcome holds under a stricter reading too.
11. **[does not affect a conclusion] exp4-model.** Central-Rectangle sits below Lines by only 0.004, from a single deterministic simulated trial (numTrials = 1, segmentation-location SD 0). This is consistent with the paper's "fixed location" but fragile.
12. **[does not affect a conclusion] Experiment 1 data, cell 5.** 14 thresholds lie above the 1,600 arcsec PEST cap, up to 2,000. They are fit extrapolations and are the same values the paper's statistics used.

### C. Not checked

- **GIF intensity scaling in `gif_frames` (exp1-model-segmentation).** I could not confirm whether Layer 0 and Layer 1 GIFs share one scale (the "run's maximum") or are each normalised separately. Printing the GIF-writing lines of `PreviewSims.py` would settle it. The fractions (0.988 vs 0.000) make a reversal unlikely.
- **Origin of F(7, 64) / t(64) in Experiment 3.** No deposited code or output explains it. An analysis script would settle it, but none is in the archive.
- **Evidence windows against "generally 20–100 ms after vernier onset".** I relied on the regex in `code_windows` and on deposited = recomputed (exact match). Printing the raw `templateTime1` lines per condition would let the windows be audited directly.
- **Attempt record.** It was not among my materials, so all counts come from the claims file.
