There was one question, and the claims file changed.

**`fig4e-dark-active-enriched`: changed.** The author asked whether predictable units should be compared with all V1 units or only with those that entered the ripple model.

- **Finding:** The criterion used only the units that entered the ripple model. The paper does not state that restriction, and the Methods, Results and Figure 4 legend name no comparison group for this test.
- **Code:** At the commit named in the claims file, the test for Figure 4E uses every V1 unit with a finite dark rate. Units without a ripple-model result count as not predictable. The protocol follows the code where the Methods leave a choice open, and `fig4f-predictable-more-path-invariant` already does so for the same gap.
- **Criterion:** All V1 units with a finite dark rate now decide the outcome. The comparison within the ripple-model units is a named variant, to be reported beside it.
- **Statement:** It no longer says "over the neurons that are not predictable", which the paper does not say. It now follows the Results: "strongly enriched for dark-active neurons".
- **Unchanged:** The quote, source, expected fraction, p bound and outcome rule are as they were.

**The change was made with the results known.** The question gave p = 0.28 within the ripple-model units and p = 1e-5 with all units, so by the question's figures the claim moves from not reproduced to reproduced. The decision rests on the code and the protocol, not on those values. The answer says this, and asks the attempt to state that the outcome depends on counting untested units and to show the 0.28.

`python tools/claims_check.py` passes with 29 claims, 29 quotes and 0 problems. The question is marked answered 2026-12-25. I edited only the claims and questions files, did not look at the dataset or the notebooks, and committed nothing.
