I label cells as notebook.cell, so 3.7 is notebook 3, cell 7. The claims file has 29 claims. The notebooks test all 29 and treat none as blocked. My outcomes are 23 reproduced and 6 partially reproduced.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| recorded-neurons | reproduced | 1.17: V1 total 1262, mean 315.5, SD 156.4; CA1 total 429, mean 107.25, SD 50.5. The SDs match only in the sample form (population form 135.4 and 43.7). |
| figs1b-dark-active-fraction | reproduced | 1.19: 0.734 above and 0.266 below 0.5 Hz. |
| fig1b-visual-example | reproduced | 1.21: the outer-arm peak is higher where B is shown on all four paths (78 to 92 against 17 to 20 Hz). Dark rate is 0.106 Hz. |
| figs1c-tuning-stability | reproduced | 1.23: reading (a) gives V1 0.583 and CA1 0.679, both in tolerance. Readings (b) and (d) match neither region, and (c) matches CA1 only. |
| fig1c-path-invariant-examples | reproduced | 1.25: best same-turn overlap 0.631 against at most 0.527 (L14 34), and 0.736 against at most 0.371 (L15 473). |
| fig1d-same-turn-sequences | reproduced | 1.27: 800 units, and the criterion is met pooled and averaged over rats. Taken alone, L12, L14 and L19 fail it. |
| fig1e-beyond-motor | reproduced | 2.5: claim seed 0.983 positive, median 0.0766. Seed +4000 gives a median of 0.0715, just under the 0.072 bound. |
| fig1f-beyond-allocentric-place | reproduced | 1.30: 0.927 positive, median 0.0503, n 800. All five seeds are in tolerance. |
| fig1f-beyond-distance | reproduced | 1.32: 0.948 positive, median 0.0325. All five seeds are in tolerance. L19 is weak (0.696, 0.003). |
| fig1g-cross-path-decoding | reproduced | 1.34: medians 0.052, 0.223 and 0.119 (uniform-guess chance 0.293). All p are 1e-5 except L19 against same type, 0.0091 to 0.0099, which only just clears 1e-2. |
| fig2a-gain-examples | reproduced | 1.37: 7 of 8 cells have higher overlap at zero shift (5 needed). |
| fig2b-tuning-location-preserved | reproduced | 1.39: peak at zero shift, median 0.460, quartiles 0.329 and 0.651. |
| fig2c-pii-correlated | reproduced | 1.41: slope 0.686, R² 0.368, n 764. |
| fig2c-pii-lower-in-light | reproduced | 1.43: 88% below unity, medians 0.651 dark and 0.402 light. The variant with the turn direction chosen in light still gives 78%. |
| figs4a-cross-path-worse-in-light | partially_reproduced | 1.45: error is higher in light in every rat, but with the dark-selected units L19 has p 0.0055 to 0.0058, not below 1e-4. |
| figs4a-place-decoding-better-in-light | reproduced | 1.47: lower in light in all rats, p 1e-5, all seeds. L19 decoding in the dark nearly fails (median error 0.87 to 1.0 path lengths). |
| figs4b-dimensionality-higher-in-light | reproduced | 1.49: higher in light in 4 of 4 rats under all seeds. L19's margin is small (12.02 against 11.43). |
| figs5b-motor-similar | reproduced | 1.51: the five medians are 0.76 to 0.99, and angular acceleration is 0.484. This shows similar profile shape, not similar magnitude (B8). |
| fig3c-multiplicative-vs-independent | partially_reproduced | 3.7: the positive fraction is in tolerance (0.742). The median (0.082) is outside 0.063 to 0.077 under all five seeds (0.061 to 0.112). |
| fig3c-multiplicative-vs-additive | partially_reproduced | 3.10: fraction 0.919 is in tolerance. Median 1.212 is outside 0.81 to 0.99, and only seed +3000 (0.823) falls inside. |
| figs6ab-consistent-across-animals | partially_reproduced | 3.12: 31 of 32 combinations exceed one half. L19 R>C against independent is exactly 0.500 (0.481 at seed +3000). Every rat passes after averaging over paths. |
| figs6c-three-way | partially_reproduced | 3.14: multiplicative wins most often under every reading. Only reading (c) matches the numbers, and only for the claim seed and +3000. See B4. |
| figs7ab-ripple-modulation | reproduced | 4.5: median index 0.400 (CA1) and −0.007 (V1); median absolute index 0.459 and 0.058. |
| fig4a-distinct-coactive-subsets | reproduced (criterion only) | 4.7: the stated rule is met, but it cannot fail. The notebook's split-half check finds no stable subsets. See B1. |
| fig4d-ca1-predicts-v1 | reproduced | 4.9: 0.544 of 992 units, 0.544 to 0.555 over seeds. See B3 on chance. |
| figs7c-vector-beats-mean | reproduced | 4.11: intercept 0.0292, p 1e-5. Predictable units only: 0.0709, p 1e-5. |
| fig4e-dark-active-enriched | reproduced | 4.13: 0.876 dark-active, coefficient 0.26, p 1e-5 with the deciding comparison group. The modelled-only variant gives p 0.20 to 0.38. See B2. |
| fig4e-dark-active-better-predicted | partially_reproduced | 4.15: positive coefficient, claim seed p 0.0172. Only seed +1000 (0.0093) is below 0.01. |
| fig4f-predictable-more-path-invariant | reproduced | 4.17: coefficient 0.206, p 9e-5 to 3.8e-4. The modelled-only variant gives p 0.045 to 0.12. See B2. |

