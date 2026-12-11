**A. Outcomes** (41 claims in `fan-2026.yaml`: 27 reproduced, 6 partially reproduced, 5 not reproduced, 3 blocked)

| Claim | Outcome | Reason |
|---|---|---|
| fig1ij-phasic-ne-release | blocked (data_missing) | I checked the archive API myself. The 62 assets are miniscope sessions from 16 subjects (13 ChrimsonR, 3 tdTomato), all of the six miniscope session types. There is no photometry cohort or file. |
| figs1a-phasic-modulated-fraction | partially_reproduced | Cell 15, code reading: the shares are within tolerance (20.99 / 23.34 / 20.11 %, control 2.90 %) and every binomial p is ≤ 1.5e-57. Two counts miss: 289 against 247 ± 25, and 110 against 99 ± 10. The same-condition variant meets every tolerance (269, 116, 100; control 3.01 %), but the criterion only asks for it to be "reported". |
| fig2b-bidirectional-consistent | reproduced | Cell 18: 1 mixed neuron of 78 with several significant pairs (98.7 % consistent). The enhanced share is 43.1 % (124 against 164). |
| fig2c-palatability-decoding-unchanged | reproduced | Decoding cell 5: 1 of 10 sizes has p < 0.05. Accuracy rises from 0.44 to 0.94. |
| fig2d-palatability-correlation-increase | reproduced | Cell 21: F(1, 288) = 11.9, p = 0.00065; stim 0.509 against no-stim 0.466. The no-stim peak is in the 3.5–4.0 s bin. n is 289, not 247. |
| fig2e-orthogonal-shift | reproduced | Cell 32: the shift vector is at 97.0° / 104.6° to the two axes. Its length is 5.08, against a mean axial shift of 0.88, under all three readings. |
| fig2fg-palatability-dynamic-range | reproduced | Cell 26: DR ratio 1.437 / 1.435 / 1.504, all within 1.55 ± 0.155. p ≤ 0.003 under every seed. |
| fig2g-palatability-axis-stable | reproduced | Cell 27: angle 11.4°, p = 0.558 (null median 12.7°). The code variant gives p = 0.35. |
| figs3ab-palatability-all-discriminative | reproduced | Cell 38: DR 1.195, p = 0.001; angle p = 0.547. |
| figs4a-sucrose-separation | reproduced | Cell 29: under the "all" and "baseline+10s" readings, the three sucrose pairs are the largest increases and all are significant. No other pair is significant. Under the code PCA window, N–Q is also significant. |
| fig2h-aversive-shift | reproduced | Cell 34, ordinary two-way ANOVA with the Methods' PCA readings: stimulation p = 1.4e-4. N, C and Q fall on stim trials (Bonferroni p = 0.033, 0.011, 0.0007); S does not (p = 0.36). It fails under the RM reading (N p = 0.11) and under the code window (N p = 0.78). |
| figs5a-palatability-dispersion | partially_reproduced | Cell 28: the ratio is 1.12–1.21 (above 1) under every reading. p is 0.057 under "all", but 0.049 under "baseline+10s" and 0.002 under the code window. Across seeds p straddles 0.05. |
| figs5bc-procrustes-palatability-order | reproduced | Cell 36, reading (b): the off-line distance falls from 0.256 to 0.139 under stimulation. Reading (a) is uninformative, because τ = 1 in both conditions. |
| figs6-bidirectional-mixture-sucrose | reproduced | Cell 18: enhanced against suppressed is 69 / 54 for mixture and 55 / 55 for sucrose. |
| fig3a-mixture-decoding-unchanged | not_reproduced | Decoding cell 7: under the claim's seed, 3 sizes have p < 0.05 (sizes 20, 25 and 40; p = 0.025, 0.035, 0.039), and stim is higher by 0.08–0.13. This is borderline: the four other seeds give 1, 1, 0, 0 sizes and the pinv variant gives 2. |
| fig3b-mixture-correlation-increase | reproduced | Cell 22: p = 0.0045; stim 0.530 against no-stim 0.458. |
| fig3cde-mixture-dynamic-range | reproduced | Cell 40: DR ratio about 2.0, p < 0.001 under all readings. |
| fig3e-mixture-axis-rotation | reproduced | Cell 41: angle 41.8°, p = 0.030; the code window gives p = 0.007. |
| figs4b-mixture-pairwise | reproduced | Cell 42: Spearman ρ = 0.525 / 0.679. 90–35 and 90–10 are significant increases. |
| figs3cd-mixture-all-discriminative | partially_reproduced | Cell 44: DR 1.42, p < 0.001. The angle part fails: p = 0.12 / 0.11 / 0.32. |
| figs5d-mixture-dispersion | not_reproduced | Cell 43: the ratio is 1.17 (above 1) with p = 0.011, under all readings. That is an expansion, the opposite of the claimed trend. |
| fig3fg-sucrose-coding-unchanged | reproduced | Decoding cell 9: 1 size has p < 0.05. Correlation: stimulation p = 0.28, interaction p = 0.33. |
| fig3hij-sucrose-dynamic-range | reproduced | Cell 47: DR 1.29, p = 0.023 (code window: 1.35, p = 0.013). |
| fig3j-sucrose-axis-rotation | reproduced (fragile) | Cell 48: p = 0.046 ("all") and 0.048 ("baseline+10s"); the code window gives 0.054. Across seeds, "all" ranges 0.032–0.051. |
| figs4c-sucrose-pairwise | reproduced | Cell 49, Euclidean reading: only 250–50 mM is significant, under every seed and both tails. The axis reading also flags 250–100. |
| figs3ef-sucrose-all-discriminative | reproduced | Cell 51: angle p = 0.038 / 0.024; DR p = 0.113 / 0.134. The code variant fails on DR (p = 0.014). |
| figs5gi-sucrose-dispersion | not_reproduced | Cell 50: ratio 0.988, p = 0.85 (0.73–0.92 across readings). |
| fig4ehk-modulation-types | partially_reproduced | Cell 54: the pattern holds (likelihood-ratio p = 6.9e-10; palatability against mixture and against sucrose p < 1e-5; mixture against sucrose p = 0.91). Odds ratios: 2.57 is within tolerance, but 2.82 (2.5 ± 0.25) and 1.09 (0.89 ± 0.089) are not. Counts: scale-shift 387 and 112 and flexible 98 miss tolerance, and so do all the variants. |
| figs7c-multiplicative-bias | reproduced | Cell 56, main reading: medians 0.40 / 0.64 / 0.20; Kruskal-Wallis p = 0.0041; Dunn mixture above sucrose p = 0.0037. The code variant fails Dunn (p = 0.076). |
| figs7b-factors-both-signs | reproduced | Cell 56: both the additive factor and log2(m) take both signs. |
| fig4fil-weight-gain-correlation | not_reproduced | Cell 58: mixture r = −0.02 (p = 0.82) and sucrose r = +0.05 (p = 0.64). Only the palatability absence holds, under the Methods readings. |
| fig4gjm-scale-shift-contribution | reproduced | Cell 60: all six results hold. DR p is 0.001 for palatability, < 0.001 for mixture and 0.095 for sucrose; angle p is 0.47, 0.40 and 0.13. |
| fig4gjm-flexible-contribution | reproduced | Cell 61: all six results hold under the Methods readings (angles p ≤ 0.002; sucrose DR p = 0.001; palatability and mixture DR p = 0.12 and 0.19). The code variant gives mixture DR p = 0.005. |
| figs7di-correlation-by-type | not_reproduced | Cell 63: only scale-shift mixture shows an increase, 1 of the 5 required. Flexible palatability has p = 0.052. |
| fig5bc-tonic-ne-release | blocked (data_missing) | Same archive check as fig1ij: no photometry. |
| figs1b-tonic-modulated-fraction | partially_reproduced | Cell 65: all p-levels are met (6e-13, 0.002, 1.2e-6), and mixture and sucrose are within tolerance. Palatability is not: share 12.40 % (9.66 ± 2.04) and count 108 (93 ± 9). The control share is also out: 5.88 % (5.02 ± 0.5). The same-condition variant misses as well. |
| figs8-tonic-decoding | partially_reproduced | Decoding cell 11: palatability and mixture have 0 significant sizes, as claimed. Sucrose stim accuracy is lower (−0.01 to −0.085) but 0 sizes reach p < 0.05; two of the three parts hold. |
| figs8-tonic-correlation-unchanged | reproduced | Cell 67: stimulation p = 0.55 / 0.26 / 0.098. |
| fig5di-tonic-rotation-no-stretch | reproduced | Cell 69: angle p ≤ 0.001 in all three experiments; DR p = 0.70 / 0.31 / 0.14. |
| figs9-tonic-all-discriminative | reproduced | Cell 71: palatability angle p = 0.26; mixture and sucrose angle p ≤ 0.001; DR p = 0.43 / 0.92 / 0.68. |
| figs2-brief-access-palatability | blocked (data_missing) | Archive check: no lick data, and the 16 subjects include no separate 8-mouse cohort. |

