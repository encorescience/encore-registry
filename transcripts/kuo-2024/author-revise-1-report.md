I've worked through every point in the round-1 report. **No outcome changed:** 9 claims are reproduced, 1 partially reproduced and 12 blocked. The verifier agreed with all 22, so there is no disagreement to record. The re-run passes with 0 errors.

**Corrected: a bug of mine**
- **Cause:** the 60 epochs where my re-applied artifact rules differed from the authors' flags came from my rounding. I used a window step of 26 samples, but the authors' software (ERPLAB) uses 25.
- **Effect on the flags:** all 9,737 epochs now agree, for each of the three artifact tests.
- **Effect on the readings:** the "recomputed" reading had seemed to match all five printed rejection rates, but only because of this error. It is now a check on the flags, not a separate reading. The brain-response tables have 18 rows instead of 20, and I updated the ranges and counts to match.

**Added at the verifier's request**
- **Rejection rates over all epochs:** these average 7.75%, further from the paper's 6.8% than the 7.25% for critical items. The gap to the printed rates remains unexplained, and the notebook says so.
- **Very early answers:** new variants leave out answers within 0.1 or 0.2 s of the computed screen onset. Of the 267 such answers, 100 come from one participant (`sub-038`). Both acceptability claims still reproduce.
- **Acceptability interaction (meaning by syntax):** it is not significant under any reading (p = 0.68 to 0.86). The claim stays blocked because its other half needs the test scores.
- **Search for the missing scores:** the notebook now lists the queries and results. No other deposit turned up.

**Text changes**
- The conclusion for `n400-no-semantics-by-syntax` now says plainly that the outcome depends on the reading. Four of nine readings are significant with the mean amplitude and five of nine with the peak. The claims file's own tie-break also gives reproduced (p = 0.085).
- The text also now covers:
  - the skewed semantics effect
  - the duplicate rows for the two acceptability denominators
  - the p = 0.047 obtained with the expertise label
  - the epoch end at 1199 ms
  - the minimum and maximum scores in Table S10

**Not done**
- There is no list of the 60 disagreeing epochs, because none disagree now.
- I added no reader question, since the verifier found no misreading of the paper.
- There are no `proposed` changes or reviews of critical findings; those belong to round 2, and no finding is rated critical.
- Nothing is committed or pushed.

The changes are in `entries/kuo-2024/` and `attempts/kuo-2024-01.yaml`, with round 1 recorded under `verifications`.
