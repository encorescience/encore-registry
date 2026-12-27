**Round 1 verifier report: doi:10.7554/elife.72040, DRYAD:2z34tmpn0 v142139**

The claims file has 55 claims. The notebook tests 36 and blocks 19. My outcomes for the 36 are 24 reproduced, 10 partially_reproduced and 2 not_reproduced. I agree with all 19 blocks.

"Main" is the notebook's main pair selection: exported Peak Z-score, rate rule O4a, pyramidal BA cells and deposited class labels.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1-pair-counts | reproduced | Cell 17, main: 1987 pairs, 644 eligible pre-surge (within 714 ± 71), sum 207. All are in tolerance under one combination. It depends on the Z choice (B1). |
| fig1e-presurge-synchrony | reproduced | 75 pairs, 11.6%. 9.3% are also synchronous post-surge (bound 9.6%) and 6.7% pre-pellet (bound 40%). The first bound is narrowly met, and the result depends on B1. |
| fig1g-postsurge-synchrony | partially_reproduced | The count of 132 and both bounds (5.3%, 6.8%) hold. The share fails: 14.0% of post-surge eligible pairs, or 20.5% of pre-surge eligible pairs, against 18 ± 1.8%. |
| figs1c-few-pairs-in-both-epochs | reproduced | 7 pairs, 3.4% of the sum and 3.5% of distinct pairs (3 ± 0.5%). |
| figs1def-pellet-pairs | reproduced | 98, 82, 176 and 31, all in tolerance (cell 20). |
| fig1eg-directionality | reproduced | 37/38 and 58/74, all in tolerance. |
| figs1gh-synchrony-epoch-specific | reproduced | The selected epoch is higher at p < 0.001 in all four groups, for both values, both Z scalings and both tests (cell 22). Selection on that epoch favours this. |
| figs1i-direction-proportions | reproduced | χ² p = 0.454 (0.546 with Yates); 49.3% against 43.9% dHPC-led. |
| fig2b-ba-cell-types | partially_reproduced | Applying M4 gives Robot 44 (in tolerance) under O5b, but Pellet 52, both 51, none 103 (all out). No version meets all five counts. The deposited labels match exactly, but they are the paper's own result. |
| fig2d-place-cell-types | reproduced | 319: 213/25/81. The cut-offs were read from the authors' colours, so the split is not independent (B4). |
| fig2d-distal-correlation-lower | reproduced | Dunn p = 0.0062 against nest and 0.0003 against proximal, the printed values. |
| fig2d-distal-peak-distance-higher | reproduced | x-axis distance: Dunn p < 0.0001 against nest and 0.0092 against proximal. |
| fig2d-nest-proximal-similar | reproduced | Dunn p = 0.057, Bonferroni p = 0.066. This is borderline with 25 proximal cells, whose mean Z' is higher (0.68 against 0.50). |
| fig2e-stability-falls-with-distance | reproduced | r = -0.2203 and 0.2808 (x-axis), both in tolerance, p < 0.0001. |
| figs2-2b-robot-post-gradient | partially_reproduced | Z' r = -0.1771 is in tolerance. x-axis distance r = 0.1274 (p = 0.023) is outside 0.11 ± 0.011. The deposited 2-D distance gives 0.1109. |
| figs2-2c-pre-post-gradient | partially_reproduced | Z' p = 0.30 holds. x-axis distance r = 0.2764 is outside 0.2239 ± 0.022. The 2-D distance gives 0.2240. |
| fig2f-gradient-only-with-robot-cells | not_reproduced | Robot r = -0.2532 but p = 0.079 (n = 49). No unit or O6 reading reaches 0.05 with the deposited labels. With classes computed from the rates, r = -0.30, p = 0.034, which would be partial. |
| fig2gh-distal-robot-paired-remap | partially_reproduced | Pre-surge p = 0.036 (n 5/12), post-surge p = 0.073 (n 12/17), Robot lower in both. Under T3(c) neither holds (0.19, 0.38), nor with the deposited lists (0.067, 0.062). |
| fig2gh-nest-proximal-unaffected | reproduced | p = 0.73 and 0.30. Rate rule O4b gives p = 0.011 post-surge. |
| figs2-3c-residual-remapping | reproduced | Post-surge p = 0.010, pre-surge p = 0.42. The effect is absent with computed classes (0.93) and weaker with Z over all bins (0.058). |
| figs2-3d-both-directions-remap | partially_reproduced | Once per epoch: distal led p = 0.037, leading p = 0.066. Once per cell, neither holds (0.053, 0.066), which would be not_reproduced. |
| figs2-3e-more-pairs-after-surge | partially_reproduced | Goodness of fit: all dHPC→BA p = 0.031, all BA→dHPC p = 0.001, distal→Robot p = 0.76, but Robot→distal p = 0.059 (1 against 6 pairs). Nothing is significant in the 2 x 2 reading. |
| figs2-4ab-peak-times-differ | reproduced | 3 of 18 Robot-distal pairs share a bin (16.7%), below the 50% bound. This is about the 14.3% chance level. |
| fig2i-place-cell-rates-similar | reproduced | p = 0.51 pre-surge and 0.24 post-surge (n 5/16, 12/22). Low power. |
| fig2j-robot-cell-rates-similar | reproduced | p = 0.58 and 0.91 under O6a. The pre-surge O6b comparison has n = 1 and cannot be tested. |
| figs2-4c-robot-cells-fire-more | reproduced | Mann-Whitney p < 0.0001 under both readings, and it holds per BA cell. |
| figs2-4d-only-distal-reduced | reproduced | Pre-robot against robot: 0.22 against 0.45, p = 0.022. Pre- against post-robot shows nothing (0.96). |
| figs2-4eh-synchrony-without-rate-change | reproduced | Peak Z p ≤ 0.013 in both comparisons under all three tests. Rates p ≥ 0.11, although the post-surge rate is double (8.4 against 4.0 Hz, n = 12). |
| fig4c-stimulation-remaps-distal | reproduced | Z' Bonferroni p = 0.0395; x-axis distance Dunn p < 0.0001. The Z' part depends on the uncorrected KS test (B5). |
| fig4d-stimulation-gradient | partially_reproduced | Z' r = -0.1320 matches. x-axis distance r = 0.2196 is outside 0.1625 ± 0.016. The 2-D distance gives 0.1625. |
| fig4h-no-effect-distal-stable | reproduced | All distal comparisons p ≥ 0.85. |
| fig4i-no-effect-no-gradient | reproduced | p = 0.44 and 0.67 (x-axis). |
| figs4-1d-stimulation-against-post | partially_reproduced | Z' ANOVA p = 0.0325 holds. x-axis distance differs among types (Kruskal-Wallis p = 0.030) and depends on position (p = 0.039). The 2-D distance meets every part. |
| figs4-1e-pre-against-post | partially_reproduced | Three of five parts hold: distance proximal-distal p = 0.028, distance regression p = 0.0003, Z' regression p = 0.79. Both Z' comparisons fail (p = 1), and r = 0.2266 is outside tolerance. |
| figs4-1kl-no-effect-other-sessions | not_reproduced | x-axis distance, pre against post: r = 0.273, p = 0.029. The 2-D distance gives p = 0.064 and would be reproduced. |
| app1f-speed-not-correlated | reproduced | All four p ≥ 0.64 per cell and ≥ 0.55 per day. |

