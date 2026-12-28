**Verifier report: gardner-2022, round 3.** The claims file has 28 claims and the attempt record has 28 outcomes. One outcome carries a `proposed` change, the only one checked here: fig2d-deviance-torus-over-space, from blocked (`too_large`) to not reproduced. "dec" means `reproduce_gardner_2022_decoding.ipynb`.

| Claim | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| fig2d-deviance-torus-over-space | not_reproduced | Yes, with qualifications | — | See below. |

**Reason (fig2d)**

- **The numbers come from the data.** dec cell 27 fits each cell's GLM on that cell's 10 ms counts. Two covariates are used:
  - toroidal bins decoded with the other environment's parametrization, without the cell itself, plus noise of 1.5 cm over the grid spacing (as in fig2c, dec cell 24);
  - 15 × 15 spatial bins.
  
  The printed results match the record and the proposal:
  - **Contiguous folds:** OF 5 of 5 testable modules (P = 6.6e-12 to 0.00059); WW 4 of 5, with Q2 failing (W = 859, P = 0.58).
  - **Interleaved folds:** OF 4 of 5 (Q2 P = 0.062); WW 3 of 5 (R1 P = 0.33, Q2 P = 0.99).
  - **S1 variant:** P = 0.067 and 0.98.
- **The method follows the criterion and the Methods** (`gardner.py` 745–796):
  - Poisson negative log-likelihood summed over samples, with a penalty of γ times the sum of squared differences between neighbouring bins.
  - Fitted from zero with L-BFGS-B, gtol 1e-5.
  - Three-fold cross-validation, with the null model as the training mean, the saturated model μ = k, and DE = (ll_p − ll_0)/(ll_s − ll_0).
  - γ chosen from {1, √10, 10, √1000} by the summed likelihood over the module.
  - One-sided Wilcoxon test, with a module counted at P < 0.05.
  
  Using sufficient statistics for one-hot bins is exact. Leaving out the gradient-descent steps does not change the optimum, because the cost is convex. One check against the paper: the chosen γ values are all 1 or √10, as the Methods report.
- **The choices were not made to reach the result.**
  - Both fold readings are run, as the criterion says, and the more favourable one (contiguous) is the one reported first.
  - The noise uses only the claim's seed. Q2's WW P of 0.58 (49% of cells higher on the torus) is too far from 0.05 for the noise draw to matter.
  - The wrapped toroidal neighbours are declared as an assumption and apply to both fold readings.
- **The criterion is applied as written.** Reproduced needs the counts to match reading (a) or (b), with S1 the module failing in WW. That requires all five non-S1 modules to pass in WW.
  - Q2 fails in WW under both fold readings, so neither reading matches.
  - S1's missing WW data does not affect this.
  - The criterion has no partial outcome, so not reproduced follows.
- **Qualification 1: Q2's WW failure probably comes from this attempt, not from the data.**
  - Q2 in WW is decoded with Q2's OF parametrization. That parametrization is degenerate: axes at 55.9° and 56.7°, rhombus angle 0.8° (dec cell 6).
  - Q2's third H1 bar is close to its second (ratio 1.16, dec cell 10), and another pair of bars gives a hexagonal rhombus. This is the alignment issue from round 2.
  - The other direction is consistent with this explanation: Q2 in OF, decoded with the non-degenerate WW parametrization, passes (P = 0.00059).
  - The alternative pair was not used for decoding here. The outcome stands under the criterion, as for fig2f and fig2g, but the proposal's reason and the notes should name this as the likely cause.
- **Qualification 2: a runtime discrepancy.** dec cell 27 prints "run in 2.6 min". The record's notes, the proposal's response and dec cell 28 all say 3.6 minutes.
- **Qualification 3: an undeclared choice.** The samples are only the 10 ms bins in which some cell of the module spiked (dec cell 26). This is not listed as a deviation. It applies equally to both covariates, so it is unlikely to change the comparison, but it should be stated.
- **Earlier disagreement.** In rounds 1 and 2 I disagreed with the `too_large` block. That disagreement is now resolved, because the analysis has been run.
