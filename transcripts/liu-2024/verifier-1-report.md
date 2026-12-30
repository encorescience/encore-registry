**A. Outcomes** (24 claims in the claims file: 23 tested, 1 treated as blocked)

BC = `liu2024_behaviour_cells.ipynb`, RS = `rslds.ipynb`, CY = `rslds_cycle.ipynb`, ES = `rslds_estrogen.ipynb`.

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-accepting-escalates | reproduced | Both parts hold on both trial sets (BC 18). Accepting: rho 0.78 and 0.68. Smoothed resistance peaks at 40-60 s, then falls to 0.070. |
| fig1c-responsive-dominates | reproduced | All four readings give 0.829-0.844, within 0.839 ± 0.084 (BC 20). |
| fig1d-male-drives-mating | reproduced | The mean per-trial ratio on all trials is 11.75, within tolerance (BC 22). Only 1 of 6 readings passes, but it matches the paper's "in each trial, mean ± s.e.m.". The others are 7.1-9.3. |
| fig1e-interbout-interval | reproduced | 4 of 9 readings are within 13.7 ± 1.37 s, e.g. 13.63 and 14.00 s (BC 24). |
| fig1g-social-in-bouts-and-intervals | reproduced | The per-bout mean on all trials gives 0.635 and 0.219, both within tolerance (BC 26). The other three readings fail at least one number. |
| fig2c-few-tuned-cells | not_reproduced | Tuned cells are 7.4-34.2% with a median of 22.7%, against a 1-15% criterion (BC 30). This is stable over seeds. See problem 1. |
| fig2e-glm-behaviour-explains-little | partially_reproduced | No value is within tolerance (-0.033, 0.002, 0.006 over cells). The ordering holds and all are below 0.25, which is the criterion's partial rule (BC 32). |
| fig2f-glm-coupling | reproduced | 0.493 and 0.471, against 0.46 ± 0.046 (BC 34). |
| fig2i-persistent-cells | not_reproduced | The closest reading gives 20% of cells above 25 s and a mean of 15.5 s. Neither number is within tolerance in any reading (BC 36). |
| ed3b-pencil-cup | partially_reproduced | The direction holds (11.4 against 7.4 s, p 7.6e-16). Both means are far from 19.6 and 14.3 s, and the period is inferred (BC 38). |
| fig3a-rslds-fit | partially_reproduced | Only the 10-s interval matches (62.6%). The 1, 2 and 5 s intervals give 96, 91 and 77%, and the sample-code reading gives -87% (RS 8). The match comes from an in-sample fit at one chosen interval. |
| fig3c-integration-dimension | partially_reproduced | Reading (a) gives 126.6 s, in range; reading (b) gives 77.7 s, out of range (RS 10). The pass for (a) depends on the seed of one mouse, and the test is uninformative (problems 4 and 5). |
| ed3s-integrator-model | not_reproduced | Mean cvR2 is -6.5 (median 0.30) against 0.88. Tau is above 200 s in only 3 of 15 mice, two of them with A ≥ 1.0000 (RS 12). |
| ed4b-single-cell-ramps | not_reproduced | 3.5% of contributing cells have r2 > 0.5, against 56% (RS 14). Peak times are spread in 10 of 15 mice, but with no null. The notebook's own rule could call this partial. |
| fig4b-persistence-during-intervals | partially_reproduced | The main seed finds no difference (0.540 against 0.511, p 0.17). Three of the four check seeds are significant (p 0.013, 0.011, 0.042), and activity is higher in bouts than intervals (p 0.005) (RS 16). |
| fig4d-persistence-male-inhibition | partially_reproduced | It holds in 3 of 4 mice under the notebook's rule. m858 misses the author's 50% cut by 0.009, and all four mice exceed baseline + 2 SD (RS 18). |
| fig4h-peak-before-ejaculation | not_reproduced | Both parts hold in 2 of 4 sessions, and the drop occurs in 2 of 4. In m940 activity rises from 0.43 to 0.91 (RS 20). |
| fig5c-attractor-receptive-days | not_reproduced | Receptive exceeds unreceptive in 2 of 5 mice (p 0.40) or 3 of 5 (p 0.69). Unreceptive scores are 2.70 and 1.37, against the paper's 0.05 (CY 6). |
| ed6e-projection-unreceptive-days | partially_reproduced | It holds in m541 but not in the m542 file (0.604 against 0.644 and 0.626), so 1 of 2 (BC 40). |
| ed7-achw-across-cycle | partially_reproduced | Weighted cells have longer ACHW on the receptive day in both mice (p 6.8e-6, 1.8e-4). In 543 the other cells also differ (p 0.005) (BC 42). The interaction-only variant does not meet even the partial rule. |
| ed9j-ovx-hormone-priming | not_reproduced | The primed day exceeds both unprimed days in 0 of 3 mice, or 1 of 3 (CY 8). See problem 8. |
| fig5k-receptivity-correlation | not_reproduced | r2 is 0.008, 0.002 and 0.001, with p ≥ 0.57 (ES 5). See problem 9. |
| ed10c-population-mean-uncorrelated | reproduced | p is 0.44, 0.73 and 0.30, with r2 ≤ 0.027 (BC 44). It is weak evidence, because the companion positive result (fig5k) also fails here. |
| fig3k-perturbation-relaxation | blocked (data_missing) | See below. |