**Blocked claims.** I queried the archive's API. It lists one version (142139) with seven files, whose checksums match the notebook's, and links only to the article. All 19 are blocked, data_missing:

- **Behaviour:** fig1b-success-rate, fig1b-foraging-latency, fig4a, fig4f, app1e. No success rates or foraging times are listed.
- **Theta:** figs2-2d, fig4e, fig4j.
- **Figure 3:** fig3b, both fig3j claims, figs3-1-distance-and-stimulations, figs3-1dh, fig3k. No file covers these experiments.
- **Finer or other recordings:** figs4-1gh, app1a, app1bc, app1d.
- **figs2-1c-robot-cells-sustained:** The BA rates end at 6 s and the criterion needs 9 to 10 s. The session comparison from 0 to 6 s could have been run as a partial description. It would not decide the claim.

## B. Problems

1. **[affects a conclusion] The Figure 1 counts depend on the Z-score source (cells 10, 14, 17; `synchronous`).**
   - M5 and the Methods define Z by the mean and SD of the corrected correlogram. Main uses NeuroExplorer's exported Peak Z-score instead. The paper's program supports this, and the notebook discloses it.
   - Under `Z all bins` with rule O4a, fig1-pair-counts, fig1e, fig1g, figs1def and fig1eg would all be not_reproduced: 107 and 145 pairs, 229 pellet pairs, 40 shared. figs1c would be partial (6.3%).
2. **[affects a conclusion] Blank Peak Z-scores silently count as "not synchronous" (cell 10, `synchronous`).**
   - 36 pre-surge and 23 post-surge eligible pairs have no exported value yet exceed 3 from the export's own Background Mean and Stdev.
   - Counting them gives about 111 and 155 pairs, both out of tolerance. `z_background` is computed but never run as a selection. The blanks may be an earlier screening step by the authors, which would make the agreement partly inherited.
