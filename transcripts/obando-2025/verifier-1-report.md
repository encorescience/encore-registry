**A. Outcomes** (31 claims in the claims file: 30 tested by the notebook, 1 treated as blocked)

| Claim | Outcome | Reason |
|---|---|---|
| sample-exclusions | reproduced | Cell 18: under the paper code's rule (signal detection trials count at 200–500 ms, test trials need DT > 0), the counts are 25, 13 and 159, split 58/50/51. The claims file's own readings (a) and (b) do not match (see B6). |
| figs3-nondecision-time | reproduced | Cell 20, the criterion's reading (any response under 500 ms, n = 196): 295.2 / 294 / 290.2 / 293 ms and 43.7 trials, all within tolerance. The code's 200 ms floor gives 309.9 / 299 / 309.3 / 296 ms and 40.7 trials with n = 195. |
| table-s1-accuracy-learning | reproduced | Cell 22/23, reading d: 0.457, −0.014, 1.468, 0.314 with 30852 observations. The interaction has p = 0.0055 and coherence p < 0.001. |
| table-s2-decision-time-learning | reproduced | Cell 22/23: trial −0.038 (p < 0.001) and interaction −0.321 (p = 0.0003). Intercept and coherence are within tolerance. |
| fig3a-learning-curves | reproduced | Cell 25: both error and DT are lower in the last bin than the first in all three conditions. At 5% the error drop is tiny (0.459 → 0.453). |
| fig3e-drift-scales-with-coherence | reproduced | Cell 28, deposited per-condition fits: starting drift is 0.062 < 0.264 < 0.484 and change in drift 0.032 < 0.061 < 0.213. |
| fig3f-starting-threshold-similar | reproduced | Cell 28: every pair of 89% HDIs overlaps, by 0.042, 0.189 and 0.071. The 5% vs 10% overlap is small. |
| fig3f-threshold-decreases | reproduced | Cell 28: the slope is −0.058, −0.060 and −0.084, so it is negative in all three conditions and most negative at 15%. |
| fig3b-block2-dt-by-coherence | reproduced | Cell 30: 0.880 < 0.942 < 0.999 s under reading (a), with the same order under (b). |
| fig3d-evcl-fits-block2-dt | reproduced | Cell 32: under all 6 timing/skill readings, EVCL error is below greedy (main reading 0.0074 vs 0.391) and EVCL decision times keep the data's order. |
| fig4ab-model-threshold-policies | reproduced | Cell 34: the greedy threshold does not vary with λ (spread 0) and rises with u(0). The EVCL fit gives start +0.077, change +0.435 and interaction −0.449. |
| fig4c-block2-threshold-regression | reproduced | Cell 37: start 0.160 [0.096, 0.218] and change 0.308 [0.197, 0.464], interaction −0.305, final threshold +0.261. |
| table-s6-dt-skill-and-learning | reproduced | Cell 45/46: 0.320 (p < 0.001) and 0.534 (p = 0.0006); intercept −0.225; 3845 observations. |
| table-s6-dt-interaction-trend | reproduced | Cell 45: −0.539 [−1.190, 0.113], p = 0.105. |
| table-s6-dt-final-threshold | reproduced | Cell 45: 0.515 [0.417, 0.613], p < 0.001. |
| table-s7-dt-no-interaction | reproduced | Cell 45/46: 0.310, 0.440 and 0.524, all within tolerance with p ≤ 0.0025. |
| figs11-threshold-no-interaction | reproduced | Cell 37: start 0.185 [0.114, 0.260] and change 0.234 [0.105, 0.375]. |
| figs12-window-robustness | reproduced | Cell 41: both effects are positive in all 12 windows. The intercept falls from 1.006 (trials 1–25) to 0.962 (1–200), and its rank correlation with window size is −1. |
| figs14-collapsing-bound-fixed-angle | reproduced | Cell 37: start +0.299, change +0.263 and interaction −0.850. The change HDI touches 0, which the criterion does not judge. |
| figs15-collapsing-bound-angle-compensates | reproduced | Cell 37/39: both threshold and angle have the predicted signs. The high-start bound encloses more area than the low-start one (code AUC 124.4 vs 100.5, the paper's 124 vs 101), and the bounds reach 0 at 2.25 and 2.31 s. |
| ddm-fit-sanity | reproduced | Cell 37: Block 2 drift is −0.006 [−0.037, 0.025]. Non-decision time is 14, 31 and 27 ms in Block 1 and 6 ms in Block 2, all under 50 ms. |
| table-s11-collapsing-bound-dic | reproduced | Cell 43: the deposited DICs (23161/25879, 18294/21231, 16503/18623) match the paper, and the collapsing bound is lower in all three conditions. |
| table-s3-decision-time-predicts-learning | reproduced | Cell 48: 0.032, 0.044 and −0.053, all within tolerance, with p < 0.001 (but see B7). |
| tables-s4-s5-without-long-decision-times | reproduced | Cell 48: 27907 and 20574 observations; DT coefficients 0.035 (p < 0.001) and 0.034 (p = 0.002). |
| figs6-lapses-long-decision-times | partially_reproduced | Cell 50: the count and fraction match (2945, 0.0955). But all three error-rate CIs exclude 0.5: [0.436, 0.496], [0.406, 0.466] and [0.394, 0.462]. They count as "near chance" only if the lax "nearest end within 0.05" reading is used (see B2). |
| figs2-pilot-learning-without-confidence | blocked (data_missing), partly testable | The archive (287 files, no child components) has no data with confidence judgments and no 594-participant pilot. However, the archive's wiki says `evcl1-pilot8` is the pilot that `process_rawdata.ipynb` uses for the Fig. S2 survey answers, so the survey part and the 5%/15% accuracy and RT trends could have been reported (see B1). |
| figs19-discount-factor-one | reproduced | Cell 52: 1 is best under both sets (error 0.0074 vs 0.2495 at 0.99). It sits on the edge of both sets; the code's own unbounded search gives 0.998. |
| figs20-evcl-equals-greedy-without-learning | reproduced | Cell 54: the thresholds are equal to within 1e-12 in every condition. This holds by construction. |
| figs18-sophisticated-greedy-mismatch | reproduced | Cell 56: at a 1-trial step the highest first threshold is at 5%. At both steps the model's DT order (15 < 10 < 5) is the reverse of the data's. |
| figs17-greedy-dt-rises-with-coherence | reproduced | Cell 58: 0.027 < 0.367 < 0.662 s from initial skill and 0.392 < 0.543 < 0.764 s from final skill. |
| figs21-decaying-threshold-block2 | not_reproduced | Cell 60: the model's first-bin DTs are 0.868, 0.975 and 0.932 s, ordered 5 < 15 < 10, while the data are ordered 5 < 10 < 15. The "from end of Block 1" variant has the same order and its DT does not fall at 10% and 15%. This fails the criterion's third condition, which may be stricter than the paper's "qualitatively" (see B3). |

**B. Problems**

1. **[affects a conclusion]** Cells 13–14, figs2. The notebook's own markdown says the wiki and `process_rawdata.ipynb` use `evcl1-pilot8` for the survey answers; I confirmed this in the wiki and in the archive listing. The notebook still prints none of them: the survey rows (786, two per participant) are never tabulated, and the 5%/15% learning curves are never computed. The claim is therefore partly testable, with the caveat that n = 393 ≠ 594 and there are no 2.5/10/30% conditions. The statement that pilot8 "has other participants" has no supporting output.
2. **[affects a conclusion]** Cell 50, figs6. Both readings of "lies within 0.05" are printed, but no outcome is chosen. Under the natural reading (the whole CI inside 0.45–0.55, or covering 0.5), all three conditions fail; under the lax reading, all pass. The binomial CI also pools trials and ignores clustering by participant. The claims file's bound is ambiguous; I am reporting that, not correcting it.
3. **[affects a conclusion]** Cell 60, figs21.
   - The "near 0.5" rule here uses only the strict reading, unlike figs6. This does not change the outcome.
   - The failed condition order is set by the hand-tuned Block 1 starting thresholds taken from the code (0.98, 1.08, 1.07), which are not in Tables S8/S10. With A = 0.01, DT ≈ z²/(c_i²u² + c_o²), so the 10% vs 15% order comes from a 0.01 difference in z0.
   - The criterion's "same order at the start" is the claims file's reading of "qualitatively matched", and the paper's figure was not available to check it.
4. **[does not affect a conclusion]** Cells 26–43. All DDM claims (fig3e, both fig3f, fig4c, figs11, figs12, figs14, figs15, ddm-fit-sanity, table-s11) are summaries of the deposited posteriors, not refits.
   - Cell 8 checks that the input table and the Block 1 estimates are identical to what the notebook rebuilt, which is good.
   - No output shows the deposited fits' priors (Table S12), sampler settings, or which Block 2 threshold prior figs14 used. These are confirmations of the authors' outputs, not independent fits.
5. **[does not affect a conclusion]** Cell 12. The deposited Block 1 fits code trial 200 as covariate 0 (153 rows). The effect on the Block 2 regressors is never quantified. It is the paper's own analysis, as the exact matches show.
6. **[does not affect a conclusion]** Cell 18, `exclusion_counts`. The match needs the code's validity bounds; the claims file's readings (a) and (b) give 17/0/180 and 0/0/197. The claims file's list of readings is incomplete; following the linked code is the right choice.
7. **[does not affect a conclusion]** Cell 48. Tables S3–S5 run OLS on about 194 copies per participant of a participant-level outcome, so the t and p values are pseudo-replicated (effective n = 159). The criterion and the paper prescribe this, so the outcome stands, but the significance is not meaningful.
8. **[does not affect a conclusion]** Cells 22 and 45. statsmodels Wald-z p-values are used in place of Satterthwaite (e.g. p = 0.105 vs 0.107). The estimates agree to three decimals.
9. **[does not affect a conclusion]** Cells 26–28. O5 (pooled fit) and O6 (posterior median) were not run; the pooled trace (`angle_DT_fixedtheta_order_allcoh`) is deposited but unused. Each claim already passes under one reading.
10. **[does not affect a conclusion]** figs3. The "stable" part of the statement (no drift over signal detection trials) is not examined. 45 signal detection RTs exceed the 500 ms limit and 9 are 0 ms; the notebook prints these but does not explain them.
11. **[does not affect a conclusion]** `run_model` and `optimal_z0`. I checked these parts:
    - Reward rate matches the paper's Eq. 10.
    - ER and DT match the closed form and a simulation (my synthetic test).
    - `hdi` matches analytic 89% intervals on normal and exponential samples.
    - `exclusion_counts` gives correct counts on a toy table.

    Three things can only be checked against the deposited code: the Eq. 6 update, the OPC target's error-rate clamp at 0.499, and the fact that `Rtot` leaves out the last step's reward.

**C. What I could not check**

- Whether the numpy model matches `model_reduction.py` and `model_funcs.py`. This needs an output running the original functions next to `ob.run_model` and `ob.optimal_z0` on a few parameter sets (e.g. Table S8 at each condition).
- The deposited fits' specification. This needs the priors, formulas and sampler settings printed from the `fit_hddm_*.ipynb` files or the `hddmfits/fits` objects, for each fit used.
- figs2. This needs the pilot8 survey answer proportions by condition, the 5%/15% Block 1 accuracy and RT bins, and an overlap check of pilot8 participants against the 594.
- figs21. This needs the model values the code's Fig. S21 cell produced (stored outputs of `model_v_data_plots.ipynb`), to see whether the paper's own model also had 10% above 15% at the start of Block 2.
- The raw-file check covered 20 of 197 files (cell 5). A full comparison, done across separate runs to stay under the rate limit, would close this.
