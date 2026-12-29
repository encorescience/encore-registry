**Checker:** `claims/calderon-juarez-2023.yaml: 21 claims, 20 quotes, 32 statistical values, 0 problems`

The file is ready for an attempt (`ready: true`). Every quote, source, p-value and expected value agrees with the paper, and I changed no statement or id. The main findings each have a claim, and no claim comes from outside the paper.

**Changes, all to criteria unless noted**
- **Header, `fig4-lam-higher-older`:** The toolbox's online page gives a false-neighbour criterion of 15, as the file said. Its PDF manual from June 2022, nearer in time to the paper, gives 10, so 10 is now a second reading.
- **`fig4-lam-higher-older`:**
  - The direction of vertical lines was credited to equation 1, which does not give it. It is now marked as an assumption.
  - The longest delay searched, and what to do when the mutual information has no minimum, are now named as open.
- **`table1-bmi`:** It now tests that the 18-29 group has the lowest mean, as the statement says.
- **`table2-age-main-effect`:** "Power" is now "mean power", as in the Methods, with its two possible meanings.
- **`fig2-surrogate-similarity`:** Notes that the legend names PWIAAFT where the Methods say GWR.
- **`fig5-more-nonlinear-females`:** Added the missing `depends_on`.
- **`fig5-fewer-nonlinear-older`:**
  - The threshold rho = 0.01 is never defined in the paper, and is now listed as open.
  - Notes that the Abstract gives p < 0.01 and the legend p < 0.001, and that the code link also points to PWIAAFT.
  - The false-neighbour reading carries over to the surrogate test.
- **`fig6-lower-bmi-nonlinear`:** Leaving out subjects without a BMI is marked as an assumption.
- **`fig7-det-age`:** The reference age group is marked as not stated in the paper.
- **`fig7-female-sex`:** Says how the Conclusion's "regardless of the age group" is read.
- **`fig7-lam-age`:** The same reading of the ambiguous 40-49 sentence now decides here and in `fig7-lam-bmi-hr`. Before, they disagreed.

**Still open**
- **Figures 1 to 7 were not read.** No images were supplied, and the publisher's site and Europe PMC returned errors. The marked pairs, percentages and odds ratios shown only there are missing from the file.
- **Surrogate test:** The paper does not give its direction, the meaning of rho, the wavelet filter, the decomposition levels or the convergence rule. The Figure 5 to 7 claims rest on these choices.
- **The sentence on the 40-49 group, BMI and HR with LAM** has two readings, which Figure 7 would settle.
- **DET and LAM with age:** The Discussion reports that both fall, while the Results report larger LAM in older groups. The file follows the Results.
