All four questions had the same answer, and re-running the claims moved two of them from partially reproduced to **reproduced**. The entry is locked, passes its checks with 0 errors, and ran cleanly from a fresh environment in 32 minutes. The handover package is rebuilt. Nothing is committed or pushed, and I did not verify my own work.

## The answer
I had asked whether gamma should use only avalanches inside both fitting domains, as the authors' code does, or avalanches chosen by size alone, as section S2 says. The reader chose **size alone** and amended M4 and the four criteria. The statements and expected values are unchanged.

While applying this, I found that the code's bins also drop avalanches on a bin edge and in the outer half bins. S2 puts every avalanche of a bin in the mean, so mine now do too; this shifts gamma by at most 0.006. The code's cut, the code's bins and the wider bins of Figure S2b are printed as variants.

## Outcomes

| Claim | Earlier | Now | Fitted gamma, earlier → now (paper) | Relation holds, earlier → now (paper) |
|---|---|---|---|---|
| `qw-scaling-relation` | partial | **reproduced** | 0.143 → 0.301 (0.31) | 11 of 11 → 10 of 11 testable (10 of 12) |
| `lowdose-scaling-relation` | partial | partial | isoflurane 0.272 → 0.406 (0.41)<br>ketamine 0.202 → 0.299 (0.28)<br>pentobarbital 0.140 → 0.271 (0.28) | 6/6, 7/7, 3/3 → 6/6, 5/7, 3/3 (6/6, 5/7, 3/3) |
| `pentobarbital-high-dose-scaling` | partial | **reproduced** | 0.197 → 0.281 (0.25) | 3 of 3 → 2 of 3 (2 of 3) |
| `awake-like-scaling-relation` | partial | partial | isoflurane 0.268 → 0.366 (0.37)<br>ketamine 0.270 → 0.291 (0.27) | isoflurane 3 of 3, ketamine fails; unchanged (same) |

- **All fitted gammas now agree with the paper.** The two partial claims stay partial because their predicted gammas do not depend on the cut and still miss:
  - **Low dose:** isoflurane is 0.560 (paper 0.51) and pentobarbital is 0.100 (0.31).
  - **Awake-like:** isoflurane is 0.234 (0.33) and ketamine is 0.119 (0.06).
- **Totals for the paper's 51 claims:** 19 reproduced, 18 partial, 8 not reproduced and 6 blocked. Before, it was 17, 20, 8 and 6.
- **Other claims:** their printed results are identical to the earlier run.

## What the verifier should look at
All four outcomes are still marked as resting on assumptions, because the paper does not say which errors enter the comparison.

- **`pentobarbital-high-dose-scaling` is the most open to dispute.** The count is 2 of 3 when the errors are added in quadrature, but 3 of 3 when the intervals only need to overlap, which is the check the code plots. The criterion does not say whether one matching reading is enough. I took it that way because two of the sibling criteria say so.
- **`lowdose-scaling-relation`:** I switched its count to the quadrature reading too, which matches the paper's three counts. With overlapping intervals ketamine is 6 of 7; the outcome is partial either way.
- **`qw-scaling-relation`:** it depends on the errors and on the fitting domain. With each fit's own error and the code's formula, only 2 to 4 recordings hold. Under the other three domain readings, the predicted gamma falls outside the tolerance.
- **`awake-like-scaling-relation`:** the paper's pattern appears only when the error of gamma is the standard error of the slope.

## Record
Each claim's notes say what the answer changed. I replaced the finding about S2 and the code with a question to the paper's authors about the errors. I also added a finding, at the end of the list, that the demonstration code's duration cut disagrees with S2.
