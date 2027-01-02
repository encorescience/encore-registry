There was one answered question. It corrected a number in the claims file but left the outcome unchanged: `tables3-no-session-effect` is still **not reproduced**.

## The question and its answer
- **Asked:** whether the group sizes should be 13 subjects in session 1 and 7 in session 2, where the claims file had 14 and 6.
- **Answer:** yes, the claims file had miscounted. The reader corrected the sizes in the statistics and the criterion. The statement, the quote, the paper's t and p, and the rule for the outcome are unchanged.
- **Effect on the test:** none, because the attempt already used the 13 and 7 split in `participants.tsv`. That split is no longer listed as a deviation.

## Outcome of the affected claim

| Claim | Before | Now |
|---|---|---|
| `tables3-no-session-effect` | not reproduced | not reproduced |

- **Result:** session 1 subjects score 0.157 higher (95% interval 0.054 to 0.259; t(18) = 3.21, p = 0.005). The paper has t(18) = 1.73, p = 0.10.
- **Seeds:** all five give p of 0.007 or less.
- **Assumption:** the outcome still rests on first-level model details the paper does not give.
    - It would count as reproduced with no high-pass filter (p = 0.116), with motion parameters (p = 0.365), or with the code's order of steps (p = 0.078).
    - It would not with temporal derivatives (p = 0.022).

I updated the claim's notebook text, its notes and its deviations. The result paragraph, the summary table and the README needed no change.

## One other change
The first full run failed in `standard_space_maps.ipynb`. The helper `sharedstates.py` listed the atlas masks through GitHub's API, and the hourly limit for anonymous calls was used up. It now reads them from one archive of the same pinned commit. All 110 masks are identical to the files read before.

## State of the entry
- **Lock and checks:** the entry is locked, and its check gives 0 errors.
- **Run:** all three notebooks pass from a clean environment, in 1401, 840 and 798 seconds.
- **Conclusions:** I compared the decimals in the written conclusions with the new outputs and found no mismatch. Where a claim's cell prints an outcome, it matches the record. The two cells that print none are `fig3-self-above-chance` and `fig3-cross-above-chance`. No other claim's outcome changed.
- **Handover:** the verifier's package is in `executed/oosterwijk-2017/handover/`.

I have not verified my own work, and nothing is committed or pushed.
