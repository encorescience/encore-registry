There was one answered question. It changed one claim, `expert-exam-scores`, from partially reproduced to **reproduced**. The entry is locked, the full run passed in 2029 s, `check` gives 0 errors, and the handover package is rebuilt. Nothing is committed or pushed.

## The question and its answer

**Should the s.d. of the experts' scores be taken with n in the denominator?** The reader said yes and amended the criterion only. The s.d. is now judged with n, and n - 1 is reported as a variant that is not judged. The statement and expected values are unchanged.

The paper does not state the denominator. The reader inferred it from the printed median, range and s.d., assuming experts were scored in the same steps of 0.5 as students. I repeated that arithmetic. Of the 15 sets of four totals that fit the printed median and range, none gives 14.2 with n - 1, and exactly one does with n.

## Outcome of the affected claim

| Claim | Earlier outcome | Outcome now |
|---|---|---|
| `expert-exam-scores` | partially reproduced | **reproduced** |

| Value | Paper | Measured | Within tolerance |
|---|---|---|---|
| Median | 85.4 | 85.42 | yes |
| s.d. with n | 14.2 | 14.16 | yes |
| Lowest | 69 | 68.75 | yes |
| Highest | 100 | 100.0 | yes |
| Answers below 2, of 64 | 6 | 6 | yes |
| s.d. with n - 1 (not judged) | 14.2 | 16.35 | no |

**What a verifier should know:** the outcome changed because the criterion changed; the data and scores did not. I asked the question after seeing both s.d. values, and the answer moved the claim towards a match. The claim's notes say this, and the notebook says the criterion was amended after the first test.

## Everything else

- **Other claims:** no other claim depends on this one, and none of their outcomes changed. In the new run, the printed output differs from the earlier run only in this claim's cell and one timing line.
- **Totals:** of 29 claims, 14 are reproduced, 7 partially reproduced and 8 not reproduced; none is blocked.
- **Correction to my earlier report:** it gave 14 reproduced, 8 partial and 7 not reproduced. The record at that time held 13, 8 and 8. Only the count in the report was wrong; its table of outcomes matched the record.
- **Files changed:** I updated the notebook (the claim's section and the summary), the entry's `README.md` and `attempts/meshulam-2021-01.yaml`. Locking left the pinned packages unchanged.
