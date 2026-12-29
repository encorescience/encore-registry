Round 3 is applied. The verifier agreed with both proposed changes, so both outcomes changed and **no proposals stand**.

| Claim | Before | Now |
|---|---|---|
| `fig3a-cnv-rt-correlation` | reproduced | **partially reproduced** |
| `fig11a-adjustment-increases-cnv-rt-correlation` | reproduced | **partially reproduced** |

- **`fig3a-cnv-rt-correlation`**: C5 correlates with reaction time (corrected p = 0.001). Only 7 of the 14 significant channels are left frontocentral, which is half and not most.
- **`fig11a-adjustment-increases-cnv-rt-correlation`**: the adjustment raises the coefficients on average (by 0.026), but no single channel is significant (largest CP6, corrected p = 0.053). This is a result at the limit: three of five seeds and the second ICA fit give reproduced. The notes say so.

The 75 claims now stand at **50 reproduced, 20 partially reproduced and 5 not reproduced**, with none blocked. No other outcome changed.

**What I updated**
- **Attempt record:** both outcomes are changed and `proposed` is removed. The notes match, and round 3 is recorded under `verifications` with one result for each of the two claims.
- **Notebook:** I updated both conclusions, the text on the ICA fits and the summary. No code changed.
- **README:** I updated the counts and the two table rows.
- **Added from the verifier's report:** the `fig3a` conclusion and notes now say that counting Fz as left frontocentral would give 8 of 14, a majority. The `fig11a` ones now say that the outcome is the one under the claim's own seed.

**Re-run:** `python tools/entry.py all entries/ribeiro-2022` passed with 0 errors in about 40 minutes. Every printed result and figure is identical to the run the verifier read, apart from the elapsed time. Nothing is committed or pushed.
