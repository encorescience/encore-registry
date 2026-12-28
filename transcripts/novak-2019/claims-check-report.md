I corrected `claims/novak-2019.yaml` from the paper and marked it ready for an attempt. Nothing is committed or pushed.

**Checker result** (the same before and after my edits): `claims/novak-2019.yaml: 24 claims, 24 quotes, 57 statistical values, 0 problems`

**Changes, by claim** (each one is also recorded under `checks`):
- **medications, table1-demographics, msa-case-stable:** removed the rules for "partially reproduced" (five of seven counts, half of the means, twelve of sixteen scores). The paper gives no such thresholds.
- **table1-demographics:** the entry "INI white / African American = 7" mixed two counts. I split it into INI white 7 and INI African American 1, and added placebo African American 0, as Table 1 prints them (7/1 and 6/0).
- **table1-groups-similar:** removed a statement about how JMP prints chi-squared results. It came from outside the paper. Whether a continuity correction was used is now listed as open. I also noted that the Table 1 legend does not say which test goes with which variable, so that assignment is now named as a reading.
- **fas-letters:** the statement now says what the paper says. F and A words "tended to increase in both groups", and S words increased only in the INI group.
- **fas-effect-size:** `expected` was a single mapping. I made it a one-item list like every other claim.
- **fas-within-normal-range:** the claim counted as reproduced under reading (a) only. The protocol says a claim with several readings is reproduced under any of them, so it now accepts either.
- **updrs3-decreased-ini:** added an open reading. The Methods say the motor score was "calculated as proposed by Van Rooden et al." without defining it, so the score might differ from the part III total.
- **updrs1-trend-ini, bradykinesia-trend-ini:** removed the p < 0.10 cut-off for a "trend", which the paper never gives. These claims are now judged on the direction of change and the means, and the p is reported beside the printed one.
- **gait-unchanged:** the statement now includes "within normal limits", as the paper says. The paper gives no gait norms, so that part is not judged.

**Still open** (recorded in the file):
- Which effect of the "repeated measures MANOVA adjusted for age" produces the single between-group p in Table 2. The file lists three possible readings.
- What the printed 95% intervals bound. They are recorded and not judged.
- The Discussion says the INI group had a lower HY score than placebo. The Results and Table 2 (p = 0.91) say the groups did not differ, and the claims follow the Results.
- Some Results sentences disagree with the Table 2 means. The text says F and A words rose in both groups, but the placebo means fell. It says S words rose only in the INI group, but the placebo mean rose too. It says HY tended to worsen in the placebo group, but the means are equal. The claims are judged on the tests, and the direction in the data is reported.

Every main finding (the FAS result, the HY and UPDRS III changes, the MSA case, safety) has a claim, and every claim comes from this paper.