3. **[affects a conclusion] The x-axis distance does not reproduce the paper's distance statistics (cells 8, 29, 46, 48, 50).**
   - The notebook follows M3 and the Methods correctly. The deposited 2-D distance gives the printed r in every regression, so the paper's text and its numbers disagree.
   - The choice changes figs2-2b, figs2-2c, fig4d, figs4-1d and figs4-1kl, which would all be reproduced with the 2-D distance. This should be stated beside those outcomes.
4. **[does not affect a conclusion] Place cell types are partly circular (`cell_type`, cells 4, 27).**
   - The limits of 10 and 20 pixels were fitted to the authors' fill colours, so 213/25/81 confirms the labels, not the 25 cm rule.
   - The helper says the pixel has "no stated size", yet cell 8 shows all field sizes are multiples of 9 cm², which suggests 3 cm pixels. The proximal band would then be 30 cm, not 25 cm. This was neither noted nor tested.
5. **[affects a conclusion] The KS test is uncorrected for estimated parameters (`ks_normal`, `three_types`, `two_groups`).**
   - The assumption is stated and is reasonable for a test named only "Kolmogorov-Smirnov". Part of its justification is that it returns the printed p-values, which is choosing by outcome.
   - With Lilliefors' correction, fig4c's Z' comparison becomes Dunn p = 0.22 and the claim would be partial. figs2-3d (once per epoch, distal led) would become p = 0.084 and lose its partial.
6. **[affects a conclusion] Open readings were not all carried through (cells 15, 32, 33, 36).**
   - Computed BA classes use only O5b. O5a and the deposited "normalised" values, which agree best with the labels (222 of 250), never reach Figure 2F to 2H.
   - T3(c), the two-way ANOVA, is run only for main, where it removes the pre-surge effect in fig2gh-distal.
7. **[does not affect a conclusion] The paper's 714 matches a different population.** With all 258 BA cells, interneurons included, exactly 714 pairs are eligible pre-surge (cell 17). Main gives 644. Excluding interneurons follows the Methods, but with all cells fig1e's first bound fails (11.4%). Cell 20 does not repeat the pellet and direction counts for that population.
8. **[does not affect a conclusion] The exported Peak Position is loaded but never compared with the computed lag (`correlograms`).** The paper's program selects on it. The listed post-surge pair with lag -0.165 s, exported Z 3.48 and all-bin Z 9.89 (cell 11) suggests the two can differ.
9. **[does not affect a conclusion] The 10 s exclusion of robot attempts cannot be applied or checked.** Cell 4 finds 338 and 339 activations over 30 days, against 331 over 32 days in the paper. The notebook reports the mismatch.
10. **[does not affect a conclusion] Selection statements are missing from the cells I was given.** The claims file asks the notebook to say that selection favours fig1e, fig1g, figs1gh and figs2-4eh. Cells 16, 21 and 43 do not. The text may be in the removed cells.
11. **[does not affect a conclusion] Small samples and concentration in one rat.** The pre-surge distal Robot group is 5 cells, all from HAB20 (cell 33). The KS choice has almost no power at that size.

**Checks that passed.** On synthetic input, `three_types` (Dunn) agreed with scikit-posthocs and `repeated` (ANOVA) with statsmodels. The windows in `classify_ba` and the lag limits behaved as specified. Most deposited Z-scores equal `ba_z`, which supports its SD convention. I found no invented values and no misreading of the paper in the claims file that changes an outcome.

## C. What I could not check

- **README text.** It is cited for the fill colours, units and sheet meanings but never printed. Printing it would settle these.
- **Column headers of the place cell and stimulation tables.** Cell 54 shows only the first four. The full lists would confirm that no theta, stimulation-rate or responsiveness columns exist (figs2-2d, fig4e, fig4j, figs4-1gh).
- **Meaning of the blank Peak Z-scores.** A selection using `z_background`, plus a listing of the blank pairs, would show how far each Figure 1 and Figure 2 outcome depends on them.
- **Peak Position against computed lag.** A count of disagreements per epoch would close B8.
- **The 25 cm rule.** Type counts and Figure 2D tests with a cut-off of 18 pixels would test the 3 cm pixel inference.
- **Duplicates.** `correlograms` drops repeated pair names without reporting how many or whether the copies agree.
- **Upstream steps.** Shift correction, spike sorting, map making (O1 to O3) and the pyramidal clustering (O7) cannot be checked from this deposit.
