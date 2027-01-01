There was one question, it is answered, and the claims file changed.

**`fig2b-group-tests-not-significant`** (also covers `fig2a-no-drug-difference-by-group` and `fig2b-crossover-means`)
- **Question:** does shared method M4, in the claims file's opening comment, wrongly fix high Ospan as a score of 68 or more?
- **Answer:** yes. The paper prints only "Mdn = 68; high span N = 13, low span N = 12" and never says on which side a score of 68 falls.
- **Why the old wording was too strong:** it holds only if 68 is the median of the final 25 people. If 68 is the median of all 27, before the two low outliers were left out, high has to be above 68 to give 13 and 12. The paper does not say which median it is.
- **Change:** M4 now lets the printed sizes decide. High is 68 or more, or above 68, whichever gives 13 high and 12 low. The other split is shown as a variant and does not decide.
- **Unchanged:** the statements, quotes, expected values and criteria of the three claims, which use M4 by reference.

The question told me how each split would change the outcomes. The amendment rests on the paper's printed sizes, not on those outcomes, and the answer says so.

**Quote check:** `tools/claims_check.py` found no quote problems. It exits non-zero because it could not find two confidence interval bounds, -.243 (`fig3ab-correlations-differ`) and -.382 (`fig5ab-correlations-differ`). The file's earlier check had already confirmed both by reading, and this edit did not touch them. I saw -.243 in the paper text, but did not re-read the passage with -.382.

Only `claims/broadway-2018.yaml` and `questions/broadway-2018.yaml` were edited, and nothing was committed.