**The blocked claim (fig3k).** "Not attempted in the run's time" is not an adequate reason, since 24 fits took 10.5 min.
- **What the archive holds:** four files have a `laser_on` interval (m764, m774, m775, m776). All are named and keyworded `wireless_opto`.
- **Why they may not fit:** in the paper, the wireless device is the one used to stimulate the male, and its "laser-on period" is the male inhibition. The female perturbation used nVoke. BC 8 assigns `laser_on` to the female perturbation without checking.
- **What could be tested:** the linked sample-code repository contains `example_data/sub-M1188.nwb`, described as "female VMHvl nVoke perturbation imaging session". It has 87 cells and two `nvoke_led_on` bouts of 12.3 and 14.3 s. It is not among the 107 archive files. One mouse could be tested from it.
- If the `laser_on` durations turn out to be about 10 s, the archive files would be testable too.

**B. Problems**

*Claims file against the paper*

1. **[affects a conclusion] fig2c criterion.** The Methods define choice probability for a pair of behaviours. The criterion, and `choice_probability`, use one behaviour against all other bins. The pairwise reading was not run or flagged.
2. **[does not affect a conclusion] Smaller claims-file points.**
   - The Fig. 2i legend gives n = 4 mice for ACHW, while the criterion uses 15. No 4-mouse reading is shown.
   - fig3a calls ± 6.8 an SD, but the paper does not say what it is.
   - The header refers to rSLDS claims as blocked, but they were tested.
3. **[affects a conclusion] Missing criteria.** Eleven tested claims have no criterion in the claims file: ed3b, fig3a, fig3c, ed3s, ed4b, fig4b, fig4d, fig4h, fig5c, ed9j, fig5k. Their pass rules are the notebook author's own. Examples are the 50% "kept" cut (RS 17) and "most mice" (CY 5).

*rSLDS fits*

4. **[affects a conclusion] Seeds (RS 4, RS 10, CY 4, ES 3).** Each session is fit with one arbitrary seed.
   - The sample code says to select a seed with high model performance. It shows R2 from -1.18 to 0.94 across seeds for m541.
   - Poor fits were kept here, with forward R2 of -14.96 (m540) and -412 (543 day 1).
   - For m930, tau1 is 148.6 s with the main seed and 401-478 s with the other four. I substituted each of those values: the 15-mouse mean becomes 143-149 s, outside the 137.9 s limit. The fig3c "within range" result therefore holds only for the main seed.
5. **[affects a conclusion] The fig3c test is close to automatic (RS 10).** `time_constants` sorts the two values, so tau1 ≥ tau2 always. In 500 simulations of 15 random sorted pairs, the Wilcoxon test gave p < 0.05 every time. In reading (a), 3 of 15 mice have tau1 = tau2 (complex eigenvalues, no line attractor). Taking the largest of three states also biases tau1 upward.
6. **[affects a conclusion] fig3a metric (`fit_rslds`, RS 8).**
   - The Methods specify the Pearson correlation (R2) per dimension, and the authors' cross-validation notebook uses squared correlation. The notebook uses `r2_score`, which can be strongly negative.
   - The fits are in-sample, although the paper reports cvR2.
   - R2 falls steadily with interval length, so some interval will always match 64%.
7. **[affects a conclusion] Fit window (RS 4).** Seven of the 15 receptive sessions include 270-430 s after the annotation ends, which BC 37 treats as the pencil-cup period.
   - The authors' deposited model traces stop at the annotation end: m541 has 6451 frames (annotation end 640.6 s), and 543 has 10527 frames (1052.3 s).
   - The notebook fits 10455 and 13682 frames for these mice. This bears on fig3a, fig3c, ed3s, ed4b and fig4b.