## B. Problems

1. **[affects a conclusion] fig4a, 4.7, and the claims file's criterion.**
   - V1 units are grouped by their best CA1 partner and then tested for being highest with that partner. I ran the helper functions on fully independent synthetic spikes, and the criterion was met in 12 of 12 runs.
   - The non-circular check in 4.7 fails. The own group is not highest on held-out ripples, and group agreement is 0.341 against a chance of one third.
   - "Reproduced" here must not be read as evidence for distinct subsets.

2. **[affects a conclusion] fig4e-enriched and fig4f, 4.13 and 4.17.**
   - The result depends on counting 270 never-modelled V1 units as "not predictable". Those units are only 27% dark-active.
   - Among modelled units, dark-active fractions are 0.876 against 0.841 (p 0.28). For fig4f the variant p is 0.10 at the claim seed. The effect is therefore largely explained by the ripple-activity threshold.
   - 4.12 says the fig4e criterion was amended with the p-values of both groups known. The claims file's `checks` list does not record that amendment. Both facts belong beside the outcome.

3. **[affects a conclusion: interpretation of fig4d, not its number] `ripple_glm` and 4.9.**
   - 4.9 prints "fraction expected by chance: 0.05". The Methods' shuffle draws a new permutation in each fold. In my independent synthetic data it called about 10% of units significant (20 runs of 60 units). Permuting each response once for all folds gave about 4%.
   - With only a shared slow drift and no ripple-by-ripple coupling, it called 32 to 58% significant. The drift strength was my choice.
   - The implementation follows the paper. However, the 5% chance level is wrong, and slow co-fluctuation is not excluded as a source of the 55%.

4. **[affects a conclusion] figs6c, 3.14.** Reading (c) passes for the claim seed (0.562, 0.250, 0.188) but fails for three of five seeds, because the independent share drops below 0.243. By the claim seed alone the outcome is "reproduced". I chose partial because most seeds fail. The author should state which rule applies.

5. **[affects a conclusion] Gain with or without delta, 3.7, 3.10 and 3.12.**
   - The criterion follows the Methods (with delta), so my outcomes do too. The published fig. S6A percentages look closer to the no-delta variant. For L12 the paper has 69/59/66/65%, no delta gives 67/58/65/68%, and with delta gives 61/62/60/58%.
   - Without delta, all 32 combinations exceed one half at the claim seed, so figs6ab would be reproduced. 3.12 prints this but does not count it, and gives no other seeds.

