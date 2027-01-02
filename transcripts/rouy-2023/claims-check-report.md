The claims file is ready for an attempt (`ready: true`). I corrected several criteria, but no statement, quote, statistic, expected value or tolerance needed changing.

## Checker
`claims/rouy-2023.yaml: 29 claims, 29 quotes, 48 statistical values, 3 problems`

The three problems are text found only in the supplement PDF: the quotes for figs2 and figs3, and the bound -0.09 in figs1. I read the PDF and confirmed all three. With those passages typed into a text file, the checker reports 0 problems.

I also read the paper's code (commit 95875fb) and its images of Figures 2 to 4.

## Changes by claim
- **Opening comment:**
  - The file missed a script for the larger cohort's version of Table 1; it is now cited.
  - I added a third reading of the FDR family: the 0 to 500 ms window within each electrode. `correctness-electrodes` now refers to it.
  - It now says which trials the tertiles are cut from, and how amplitude is z-scored in model (4).
- **`table1-groups-matched`, `table1-depression-insight`, `excluded-onsets-more-in-ssd`:** Welch is now the test and Student a variant. The code uses Welch, and two of Table 1's printed p-values fit only Welch.
- **`fig2-no-blunted-ern`:** the code lists a correctness by group interaction at FCz and FC1 that the paper does not report. It is now shown but not judged.
- **`fig4-onset-effect`:** it now says the direction comes from Figure 4 and the code.
- **`fig4-early-interaction`:** I added a second reading of where the peak is sought, because Figure 4's arrow (about 160 ms) lies outside the code's range.
- **`figs1-confidence-history`:** the supplement's response time results are now shown but not judged.
- **`figs2` and `figs3` time-frequency claims:** both now exclude changes of mind of either kind, as the Methods say. The code's selection is the variant.

## Still open
- The text says voltage rises with movement onset time in the second cluster, but Figure 4 and the code show the opposite. The claims follow the figure and code.
- Figure 4's arrow does not match the 133 ms peak given in the text. The claim keeps the text's value.
- The Methods and code differ on what model (5) was fitted to for movement onset.
- Neither source gives the priors for confidence history or the trials behind the behavioural results. The criteria name the possible readings.
- The evidence ratios of the four fig4 claims are only in the quotes and criteria, because the schema requires a p-value or an interval.
- I did not check what the file says about the two datasets' archive descriptions.

Nothing was committed or pushed. A cleanup command was refused, so my temporary files, including a clone of the paper's code, may remain in `/tmp/claude-1001`, outside the repository.
