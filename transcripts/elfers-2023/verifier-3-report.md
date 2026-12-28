**Round 3 report.** The attempt record has one proposed change of outcome, on `fig3a-pressure-dependence`. I reviewed only that. Cell numbers are those of the current notebook (94 cells, 0 to 93).

| Claim | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| `fig3a-pressure-dependence` | not_reproduced (now partially_reproduced) | Yes | None | Cell 48, A1/B1: Dunn's adjusted p for 20 against 10 mmHg is 0.12. The criterion needs both comparisons with 10 mmHg below 0.05, for a partial result as well as a full one. One fails, so it gives not reproduced. |

## Checks

**Numbers derive from the data (cell 48)**
- The groups are built from the loaded recordings, and I found no typed-in results. The only constants are the paper's medians and tolerances, which match the claims file.
- I recomputed the 10 and 60 mmHg medians from the printed tissue values:

| Reading | 10 mmHg | 60 mmHg |
|---|---|---|
| B1 | 5.05 | 119.4 |
| B2 | 3.94 | 118.7 |
| B3 | 4.1 | 56.6 |

- All six agree with the table. The 20 mmHg values are not listed, so I could not recompute that median or the exact p-values.

**The choice was not made to reach the result**
- B1 is the general rule for how a tissue is counted (cell 21), not one made for this claim.
- It follows the paper: "n numbers are given as numbers of tissue preparations" (Methods). The claims file also notes this against B3.
- B1 gives the less favourable outcome here, and the B3 result is shown beside it.
- The result does not depend on B1 alone. Of the 12 combinations of amplitude and counting in cell 48, nine give not reproduced, including every B1 and B2 row and all of A2. One value per patient also gives it (p = 0.077).
- Only B3 with a form of A1 gives reproduced (three rows). It treats 5 and 3 distensions, of two tissues each, as independent.

**The criterion is applied as written**
- `by_criterion` in cell 48 matches the claims file: Kruskal-Wallis p < 0.05, both adjusted p < 0.05 with larger medians, then the three medians within tolerance.
- No combination in cell 48 gives "partially reproduced", so the present label has no support under any reading shown.
- Reading (b), all tissues tested at each pressure, is allowed by the criterion. The listing in cell 48 supports the statement that no tissue received 10 mmHg and also 20 or 60 mmHg.

## Limits to state with the outcome

1. **The test could hardly have passed.**
   - With 2, 245 and 2 tissues, I calculate a smallest possible adjusted p of about 0.047 for 20 against 10 mmHg. That needs the two 10 mmHg tissues to be the two lowest of all 249.
   - With one value per patient the smallest possible value is about 0.055, so that check could not have passed.
   - "Not reproduced" therefore reflects two tissues at 10 mmHg. It is not evidence against the paper's finding.
   - The medians at 10 and 20 mmHg (5.0 and 19.8) are close to the paper's (4.9 and 18.8), and 60 against 10 mmHg is significant (0.0078).
   - Cell 49 says two tissues are too few, but not that the test had almost no chance of passing. I recommend adding this there and in the record's notes.

2. **The "any combination" rule should be addressed.**
   - The claims file's header says that "within tolerance" means under at least one combination of the readings named in the claim. Under A1/B3 all three medians are within tolerance.
   - The rule covers the medians and not the tests, so it does not rescue the outcome under B1. The record should say so, because a reader could otherwise argue for reproduced on B3.

3. **One excluded tissue is not tested for its effect.**
   - `sam-MD1049-Ch5/0` has a first response of 6.9 uA/cm2 at 10 mmHg and is left out as not viable (cell 48). The paper requires this selection, so leaving it out is right.
   - The check without the viability rule (cell 90) does not cover this claim. With a third tissue, my rough estimate puts the adjusted p near 0.05, but it cannot be computed from the printed output.
   - If the test did pass, the 60 mmHg median under B1 would still be outside tolerance, so the outcome would be partial. This does not change my view.

## Claims file against the paper

I found no misreading that changes the outcome. One attribution is loose: the criterion cites the Figure 3 legend for "Dunn's test over the three pairs", but the legend text names Dunn's test without saying which pairs. With only the two comparisons against 10 mmHg, the p-value would be about 0.08, which still fails.

## If the change is adopted

- The "assumed" mark should stay, since B3 would give reproduced.
- These places still show the old label and need updating: the outcome and notes in the record, cell 49, the Summary (cell 93) and the README table and text.
- The count in cell 93 becomes 14 reproduced, 4 partially reproduced and 4 not reproduced, of 22 tested. The 17 blocked claims are unchanged.

`docs/protocol.md` is not in the directory, so I followed the instructions in the request.
