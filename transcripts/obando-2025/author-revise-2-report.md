No outcome changed. The verifier disagreed again on figs21, and I've proposed `not_reproduced` for a third verification round. I re-ran the entry: it passed in 5.6 min with the same numbers in every cell the record cites, and `tools/entry.py check` reports 0 errors.

**Outcomes**
- 28 reproduced, 2 partially reproduced, 1 blocked, as before.
- **figs21:** I kept `partially_reproduced`, because round 2 may not change an outcome, and recorded the verifier's disagreement.
  - The outcome is now marked `assumed: true`. A new deviation says it rests on the looser reading (ii) of "near 0.5".
  - I added a `proposed` change to `not_reproduced`, because I agree with the verifier. The criterion only says "Reproduced when all three hold" and allows no partial outcome. The order of conditions at the start of Block 2 fails under every reading. Under reading (i), the one this attempt uses for figs6, the first condition also fails (19 of 24 bins over all 195 participants, 20 of 24 over the 159), so only the second holds.
  - The analysis behind the proposal is already printed in cells 91–92. Cell 93, the summary, the README and the record's notes now say all of this.

**Corrected**
- **Cell 29:** it no longer claims every value is within tolerance for the 159 included. The four times are, but the mean trial counts (46.5 and 44.9) are outside 40 ± 4.
- **Cell 25:** the pairs "17 and 0" and "0 and 0" are now described as signal detection and test-trial exclusions.
- **README:** the run time now reads "about six minutes" (the run printed 5.6 min), and the figs21 row mentions the reading and the proposed change.

**Added**
- **Round 2 under `verifications`:** all 31 claims, with the verifier's reasons in its own words and my response to each. figs21 is recorded as `agrees: false`, outcome `not_reproduced`.
- **No round-2 `findings` entries:** no finding is rated critical, and the verifier said none would qualify. The `reviewed` text says so.
- **`questions/obando-2025.yaml`:** the claims-file point about the order condition was already a question for a reader. I added the round-2 verifier's comment to it and left the claim unchanged.

**Not done**
- I didn't apply `not_reproduced` to figs21, because that needs a third round to review it.
- I didn't commit; the workflow does that.
