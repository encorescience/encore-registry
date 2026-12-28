Round 2 is recorded for herman-2020-01, and no outcome changed. The verifier agreed with all 25 outcomes and I proposed no changes, so no third round is needed. The entry ran cleanly in 752 s with 0 check errors, and the conclusions match the new numbers.

**Added**
- **Classifier sample sizes:** the deposited classifier rates are exact fractions, so I recovered how many vectors lie behind each one. For two sessions they give exactly the counts the paper prints (897/1515, 913/2643, 1167/2015, 1085/3086).
- **Behavior labels (critical finding 1):** trials per session behind the classifier outputs follow the behavior file's totals only if its before/during labels are swapped. This supports the assumed reading. The verifier agreed with the critical rating, and I kept it.
- **`fig6-opposite-side-classifier`:** this null result depends on treating each rate as one trial.
  - **With the real sizes:** one interaction reaches p = 0.0023, and the claim would fail its criterion. If the errors are scaled for overdispersion, nothing is significant.
  - **Why I kept the outcome:** the paper's own statistics are of the size that one trial per rate gives. The notebook, record and README now say that the outcome depends on this.
- **Pair counts:** the paper's counts are about twice the deposited pairs, as if each pair were counted once per cue side. New finding 13 asks the authors about this and about two counts that look exchanged in a figure legend. As printed, three of the eight per-monkey counts match, and two more match once that exchange is undone. The verifier's count of four differs because it includes one that needs the exchange.

**Corrected**
- All seven wrong or overstated sentences and all four incomplete statements the verifier listed are fixed.
- The caveat about mirrored opposite-side neurons is now also in the two claims that lacked it.
- The record now says that round 1's cell numbers refer to the older notebook.

**Not done**
- **No question for a reader:** the verifier found no misreading of the paper that changes an outcome, and the paper does not say how pairs were counted.
- **Still unexplained:** the same-side correlation widths are 4 to 5% below the paper's, and its skewness intervals are narrower than ours. I also could not find the exact classifier regression the paper used, although I tried several variants outside the notebook.

Nothing was committed. `git status` also lists untracked items I did not create, such as `.bashrc`, `.mcp.json` and `scripts`. Most look like sandbox placeholders, so the workflow should commit only the files under `attempts/` and `entries/herman-2020/`. The modified files under `tools/` were already changed before this run.