6. **[affects a conclusion] Ridge selection, 3.4, 3.7 and 3.8.**
   - The fig3c medians depend on the independent model's ridge. Fixing it at 1e-3 or 1e-4 moves the median from 0.033 to 0.103 (independent) and from 0.52 to 1.68 (additive).
   - For L15 the notebook picks 1e-4 on a small margin (0.2891 against 0.2868), while the authors' file has 1e-3. L15 is also where the results diverge most (0.174 against 0.072).
   - The missed medians therefore reflect an unstable hyperparameter, not a clear contradiction.
   - The additive median is also set by the numerical floor: 77% of neurons reach it, and the rest have a median of 0.037.

7. **[affects a conclusion] figs4a-cross-path, 1.45.** The Methods say the dark-selected units are used in both epochs. The authors' deposited light decoding has unit counts equal to a light-rate selection (247, 332, 419, 104). With that selection all rats reach p of at most 3e-5. The partial outcome probably reflects a mismatch between the paper's Methods and its analysis.

8. **[does not affect a conclusion] figs5b, 1.51.** Correlating profiles ignores magnitude. Median movement speed differs between light and dark in L15 (46.5 against 36.3 cm/s) and L19 (27.8 against 19.9). "Similar" holds for shape only.

9. **[does not affect a conclusion] fig1e selection, `motor_comparison` and 2.5.** The Methods apply only the rate threshold to the outer training laps. The helper applies the odd-even correlation there too, giving n 833 where the panel has 796. The stricter count (n 784 to 790) is in tolerance under all five seeds. The Methods' exact combination was not run.

10. **[does not affect a conclusion] fig2b, 1.39.** The notebook finds 2,224 profiles from 745 neurons, against 2,212 from 766 in the paper. More profiles from fewer neurons is printed but not explained.

11. **[does not affect a conclusion] L19 dark epoch, 1.10.** The file describes it as "affected by 60 Hz noise when the animal is near the monitor". No analysis tests its effect, although L19 is the weakest rat in several dark or light-dark results. An L19-excluded summary would help.

12. **[does not affect a conclusion] `scored`, used in fig1g and figs4a.** Its docstring justifies the rule partly by matching the authors' deposited sample counts. For fig1g, the every-sample variant (1.34) gives the same result.

13. **[does not affect a conclusion] Claims file, fig2a.** It lists the first four cells as center-to-left with right-to-center. That agrees with the panel icons and the Methods' left-turn definition. The figure legend calls cells 1 to 4 the right-turn pair. The claims file does not mention this inconsistency in the paper.

**Checks that passed.** I found no hard-coded results and no leakage between training and test laps. On synthetic inputs:
- `bspline`, `SplineGLM`, `ridge_poisson` and `mixed_slope` agreed with scipy or statsmodels.
- `shift_overlap` recovered a known shift.
- The two label-permutation tests gave false-positive rates of 0.03 and 0.065 at 0.05.

**Archive.** The API lists 311 assets in version 0.260829.0404, including one large session file per rat (194 to 374 GB). Since no claim is blocked, no blocked claim needed checking.

## C. What I could not check

- **Protocol and archive notes.** `docs/protocol.md`, `docs/archives/` and `questions/lee-2026.yaml` are not in the directory. I could not check the seed rule, the rule for outcomes that differ between seeds, or the fig4e amendment.
- **Authors' code.** I did not open the repository, so statements that "the code settles it" are taken from the claims file.
- **Ripple detection.** Ripple times are the deposited ones, as 4.0 states. 4.3 prints the threshold and channel count but not the band, minimum duration or detector version. Printing those would allow a check against the Methods.
- **Drift in fig4d.** A null that keeps slow drift, such as circular shifts of the ripple order or shuffles within blocks, plus one permutation shared by all folds, would settle B3.
- **fig3c for L15.** A run with L15's independent ridge at 1e-3 and the other rats as chosen would show whether B6 accounts for the whole gap.
- **figs6ab.** The 32-combination count without delta for all five seeds is needed to judge B5.
- **fig1e.** A run with whole-epoch correlation and training-lap rate would test the n of 796.