8. **[affects a conclusion] ed9j analysis (CY 7-8).** The Extended Data Fig. 9j legend describes projecting non-primed days onto the dimension found on the primed day. The notebook compares scores from separate daily fits. The `OVX_3d` cells are aligned across days, so the projection could be run.
9. **[affects a conclusion] fig5k readings (ES 5).**
   - Each trial is min-max normalised on its own and its sign is set so activity rises after entry. Both steps remove differences in amplitude between trials, which is what the claim is about.
   - The paper points to Fig. 5h, a projection of other days onto one day's model. Neither that nor an unnormalised area was run.
10. **[affects a conclusion] Choice of integration dimension (RS 6).** It is the raw latent axis with the longer ACHW. The sample code warns that latents are defined only up to rotation. No alternative, such as the slow eigenvector, was tried. This bears on ed3s, ed4b, fig4b, fig4d, fig4h and fig5k.
11. **[affects a conclusion] K = 3 only.** The paper selected K by fivefold cross-validation, and the sample code compares K = 1 to 4. No other K was run.
12. **[affects a conclusion] ed3s cross-validation (RS 12).** Only free simulation over a whole held-out fold was run. Shorter horizons are allowed by the text and would raise cvR2. The tau result fails either way, so at best this becomes partial.
13. **[affects a conclusion] fig4h sessions (RS 20).** BC 3 lists 12 ejaculation intervals, but only four sessions were used. m764 `wireless_opto` was loaded and has one, but was not fit. The selection is not justified.
14. **[affects a conclusion] fig4b decoder (RS 16).** The data score uses one random split, while the shuffle averages 20. The p value crosses 0.05 with the seed.

*Single-cell analyses*

15. **[affects a conclusion] ACHW depends on recording length (BC 38, BC 42).** For a simulated process with a true half-width of 20 s, `achw` returns 14.3 s from 300 s of data, 16.5 s from 530 s and 18.1 s from 1050 s.
    - In ed3b, the cup period is shorter than the free period. This explains part of the drop, but probably not all of it.
    - In ed7, 543's receptive day is about twice as long as its other days. That could account for the small change in "other" cells that fails the criterion.
16. **[affects a conclusion] Tie-break in m541 (BC 40, 42).** Both factors sit at the 50-s cap, so factor 1 was chosen by assumption. ed6e shows the other factor, which holds in both mice. ed7 does not show it.
17. **[does not affect a conclusion] GLM details (BC 32).**
    - The best fixed penalty for the lagged models is the largest one tried.
    - Penalty selection uses fold errors from models that were trained on the test fold.
    - Shuffled folds, which "tenfold" also allows, were not run, but the criterion specifies contiguous folds.
18. **[does not affect a conclusion] Duplicate recordings (BC 9).** `dedupe` compares annotations only, so m776's identical trace is counted twice in the "all male-annotated" set. That reading is out of tolerance anyway.

*Checks that passed.* `matlab_smooth` and `achw` match the sample code. The ROC areas match scikit-learn, and `ridge_cv_multi` and `ridge_cv_coupled` match reference ridge fits. The forward-simulation state index follows the sample code. The archive lists 107 files, as stated.

**C. What I could not check**

I did not open any dataset files or re-run the notebooks. I used the archive API, the public sample code at the cited commit with its example files, and synthetic data. These outputs would settle the open points:

- **fig3k, fig4d:** start and duration of each `laser_on` interval.
- **ed6e, ed7:** cell-by-cell correlation between the m541 weights file and `WT_3d` day 3. Only the m542 file was checked (0.80), so m541's cell order is assumed.
- **ed7:** results for m541 with factor 2, and with days cut to equal length.
- **ed3b:** ACHW with the free period cut to the cup period's length.
- **fig2c:** pairwise choice probabilities.
- **fig2i:** per-mouse values for the whole-recording reading, to judge a 4-mouse subset.
- **fig3a, fig3c, fig5c, ed9j:** several seeds per session with the best fit selected, fits cut at the annotation end, squared-correlation and held-out scores, and K = 1 to 4.
- **rSLDS validity:** a comparison of the notebook's fitted weights with the deposited weights for m541 and 543.
- **fig4h:** a list of all sessions with ejaculation, and results for each.
- **fig5k, ed9j:** the projection analyses, and an unnormalised area for fig5k.
