**Verifier report, round 3: jernigan-2026-02 on DANDI:000578 v0.261027.1550**

The attempt record has 45 outcomes for the 45 claims in the claims file. One outcome carries a `proposed` entry, and I reviewed only that one. I worked from the code, the printed outputs and the figure. I did not re-run the notebook or open any NWB data.

| Claim | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| fig4d-scramble-si-declines | reproduced (recorded: partially reproduced) | **Agree** | none | Both parts of the criterion hold in cell 78. Scramble SI is below both other categories with p < 0.05 in every population model. The scramble smooth falls below both in the first bin after its 60 ms peak and stays there to 540 ms. |

This change follows my own round-2 view, so my agreement is not independent of the suggestion. I re-checked it against the criterion and the new outputs.

## Checks

**1. The numbers derive from the data (cell 78).**
- SI is computed from the binned spike counts of the 33 set 1 wasp cells, in 27 bins of 40 ms, under the reading S(a). No results are hard-coded.
- I recounted the bins from the printed tables. Scramble is below both in 12 of the 25 later bins in the 6 df fit and in 16 of 25 in the observed means. For the observed means, the 660 ms bin is a tie at the printed rounding, so I relied on the printed bin list there.

**2. The criterion is applied as written.**

| Test (cell 78) | Scramble minus front wasp | Scramble minus silhouette |
|---|---|---|
| Additive model, pooled | -0.389, p = 5.9e-28 | -0.203, p = 9.8e-9 |
| Additive model, cell as random intercept | -0.393, p = 6.6e-32 | -0.202, p = 2.1e-9 |
| Spline per category, pooled | -0.369, p = 9.4e-27 | -0.181, p = 1.8e-7 |
| Spline per category, cell as random intercept | -0.373, p = 5.2e-30 | -0.179, p = 5.5e-8 |
| Each cell's mean as the unit | -0.423, p = 5e-10, lower in 32 of 33 | -0.237, p = 6.5e-5, lower in 28 of 33 |

- The spline-per-category model is the closest to the criterion's GAM.
- The pooled p-values treat bins from one cell as independent. The last row avoids that and still passes.
- The criterion says the smooth "falls below both after its first peak bin". It does not say "in every later bin". The paper says SI "quickly dropped lower … particularly after the initial onset response", which describes an early drop.

**3. The choice was not made to reach the result.**
- The proposal came after the results were known, but it moves the grading towards the criterion's text. The record and cell 79 both disclose this.
- The result does not depend on the spline. With 4 to 16 df, with the penalised spline and in the observed means, scramble falls below both in the bin after its peak. It stays there to at least 500 ms.
- It does not depend on the doubtful links. With 30 or 31 cells, the differences are 0.38 and 0.18 to 0.19, and the unbroken run is 100 to 460 ms (cell 124).

## What should be stated with the new outcome

None of these changes my agreement.

1. **The later reversal against silhouettes.** From 580 ms on, the fitted scramble SI is *above* the silhouette SI in 12 of 13 bins. In the observed means it is above in 9 of 13. The notes say only that scramble is not below both in every later bin. The result should say that the drop below silhouettes is confined to about 100 to 540 ms.
2. **The per-cell result disagrees with the paper.** Only 4 of 33 cells agree after Benjamini-Hochberg correction. The Methods say the patterns "remain significant for both individual unit analyses and population analyses". The criterion only asks for this count to be reported, so it does not affect the outcome. The proposed reason omits it, and the final notes should name it as a difference from the paper.
3. **The reading of the criterion.** "Falls below both after its first peak bin" could also be read as below both in all later bins, which would give partially reproduced. I think the first reading is the natural one, but the notes should say which was used.
4. **The model substitution.** The outcome rests on regression splines in place of mgcv, as the deviations say. The penalised spline is a cubic B-spline with a difference penalty. mgcv's default is a thin-plate spline, so "mgcv's default settings" (cell 77) and "mgcv's default kind" (cell 79 and the notes) should read "similar to mgcv's default".
5. **Dropped bins.** 374 of 2673 SI values were undefined and dropped, and no output splits them by category. They occur when a unit is silent to both the target and the comparison categories, so they are not random. The split should be printed.

If the change is accepted, cell 79, the Summary (cell 130), the README row and the record's notes all need updating, as each still says partially reproduced.

## Claims file

I found no misreading of the paper in the criterion's two graded parts. There is one gap: the statement and the graded criterion leave out the paper's claim that the pattern is significant in individual cells. The criterion reports that count without judging it. I report this and have not corrected it.