The notebook states decoding chance as 0.25. That fits 4 classes; the claims file gives no chance level.

**B. Problems**

1. [affects a conclusion] `lcgc.mixed_anova` / `select`, cells 8–16. The main selection reading tests the time factor as an uncentred numeric TimeBin contrast. This is an untested assumption about how MATLAB's `ranova` works, and it was chosen because it is the reading that matches the paper's shares. Under the Methods' reading (categorical time bin), the modulated share is about 50 % and figs1a/figs1b fail outright. Even under the chosen reading the populations are not the paper's: 1377 against about 1186 stimulus-discriminative neurons, and 289 against 247 modulated. Every downstream claim inherits this.
2. [affects a conclusion] fig3a, decoding cell 3. The outcome rests on exactly 3 sizes, each with p between 0.025 and 0.039, under one seed. The seed-robustness runs used 150 permutations instead of the 1,000 that M3 specifies (a stated deviation), and they disagree (0–1 sizes). The decoder reading ("mingamma", the limit of MATLAB's MinGamma) is itself an assumption, and the pinv variant gives 2 sizes.
3. [affects a conclusion] figs5a, cell 28. The p-value falls on different sides of 0.05 depending on the PCA reading and the seed. The code window, which is closest to the paper's own pipeline, gives p = 0.002 against the paper's 0.074. That suggests this pipeline is not the paper's for dispersion.
4. [does not affect a conclusion] The same-condition selection variant (which passes figs1a fully) and the categorical and linear variants were only propagated to the share tables and the correlation tests. The PCA, decoding and M7 claims ran on the code-reading selection only.
5. [does not affect a conclusion] `lcgc.rm_anova_2x`. The post hoc tests are per-bin paired t-tests ×10, not Prism's pooled-error Bonferroni. This could change one branch of figs7di (palatability scale-shift, interaction p = 0.022 but no bin significant), but even with that branch flipped the claim stays at 2 of 5.
6. [does not affect a conclusion] `common_axis_tests`, "rm" reading. It pairs no-stim trial i with stim trial i as if they were the same subject, which is an arbitrary pairing. The ordinary reading decides fig2h anyway.
7. [does not affect a conclusion] Cell 7. `np.argmax(clock > 0.05)` returns 0 when no bin exceeds 5 %, so phasic-mixture and tonic-mixture are reported as "first selective bin −5.0 s".
8. [does not affect a conclusion] Data provenance, cell 11. Some sessions are flagged "retest selected" or "processed file not listed", and LCGC006 phasic palatability has only 2/83 neurons modulated, about the control rate. Session choice may explain the count mismatches; the notebook did not test this. The tonic tdTomato control has only 2 mice (5.88 % against 5.02 %).
9. Helpers I checked on synthetic data, all correct:
   - `mixed_anova` (categorical) and `rm_anova_2x` (including the Greenhouse-Geisser ε) match pingouin exactly.
   - `kendall_abs` matches scipy.
   - The closed-form scale-shift fit in `mod_types` matches a numerical least-squares fit in 198 of 200 random cases. In the other 2 it finds a lower SSE, and both fits fall outside the bounds there anyway.
   - The "code" contrast equals a two-sample t-test on Σt·y.
   - The decoder fits its scaling and class means on each fold's training trials only, so there is no train/test leakage.

**C. Could not check**

- What MATLAB's `ranova` actually does with `WithinModel 'TimeBin'` on a numeric factor (centred, orthogonalised, or raw), and what `fitcdiscr` does with MinGamma. Both decide outcomes. A notebook output showing the paper's MATLAB code run on one synthetic or dataset neuron, with p-values next to `lcgc.mixed_anova` (all three readings) and next to the decoder, would settle them.
- Whether fig3a is robust. The other four seeds would need 1,000 permutations each, not 150.
- The PCA, decoding and M7 claims under the same-condition selection. That output would show whether the reading that fits figs1a changes any outcome.
- How much the count mismatches come from session choice. Counts per mouse with the flagged sessions excluded would answer it.
- Plots: I only had the image placeholders, not the images. Values printed only inside the paper's figure panels were not available, per the claims file.
