**Verifier report, round 3: Mills et al. (2026) on DANDI:001203 (0.261103.1719)**

The claims file has 48 claims and the attempt record has 48 outcomes. One outcome carries a proposed change: figs13-imaging-mice-discriminate. I reviewed only that one. Cell numbers below are indices in `imaging_mills_2026.ipynb`.

| Claim | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| figs13-imaging-mice-discriminate | reproduced (assumed) | Yes | — | See below. |

**1. The numbers come from the data**

- **Cell 26** (the adopted reading) gives:
  - Drd1a paired: 0.258 against 0.206, t(9) = 3.64, p = 0.0054.
  - Drd2 paired: 0.241 against 0.185, t(8) = 2.43, p = 0.042.
  - Unpaired groups: p = 0.495 and 0.090.
- I recomputed the paired t-tests by hand from the per-mouse values printed in cell 26. Drd2 paired gives t = 2.424, p = 0.0416, and Drd1a paired gives t = 3.645, p = 0.0054. Both match.
- **Cell 27** prints the 18 readings. Every range in the proposed reason matches its output:
  - The criterion holds in 8 of 18.
  - It fails at scale ×0.8, where Drd2 paired p is 0.051 to 0.077.
  - It fails under the lenient freezing reading, with p 0.062 to 0.085.
  - Drd1a paired p runs from 0.0017 to 0.0069.
  - Unpaired p is 0.068 or more.
- **Other J933 copy:** cell 27 prints p = 0.055 for Drd2 paired with that copy.

**2. The choice was not made to reach the result**

The only change since the verified outcome is which J933 copy is used. I asked for that comparison in round 2 (finding 3). The choice rests on a check that does not depend on the outcome:

- **Cell 5:** the two copies have identical pose and pose timestamps, but their CS onsets differ by 19.5 to 71.9 s.
  - In the copy now used, body speed is 23.4 cm/s in the second after the shock and 2.0 cm/s before the tone.
  - In the other copy it is 1.7 and 1.1 cm/s.
- **Cell 9:** the copy now used has its peak speed at lag 0 (37.7 cm/s). That matches the aligned sessions of the same cohort (J907, J908, J932, K047).
- **Other readings unchanged:** the scale, the freezing rule, the 9.9 s window and the groups were set in earlier rounds and are the same here.

**3. The criterion is applied as written**

- **Readings:** the claims file asks for the share and summed-seconds readings. With a fixed window they give the same t, and cell 26 says so.
- **Test:** each group gets a two-tailed paired t-test. Both paired groups give p < 0.05 with CS-shock higher, and neither unpaired group gives p < 0.05.
- **Lenient reading:** it counts missing points as still, which I faulted in round 1 (problem 7). So its failure does not count against the outcome.
- **Group sizes:** 10, 8, 9 and 6 mice, the paper's numbers (cell 8).
- **Claims file:** I found no place where it misreads the paper for this claim.

**Caveats that leave my agreement unchanged but belong in the notes**

- **Direction of the scale error.** `astz.pixel_scale` divides 40 cm by the extent of the body points. That extent cannot exceed the chamber, so the assumed cm per pixel is an upper bound. The true scale factor is therefore at or below 1, which is the direction in which Drd2 paired moves toward failure. The result does not reach p ≥ 0.05 until ×0.8, where p = 0.051. For that, the body points would have to span only about 32 of the 40 cm, which is unlikely, so the outcome holds. The record should state which way the error goes.
- **Unsupported sentence.** Cell 28 and the record's notes say "the criterion held in 2 of 18 readings" with the other J933 copy. The re-executed notebook prints only the adopted reading for that copy (cell 27), so no current output supports this.
- **Robustness check.** In cell 26, three paired Drd2 sessions without a shock-locked speed peak (C1-J642, C6-J588 and C6-J650; cell 9) all show CS-shock above CS-reward. Leaving them out of the Drd2 paired test gives p ≈ 0.15 with n = 6, from the printed values. No stated rule excludes them, so this does not change the outcome. It does show that the Drd2 result rests on all 9 mice.
- **Assumed flag.** The outcome should stay `assumed: true`, as proposed, because it rests on the pixel scale and the freezing reading.
