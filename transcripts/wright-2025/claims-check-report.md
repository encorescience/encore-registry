`claims/wright-2025.yaml` is ready for an attempt, and I recorded the check with `ready: true`. No statement, statistic, expected value or claim id needed changing.

**Checker (after my edits):** `claims/wright-2025.yaml: 34 claims, 34 quotes, 85 statistical values, 0 problems`

I compared the recorded statistics with Tables 1 to 5 and checked the figure-based statements against images of Figures 1 to 6. I also repeated the file's arithmetic on a sample of rows, and it holds.

**Changes, by claim**
- **Header, data:** added the number of females and males per genotype and protocol, which the treatment by sex tests need.
- **Header C:** the Methods say baseline ran seven days, but Figure 1A and the Results show one p45 session. The p45 session stays as baseline, and a mean over any further baseline days is now a variant.
- **Header R:** average coverage over all cortical layers corrected from "4 to 5%" to "3.5 to 5%", read by eye.
- **`table1-startle-genotype-age-interaction`:** the change in the 5XFAD mean must now be reported, because the paper says the increase was absent in those mice.
- **`fig1b-saline-startle-decline`:** removed a "1 SE" allowance that is not in the paper. The reading now follows the pattern in Figure 1B.
- **`fig2d-chronic-larger-plaques-prnc`:** the source now names the Figure 2 legend, where the quote is.
- **`fig3c-acute-4ms-improves`:** added the missing citation for a rise in all four groups.
- **`acute-plaque-power-analysis`:** with the paper's own effect sizes, the readings give about 48 to 157 mice, and none is within tolerance of 62. The criterion now says a miss does not by itself count against the data.
- **`fig5bc-genotype-trend-acute-only`:** noted that the paper calls p = 0.22 a trend elsewhere, and that Figure 5B shows no genotype difference at 4 ms.
- **`fig6b-acute-actx-correlation`:** noted that each panel shows 13 points, while some printed p-values fit 12 mice.

**Still open (the paper does not settle these)**
- The method, power and alpha of the power analysis.
- The test behind "no effect on the strength of these correlations".
- The gap duration, test and p-value for the p120 genotype trend.
- The units of the Table 1 and Table 3 tests, which are inferred from the printed p-values and effect sizes.
- The number of chronic 5XFAD saline mice, printed as 8 in Figure 5A and 7 in Figures 1 and 2.

**Coverage:** every main finding has a claim, and all claims come from this paper. Two minor descriptions have none: sparse plaques in the superficial cortical layers, and the 5XFAD ketamine startle trajectory against WT. Both are noted under `checks`.

Nothing was committed or pushed.
