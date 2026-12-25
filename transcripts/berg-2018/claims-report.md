I wrote `claims/berg-2018.yaml` with 35 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the eLife full text as served by Europe PMC (PMC6110611): main text, legends, Tables 1 to 4, Methods, Appendix 1 and the legend of Figure 2-figure supplement 1.
- No PDF was supplied, so I did not see the figures. No claim uses a number printed only inside a figure.

**Counts**

| Item | Claims |
|---|---|
| Quotes | 33 (the 2 Table 2 claims carry `inferred` notes) |
| Statistics | 2 (Kolmogorov-Smirnov tests) |
| Expected values | 17 |
| Criteria | 35 |
| Data `dataset` | 26 (6 of them are theory or simulation, using no recorded data) |
| Data `with_inputs` | 5 |
| Data `elsewhere` | 4 |

The schema has no field for Bayes factors without a p-value. They are in the statements and criteria, and one is also an expected value.

**Missing or not read**
- **Code:** the paper's Matlab code is only in the same Dryad zip as the data, so I did not open it. It may settle several of the open details below.
- **E8 and E9 (Emrich et al. 2017):** the paper says its deposit holds E1 to E7 only and names no archive for these two. Nine claims are affected or involve other outside data; one of them rests on the four excluded benchmark data sets, which also have no location given.
- **Sims (2015) cost function:** it is cited but not printed.

**Details left open, with the readings named**
- **Orientation errors (E4, E7):** doubled onto the full circle, unless the data or code show them already scaled. The cost is taken on the doubled or the original error, which affects only lambda.
- **Fitting:** the grid, the bounds and the "central value" of each bin are not given. I named standard choices, which should not change outcomes.
- **"Accounts well" (Figures 3B, 4A):** s.e.m. ranges overlap at every point, or the fitted means follow the trend. The kurtosis formula has two versions.
- **Best and worst fits (Figure 3A):** R2 from residuals or as a squared correlation, with several bin counts.
- **"Closely match" (Figure 3C):** one dot per subject and set size, or one per subject.
- **Resource per item (Figure 3D):** from the rational or the non-parametric fit.
- **Cross-validation:** the five folds are summed or averaged.
- **Mean N_peak (3.52):** all 67 subjects or the 40 in the preceding tests, from the non-parametric or the rational fit.
- **p0:** from the formula's derivative at 0, or the smallest probability that gets any resource.
- **Uniformity tests:** pooled or separate per probability; I took separate, following Figure 4C.
- **Joint optimum of tau:** at each subject's fitted parameters or at the Table 2 averages.
- **Change detection simulation:** how reward enters, the distribution of change sizes and the set sizes are not given. I named one reading for each.

**For the second reader to check**
- The paper calls tau a "shape parameter" but says larger tau means more variability. I read it as a scale parameter, the only reading that fits that description.
- The printed change detection rule repeats one concentration term. I treated this as a misprint.
- Some pass thresholds are not the paper's, and the criteria say so where they apply. Examples are BF above 10 for "strong evidence" and 10% where the paper gives no number.
