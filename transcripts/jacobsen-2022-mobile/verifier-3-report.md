# Verification report, round 3: jacobsen-2022-mobile-01

The attempt record has 30 outcomes: 16 reproduced, 10 partially reproduced, 3 not reproduced and 1 blocked. One of them carries a `proposed` block, and I reviewed only that one. Cell indices count from 0 in the current notebook. I read the code and stored outputs and re-ran nothing.

| Claim id | Proposed outcome | Agree | Different outcome | Reason |
|---|---|---|---|---|
| supp-dipolar-clustering-similar | reproduced (now partially_reproduced), staying `seed_sensitive` | **Yes, narrowly** | None | Under the claim's own seed, both windows are above 0: +0.009 and +0.030 dB (cell 107). The criterion calls that reproduced and sets no minimum size. Four of five seeds give partially reproduced, so the flag and the caveats must stay. |

## Checks

**The numbers derive from the data (cells 102 and 107).**
- Cell 102 clusters the components of the 15 distinct recordings. Cell 107 averages the resulting cluster's gait-phase power modulation (GPM). No result is typed in.
- The seed is computed from the claim's name (cell 1), and this claim uses it with no offset.

**The criterion is applied as written.**
- These settings match the criterion and supplement sections 1.3 and 1.4:
  - residual variance below 15%, and dipoles restricted to inside the head
  - weights of 1, 1, 1 and 3, and the 3 to 25 Hz range
  - 1000 repetitions with 50 clusters
  - the region of interest and the six quality weights
- The band (24 to 32 Hz) and both windows (25 to 50% and 75 to 95%) match section 2.4.
- The measure is the cluster's own GPM, not its projection to Cz, as the criterion asks.
- The cluster size is reported: 7 components from 7 participants, against 14 from 12 in the paper.
- The reduction to 10 principal components and the spherical head are the author's choices, and both are stated as deviations.

**I found no sign that the choice was made to reach the result.**
- The change comes from fixing the linear-algebra routines, not from a change to this analysis. The fix is set once in cell 1, applies to the whole notebook, and has a general reason (cell 39).
- The seed is the same one as before.
- The author kept the verified outcome, proposed the change openly and printed the evidence against it.
- I cannot confirm from my files that no other routine set was tried. The notebook also does not show the statement that two runs gave the same numbers.

**The seed rule.**
- `docs/protocol.md` is not among my files, so I rely on the record's statement that the claim's own seed decides.
- I accepted that rule in round 2 for `gpm-terrain-cluster`, where three of five seeds fell outside the tolerance. Applying it differently here would be inconsistent.
- If the protocol instead goes by the majority of seeds, the outcome is partially_reproduced.

## How weak the result is

- **First window:** +0.009 dB is close to zero, and only 3 of 7 components are above 0. The other four seeds give −0.031 to −0.077 dB.
- **Second window:** it is positive under all five seeds, so this is the stable part of the finding.
- **The deciding cluster is the least typical of the five.** It is the smallest (7 components against 9 to 12) and has the largest spread (413 against 260 to 285; the paper has 218). Its distance to the region of interest is 15.5, against 22.7 to 24.6 for the others and 19.4 in the paper (cell 102).
- **The outcome under this seed has changed with each version of the processing:**

| Version | First window (dB) | Second window (dB) | Outcome |
|---|---|---|---|
| Round 1 | +0.071 | +0.006 | reproduced |
| Round 2 | −0.035 | +0.111 | partially reproduced |
| Now | +0.009 | +0.030 | reproduced |

"Reproduced" here means that the sign criterion is met under the designated seed. It is not firm evidence for the paper's "very similar results".

## If the change is accepted

1. Update the outcome in the record, cell 108, the summary table in cell 109, and the README table. The totals become 17 reproduced, 9 partially reproduced, 3 not reproduced and 1 blocked.
2. Keep `seed_sensitive: true`. Keep "one of five seeds" and the +0.009 dB beside the outcome wherever it is explained.
3. State that the deciding cluster is the smallest and most spread of the five. Cell 108 gives its size but not this comparison.
4. Cell 102 also clusters pipeline D under five more seeds ("D, own seed"), but cell 107 does not print their two windows. Printing them would show better how often both are positive. They should not decide the outcome.
5. Cell 1 also disables numpy's AVX512 features. The record, README and helper module name only `OPENBLAS_CORETYPE=Haswell`. Anyone repeating the numbers needs both settings.

## Claims file against the paper

I found no misreading for this claim. The band, windows, weights, region of interest and cluster size match supplement sections 1.3, 1.4 and 2.4. The remark about Cz matches section 3. The criterion says openly that the paper gives no measure of "similar". Because it tests only the sign, a value as small as +0.009 dB passes, and I report that as a limit of the criterion, not an error.
