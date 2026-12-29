No outcome changed in the round-2 revision: the record still gives 25 claims reproduced, 16 partially reproduced, 11 not reproduced and 4 blocked. `entry.py all` gives 0 errors and the notebook runs in about 8 minutes. I have not committed or pushed anything.

## Outcomes
The verifier agreed with 54 of the 56 outcomes. I kept the other two and recorded the disagreement, because the protocol takes the outcome under the claim's own seed. For the same reason I proposed no changes, so round 3 has nothing to review.

| Claim | Record | Verifier |
|---|---|---|
| `figs9-pbc-bottom-up-performance` | not reproduced | reproduced, fragile |
| `figs10-pbc-other-rois` | reproduced | partially reproduced |

## Added
- **The toolbox's burst detection (`toolbox-edges`):** this shows the variant that 13 records said was shown and was not, and covers six more claims that lacked the edge rule alone.
    - The edge rule alone changes none of these 19 outcomes.
    - With the toolbox's order 6 filter as well, four would be reproduced: `fig4b-lmfg-period-averages`, `figs7a-raw-rate-performance`, `figs9-pbc-bottom-up-performance` and `figs11-top-pbc-performance`. The Methods give order 5, so the recorded outcomes stand.
- **Control for the opposite-hemisphere check (`opposite-hemisphere-control`):** this leaves out as many other RMTG channels as the check does. That often changes the same outcomes, in 3 to 20 of 20 choices depending on the claim. The changes are therefore no evidence that the labels are wrong, and the conclusions now say so.
- **Smaller outputs:** results under the code's null for `figs9-pbc-bottom-up-performance` and `figs11-top-pbc-performance`, and the sidecar check for all 14 recordings.

## Corrected
- Nine claims, not seven, depend on the null used by the paper's code.
- The `figs11-top-pbc-performance` conclusion now gives effect sizes. It also says that raw phase-burst coupling (PBC) within LMTG is lower in correct trials.
- Findings 2, 4, 5, 7, 12 and 18 are corrected. Finding 18 now lists nine outcomes that depend on the toolbox's settings.
- The other sentences the verifier quoted are fixed in the conclusions, summary and README.
- The round-1 reasons that had become fragments are restored from the verifier's table.

## Not done
- **No question to a reader:** the verifier found no misreading in the claims file that changes an outcome.
- **No review of critical findings:** none is rated critical.
- **Order 6 filter without the edge rule:** I did not run this, so the filter's effect alone is not shown. The notebook says so.
