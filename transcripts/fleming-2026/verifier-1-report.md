**Verifier report, round 1: Fleming et al. (2026), OSF:b9z5v**

I took the claim set (25) from `fleming-2026.yaml`. No claim is blocked in the notebook. The OSF API lists three files, and `Data and code.zip` has version 1, 5,858,107 bytes and SHA-256 `98750deb…`, matching the notebook.

### A. Outcomes

| claim | outcome | reason |
|---|---|---|
| sample-exclusions | reproduced | Cell 11: 4 attention failures and 4 CGM-only failures leave 48, the same as the key. The rule is the code's, which is wider than the Methods' (problem 3). |
| table1-demographics | reproduced | Cell 13: age 41.2 (SD 14.6), 36 F / 12 M, BMI 25.67, BMI groups 2/26/8/12. |
| model-fit-diagnostics | reproduced | Cell 17: on the claim's seed both models have 0 divergences, Rhat ≤ 1.061, E-BFMI ≥ 0.63 and 0 treedepth hits. The 1LR model fails on 1 of 5 seeds (+3000, Rhat 1.118). |
| figs2-model-comparison | reproduced | Cell 19: the 2LR model is ahead; ELPD difference / SE is 16.10 to 16.22 on all seeds (tolerance 14.4 to 17.6). |
| figs3-parameter-recovery | reproduced | Cell 21: on the claim's seed r = 0.948, 0.969, 0.841, all within tolerance. Reward learning rate falls below 0.846 on 2 of 5 seeds (0.818, 0.822); the 5-seed mean of 0.883 is within. |
| fig2c-iauc-age-primary | reproduced | Cell 25: iAUC ~ age gives β = 0.036, 90% HDI 0.007 to 0.063, matching the paper's 0.03 (0.007 to 0.06). |
| fig2c-iauc-age-combined | reproduced | Cell 27: with no study term β = 0.025, 90% HDI 0.006 to 0.043; on the paper's window 0.023 (0.007 to 0.041). |
| fig2d-fasting-age | reproduced | Cell 29: combined β = 0.011, HDI 0.0008 to 0.021 (lower bound positive on all 5 seeds). Primary β = 0.011, HDI −0.005 to 0.027, which includes 0 as the paper says. |
| iauc-adiposity-none | reproduced | Cell 31: the combined weight coefficient's 90% HDI includes 0 in every form. The primary lower bound is −0.010, so the paper's printed 0.01 is a lost minus sign. |
| fig2e-fasting-adiposity | reproduced | Cell 33: weight + height model; primary 0.0195 (0.006 to 0.033), combined 0.0141 (0.004 to 0.023); both HDIs positive and both means within tolerance. |
| tables2-fasting-iauc-correlation | reproduced | Cell 35: on the code's window r = 0.154, p = 0.297. On the paper's 2 h window r = 0.124, outside tolerance, so this outcome depends on the window reading (problem 4). |
| fig3-reward-lr-iauc | reproduced | Cell 39: per-draw r = 0.319 (0.238 to 0.400) on the natural scale, P(r > 0) = 1.0, stable across 5 seeds. |
| loss-lr-iauc | reproduced | Cell 41: r = 0.233 (0.167 to 0.312). |
| sensitivity-iauc-none | reproduced | Cell 43: 66% HDI −0.092 to 0.035 includes 0 under every reading. |
| fasting-lr-correlations | reproduced | Cell 45: reward 0.311 (0.222 to 0.402), loss 0.305 (0.207 to 0.407). |
| accuracy-iauc-none | reproduced | Cell 49: every 66% HDI includes 0, in both phases, under every reading and on all 5 seeds. |
| winstay-iauc | reproduced | Cell 51: passes only with the authors' code definition (r = 0.164, P = 0.868; or 0.143 and 0.838 on the paper's window) or O4(a) on the paper's window (P = 0.934, tolerance edge 0.935). O4(a) and (b) on the code's window give P = 0.953 and 0.955, outside tolerance. |
| fig4ab-reward-lr-phq9 | reproduced | Cell 53, reading (a): r = 0.196 (0.062 to 0.335). Reading (b) has an HDI that includes 0. |
| reward-lr-shaps-aes | reproduced | Cell 55, reading (a): SHAPS 0.201 (0.083 to 0.326), AES 0.195 (0.079 to 0.320). |
| fig4cd-iauc-phq9 | reproduced | Cell 57: r = 0.194, HDI −0.063 to 0.421, P = 0.904; all three conditions hold. |
| iauc-other-symptoms-none | **not_reproduced** | Cell 59: the AES 66% HDI excludes 0 on 4 of 5 seeds (lower bounds 0.032, 0.001, 0.022, 0.017; only the claim's seed gives −0.013). The exact flat-prior posterior gives a lower bound of +0.015 (problem 1). On the paper's window the single seed gives −0.001, but the same calculation gives +0.019. The margin is narrow. |
| affect-decline | reproduced | Cell 61, rank index with random slopes: slopes −0.077, −0.104, −0.210 starting from 57.9, 37.6, 66.4, all HDIs below 0. |
| affect-engagement-reward-lr | reproduced | Cell 63, main reading: interaction 0.414 (0.046 to 0.783); lower bounds on the 5 seeds 0.046, 0.018, 0.056, 0.039, −0.001. Every other iAUC and reward learning rate interaction's 90% HDI includes 0. |
| figs4a-training-learning | reproduced | Cell 65, two-way ANOVA with no-responses as errors: block F = 18.54, partial η² = 0.283; pair F = 32.24, partial η² = 0.407; order 0.81 > 0.72 > 0.58. |
| figs4bc-test-phase | reproduced | Cell 67: t(47) = 4.518, d = 0.652; F(2,94) = 7.29, p = 0.0011, partial η² = 0.134. |

### B. Problems

1. **[affects a conclusion]** Cells 59 and 47 (`zreg`): the absence verdict is read from the claim's seed only. The 5-seed column (`hdi66_5_seeds`) shows the AES 66% HDI excluding 0 on 4 of 5 seeds. I checked the expected noise synthetically: with 4000 draws, the HDI lower bound has an SD of about 0.01 around a true value of +0.016, and it lands at or below 0 only about 5% of the time. The seed-0 result is therefore a Monte Carlo artefact, and the notebook's `hdi66_includes_0 = True` for AES is wrong. Borderline absence tests need more draws or the closed-form interval.
2. **[affects a conclusion]** `glucose_rl.iauc` has a bug. When a segment starts exactly at baseline (y1 = 0) and the next reading is below it, the code takes the "crossing" branch with x0 = x1 and adds a negative area. A synthetic series 5.0, 5.0, 4.8, 6.0 gives 0.079 instead of 0.104. The first segment always starts at baseline, and readings are in 0.1 mmol/L steps, so this can happen. It was not counted. Each case is probably small (about 0.01 to 0.05 mmol/L·h), but it feeds every iAUC claim, including the narrow r tolerance in tables2-fasting-iauc-correlation.
3. **[does not affect a conclusion]** Cell 11 / `scores`: the attention rule is the code's (`Attention_1 != 0 | Attention_2 != 3 | both hard checks failed`). The Methods, and the claim's criterion, name only one easy check, in the BAI. Participants 29, 34 and 36 fail only on `Attention_2`. With a literal one-easy-check rule, if `Attention_1` is the BAI item, only participant 10 fails attention and the final sample would be 50. The counts match the paper and the key, so the paper's text under-describes the rule. The notebook never shows which item is the BAI check.
4. **[affects a conclusion]** `window` and cell 22: the main "code" window runs to the second reading at or after 2 h, past the 2 h that the claims file fixes. The "paper" variant stops at the last reading at or before 2 h, without interpolating to exactly 2 h; a reading interpolated to 2 h was not run. tables2-fasting-iauc-correlation passes only under the code window. I accepted it because it matches the paper's r and p, but I could not verify the R code.
5. **[does not affect a conclusion]** Cell 15 / `pst_model`: O1's initial-Q readings were not all run. Q0 is 0 for 2LR and 0.5 for 1LR, as the Stan files are said to set it; the claims header asks for every named reading. The near-exact matches (0.319 against 0.32, z = 16.2) suggest this is the authors' setup. Note also that the model comparison mixes the change in initial Q with the number of learning rates.
6. **[does not affect a conclusion]** `diagnostics`: Rhat is NumPyro's classic split-Rhat, not Stan's rank-normalised version. The 1LR model's beta Rhat ranges from 1.06 to 1.12 across seeds, so its "fitted well" result is fragile.
7. **[does not affect a conclusion]** Cell 21: the claims file assumes the recovery seed "cannot change the outcome much". The 5 seeds show it does for the reward learning rate (0.818 to 0.948).
8. **[does not affect a conclusion]** Cell 51: winstay-iauc passes only under the authors' code definition (a "win" is choosing the better symbol, and a no-response counts as choosing the right-hand symbol), which is neither O4 reading, or under O4(a) on the paper's window at the tolerance edge on one seed. The claims file's O4 misses the authors' definition.
9. **[does not affect a conclusion]** Cells 25 to 59: the 5-seed rows exist only for the code window; the paper-window rows are single-seed.
10. **[does not affect a conclusion]** `psis_loo`: 46 to 86 observations per model have Pareto k > 0.7, and r_eff is taken as 1. This is immaterial next to an ELPD difference of 478.

The helper functions I checked on synthetic inputs behave correctly: `rm_anova` matches statsmodels AnovaRM; `hdi`, `bayes_lm` (against `flat_lm`) and `loo_compare` are correct; the test-phase "correct" rule gives the higher-probability symbol for all 15 pairs.

### C. What I could not check

- **The authors' R and Stan code is not in my materials.** I could not confirm Q0 per model, the window rule, the attention rule, the win-stay definition, how blocks are formed, or the `stan_lm` R2(0.5) prior. Printing the relevant excerpts of `pst_base*.stan` and `03_build_data.R` / `04_analysis.R` in the notebook would settle these.
- **Attention items.** The text and response options of `Attention_1` to `Attention_4` from `cgm questionnaires.html` would show which item is the BAI check.
- **Size of the iAUC bug.** The number of segments with y1 = 0 and y2 < 0 per participant, and iAUC recomputed with the bug fixed, for both windows.
- **AES and the other borderline absence tests.** The flat-prior 66% interval, or the HDI from 20,000 or more draws, and a `stan_lm` R2(0.5) variant, which the paper's code uses.
- **Q0 sensitivity.** Both models fitted under both Q0 readings (0 and 0.5), with the LOO and correlation outputs.
- **iAUC at exactly 2 h.** A window that interpolates the reading at exactly 2 h after the first reading, as a third window reading.
