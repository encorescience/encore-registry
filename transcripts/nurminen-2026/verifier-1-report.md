# Verifier report, round 1: Nurminen et al. 2026 (doi:10.7554/elife.86334)

**Basis.** The claims file has 53 claims, and both notebooks test all of them (38 and 15). My outcomes: 25 reproduced, 22 partially_reproduced, 6 not_reproduced, 0 blocked.
- `docs/protocol.md` was not among my materials. I used the claims file's own reading rules (header, "How outcomes are read") and each criterion.
- Where random seeds disagree, I took the `main` column (each claim's assigned seed) and marked the claim **fragile**.
- FF is Fano-factor and SV is shared variance. "Code windows" means the authors' effective 0 to 400 ms windows.

## A. Outcomes

### `fano_factor.ipynb`

| Claim | Outcome | Reason |
|---|---|---|
| fig1-example-units | reproduced | All three units agree at 50-350 ms (cell 11). The IG dip at 2xRF is only 1.17 to 1.15, against an SD of 0.16. The `code` column gives partial. |
| fig2a-fano-falls-to-rf | partially_reproduced | SG and G follow at every step. IG FF rises from 1.253 to 1.278 between 0.25 and 0.5 RF, though its ends hold (cell 12). |
| fig2a-surround-suppression | reproduced | The rate falls in all layers and SG is strongest under both readings (index 0.77, against 0.47 in G and 0.45 in IG). |
| fig2b-sg-fano-rises-beyond-rf | partially_reproduced | 4xRF, 8xRF and 26° are significant. 2xRF is not (p = 0.17; paper 0.015). |
| fig2b-ig-minimum-at-2rf | reproduced, fragile | Lowest at 2xRF with p = 0.026, and the larger sizes are n.s. Two of the four other fit seeds lose significance (p = 0.067 and 0.069). |
| fig2b-g-no-surround-effect | reproduced, fragile | All p ≥ 0.066. One seed gives 0.048 for 2xRF against 26°, and the `whole` and `slope` variants fail. |
| fig2c-rf-stimulus-quenches | reproduced | Medians are -39.2, -30.8 and -15.9%, all significant and within tolerance. |
| fig2c-sg-quenched-more-than-ig | reproduced | SG against IG p = 0.029; the other pairs have p > 0.3. |
| fig2d-near-surround-lowers-ig | reproduced, fragile | IG -7.1%, p = 0.011; SG and G n.s. Among the other seeds, one gives partial and one gives not reproduced. |
| fig2e-per-neuron-surround | partially_reproduced (assumption: M5 b) | Under (b), IG holds but G is also significant (p = 0.026). Reading (a) gives reproduced only because SG has p = 0.0503. |
| fig2f-far-surround-raises-sg | reproduced, fragile | 20.5%, p = 0.044. One seed gives p = 0.10. |
| fig2f-far-surround-g-ig-unchanged | partially_reproduced | G is n.s. IG is significant (p = 0.017), and in 9 of 10 seeds. |
| fig2def-units-vary-in-every-layer | reproduced | Every class is filled in every layer, and SG has the largest share of increases (0.48, 0.40, 0.14). |
| fig2g-size-at-lowest-fano | reproduced | 1.41, 1.54 and 2.89 are inside the intervals, with SG smallest, under both RF readings. |
| fig2h-size-at-highest-fano | reproduced | 7.02, 4.57 and 1.43 are inside the intervals, with IG smallest. |
| figs2-1-increase-in-all-penetrations | reproduced | All five penetrations have MUs above 1, and SG has the highest share (0.90). |
| fig2i-near-surround-no-correlation | reproduced | All p ≥ 0.18. |
| fig2j-per-neuron-surround-correlation | not_reproduced | SG r = 0.28 (p = 0.12) and 0.30 (p = 0.098) under the two M5 readings. No seed or variant reaches 0.05. |
| fig2k-far-surround-correlation | partially_reproduced | The significance pattern holds, but IG r = 0.36 misses 0.50 ± 0.05. |
| suppression-stronger-in-facilitated-units | partially_reproduced | ANOVA p = 0.0002 and the increase group is highest. The count of increases (26 against 21) and the unchanged mean miss. |
| fano-increases-larger-than-decreases | partially_reproduced | Reading (a): order and test hold (p = 0.0009), but the SG and G increases (131 and 87%) miss. |
| figs2-2-mean-matched-small-against-rf | partially_reproduced | Lower at the RF in all layers; at most 1 of 6 means is within tolerance. See B1. |
| figs2-2-mean-matched-sg-increase | partially_reproduced | All three increases hold; 1 of 4 means is within tolerance. See B1. |
| figs2-2-mean-matched-g-ig-decrease | partially_reproduced | 5 of 6 comparisons agree. G at 4xRF is significant where the paper has p = 0.261. See B1. |
| su-fano-falls-to-rf-in-most-units | reproduced | Sample (b) with fitted FF gives 71.4 and 64.7%. IG is only 0.2 points inside its limit, and the other three combinations miss. |
| su-units-vary-in-every-layer | reproduced | Each class is present in SG and IG under both samples. |
| su-near-surround-lowers-fano | partially_reproduced | IG holds (p ≤ 0.002). SG has one-sided p = 0.089 and 0.116. |
| su-far-surround | reproduced (assumption: the 28 and 17 units) | On the paper's stated sample both parts hold. With all tuned units, IG keeps falling and the outcome is partial. |
| su-size-at-lowest-fano | reproduced | 2.03 and 2.80 (sample b), 2.85 and 2.83 (sample a), all within tolerance. |
| su-size-at-highest-fano | reproduced | SG 4.04 (p = 0.004), IG 1.00 (p = 0.60), shares 0.71 against 0.47. Partial with code windows. |
| fig3a-example-amplifiers | partially_reproduced | Units 100 and 103 are significant. Unit 29 is not (FF 1.00 to 1.40). |
| fig3b-small-stimulus-amplifies | partially_reproduced | One-sided, G only (p = 0.047); IG p = 0.32. Two-sided, neither holds. |
| fig3-proportion-of-amplifiers | not_reproduced | 51% of MUs have both effects (paper 67 ± 6.7). The code's version gives 68%. See B2. |
| fig3c-amplifying-size-below-rf | reproduced | 0.54, 0.28 and 0.43 with fitted RF and outliers kept. The other three combinations give partial. |
| fig3d-increases-smaller-than-decreases | partially_reproduced | The pattern holds under all four t-test forms. SG quenching of 3.32 misses 1.85. |
| fig3e-amplifiers-have-lower-baseline-fano | partially_reproduced | The pattern holds, but G quenchers (2.00) miss. One seed loses IG. |
| amplifiers-have-lower-baseline-rate | partially_reproduced, fragile | p = 0.042, but the rates are 16.4 and 22.6 Hz against 4.1 and 6.0. Two seeds give p > 0.05. |
| figs3-1-not-eye-movements | not_reproduced | 3 or 5 MUs amplify, not 12. In trial 9 all 18 MUs are below their mean (cell 56). See B7. |

### `shared_variance.ipynb`

| Claim | Outcome | Reason |
|---|---|---|
| fa-one-dimension-suffices | partially_reproduced | No significant decrease in SG or G. In IG only 72 of 114 steps rise. See B3. |
| fig4-example-shared-variance-small-against-half-degree | reproduced | All six means are within tolerance with one square-rooted 300 ms count. |
| fig4-example-far-surround | reproduced | 0.73, 0.15 and 0.15, with the directions as in the paper. |
| fig5ab-shared-variance-falls-to-rf | partially_reproduced (assumption: SV not normalized) | Mean SV in SG rises from 0.38 to 0.44 between 0.5 and 0.75 RF. Normalizing by the RF value gives reproduced. See B4. |
| fig5c-rf-stimulus-lowers-shared-variance | partially_reproduced | SG and G hold. IG has p = 0.098, and is significant in only one seed. |
| fig5d-near-surround-lowers-ig-shared-variance | reproduced | IG -24.3%, p = 0.0005; SG and G n.s. One seed and the `code` column give partial. |
| fig5e-per-neuron-surround-no-effect | not_reproduced, fragile | (a) IG p = 0.0006. (b) SG p = 0.045 in `main`, but the other four seeds give p of about 0.29 and partial. |
| fig5f-far-surround-lowers-ig-shared-variance | not_reproduced | -15.1%, p = 0.13. Only one seed is significant. |
| fig5f-far-surround-sg-g-unchanged | partially_reproduced, fragile | SG agrees. G is 50%, p = 0.025. Three other seeds give reproduced. |
| fig5g-size-at-lowest-shared-variance | reproduced | 1.64, 1.82 and 3.87 are inside the intervals, with IG largest. |
| fig5h-size-at-highest-shared-variance | reproduced | 4.94, 9.32 and 2.94 are inside the intervals, with IG smallest. |
| figs5-1-mean-matched-small-against-rf | partially_reproduced | All three tests hold (median p 0.023 to 0.040); two means miss. G rests on 2 MUs per size. |
| figs5-1-mean-matched-near-surround-no-effect | reproduced, fragile | All p ≥ 0.13. G has 4 MUs, and one seed and the `code` column make it significant. |
| figs5-1-mean-matched-far-surround-raises-sg-g | not_reproduced | At 26°, SG p = 0.074 and G p = 0.22 (7 and 3 MUs). The direction agrees with the paper. |
| figs5-1-mean-matched-far-surround-ig-no-effect | partially_reproduced | Both comparisons are n.s.; the RF mean of 0.17 misses 0.22 ± 0.04. |

**Blocked claims.** There are none. Dryad's API lists 35 files for version 427265, and the digests of all files in both notebooks match it. The API reports this as version number 8. I did not check the notebooks' statement that it is the only version listed.

## B. Problems

1. **[affects a conclusion] The mean-matched Fano-factor test almost always gives significance** (`match_fano`, `pooled_test`; `fano_factor` cells 33 to 37).
   - It treats repeated random matchings of the same units as the sample, so p reflects matching noise and not variation between units.
   - On synthetic data with no difference between conditions, 82 to 90% of comparisons came out at p < 0.05.
   - The method follows the paper's code and M11, so it is not an author error. The notebook should still say that "p < 0.05" is close to uninformative in the three figs2-2 claims. The disagreement for G at 4xRF is equally uninformative.

2. **[affects a conclusion] The amplifier classification has a high false-positive rate** (`baseline_effects`; `fano_factor` cell 51).
   - Each MU gets 18 or 19 uncorrected tests. The notebook's own control finds an "increase" in 83% of MUs with no stimulus, more than the 67% claimed.
   - My stationary synthetic data gave 62 to 82% across the methods, stimulus-only and code versions.
   - The control uses two windows per half where the real test uses four, so it is not an exact match. My simulation with four windows agrees with it.
   - Claims fig3-proportion, fig3c, fig3d, fig3e and the baseline-rate claim all rest on this grouping.

3. **[affects a conclusion] Cross-validation folds differ between dimensionalities** (`cross_validate`, `seed + 1000 * len(jobs)`).
   - Each number of factors gets its own random folds, which adds noise to exactly the steps the criterion judges.
   - The public toolbox copy named in M10 resets its random state before splitting (`rand('state', 0)`), so its folds are the same for every dimensionality. The notebook does not state this difference.
   - On synthetic one-factor data, shared folds raised the share of rising steps from 71 to 88%, and diameters rising throughout from 1 of 12 to 5 of 12.
   - "Partially" probably stands, because the criterion needs every step to rise, but the "0 of 19" count is not reliable.

4. **[affects a conclusion] Figure 5A has two readings with different outcomes** (`shared_variance` cell 9).
   - The legend describes mean SV against normalized diameter, which gives partial. The code divides each MU by its RF value first (`Figure5A-RFnormed.py`), which gives reproduced.
   - The second reading is dominated by near-zero denominators: G is 173 at 0.25 RF in `main` and 304 in another seed.
   - The chosen reading must be stated as an assumption.

5. **[affects a conclusion] Many outcomes depend on the fit's random seed** (`fit_double`).
   - 1000 basin-hopping iterations do not settle on one curve. Outcomes change with the seed for fig2b-ig, fig2b-g, fig2d, fig2e (a), both fig2f claims, the baseline-rate claim, and fig5c, 5d, 5e and both 5f claims.
   - The cost at each seed is stored in the tables but never compared, so it is unknown which seed fits best.

6. **[affects a conclusion] The Methods' window is not the one the paper used** (`fano_factor` cells 7 to 9).
   - The notebook shows the authors' numbers come from spikes at 0 to 400 ms, not 50 to 450 ms. Following the Methods is right under M2, and the difference is disclosed.
   - With code windows these become reproduced: fig2e (b), fig2f-g-ig, fig2k, suppression-stronger, fano-increases, fig3-proportion, fig3e, fig5c and fig5f-sg-g. These become partial: fig2f-sg, su-far-surround, su-size-at-highest and fig5d. The mean-matched near-surround SV claim becomes not reproduced.
   - The conclusions should say this for each claim.

7. **[affects a conclusion] The eye-movement check does not measure what the claim is about** (`low_trials`, `fano_factor` cell 56).
   - "Every MU below its own mean" is expected in some trials when units share variability, and the paper reports such sharing. In trial 9 the raster shows reduced firing with a gap in SG, not silence at all depths.
   - The count is the claims file's own rendering, so the second half of the claim is weakly tested. The first half fails under both readings regardless.
   - "Without trial 4: [8, 27]" prints positions after removal. The original trials are 9 and 28.

8. **[does not affect a conclusion] The one-sided median bootstrap is too lenient** (`median_test`). At a nominal 5% it rejected 12.6% of the time with n = 31 and a fixed side. With n = 15 and the side taken from the data, it rejected 26%. It is the paper's test (M6), but p-values of 0.02 to 0.05 deserve caution, most of all in G.

9. **[does not affect a conclusion] An unchecked statement about the rate fits** (`fit_rate`). The docstring says only two units fail to converge within 3000 evaluations, where the code allows 100000. The fallback lists name four units across tables (92, 105, 106, 107), and no output compares the two limits. M4 also says failed fits are left out. The notebooks keep them through the code's fallback and list them.

10. **[does not affect a conclusion] Variants are missing for some claims.** The `whole`, `50-350` and `slope` variants of M2 are not run for fig2a, the M9 claims, mean matching, single units or Figure 3. The 3-spike single-unit rule of M1 gives 51 units but no results. The 2-spike rule used instead returns the paper's 60 units exactly, so that choice is well supported.

11. **[does not affect a conclusion] Zero p-values are printed as "0e+00"** (`fmt`). With 9999 resamples they should read p < 0.0001.

12. **[does not affect a conclusion] Claims file.** I found no misreading of the paper that changes an outcome. Two criteria are looser than they look: fig5ab does not say whether SV is normalized (B4), and fig3a requires significance although the paper only says values were "higher".

**Checks that passed**
- Selection returns 82 MUs (31, 15, 36), and stimulus onset is verified against the responses.
- Results come from the loaded rasters. The authors' tables are used only for comparison.
- The analytic gradient, FF on Poisson counts and factor-analysis recovery are correct on synthetic input.
- Training and test trials are separate in the cross-validation.
- The per-diameter baseline in cell 50 matches `Figure3B.py`.

## C. What I could not check

1. **Protocol rules on seeds and open readings**, since `docs/protocol.md` was not supplied. This matters most for fig5e, fig5f-sg-g and the claims marked fragile.
2. **Which fit seed is best.** Printing the cost per unit and seed, and outcomes from the lowest-cost fit of each unit, would settle B5.
3. **The fa-one-dimension curves with shared folds.** The IG error table per diameter, rerun with the same folds for every dimensionality, would settle B3.
4. **Whether the mean-matched FF differences exceed variation between units.** A bootstrap over MUs, printed beside the current p, would show this.
5. **A matched chance level for amplifiers.** A no-stimulus control with four windows on each side, by layer, would allow a direct comparison with 61, 67 and 72%.
6. **The 3000-evaluation limit.** The fitted RF of units 92, 105, 106 and 107 at both limits would check the docstring.
7. **The paper's figures, and the closed library `data_analysislib`.** The outlier rule and mean matching can be judged only from the text and from how the scripts call them.
8. **The notebooks were not re-run**, as instructed, so their outputs are taken as executed.
