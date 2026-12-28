Round 1 of verification is answered and recorded. The entry re-ran cleanly in 84 s, and its checks report 0 errors. Nothing is committed.

**Outcomes:** none changed. The verifier gave the same outcome as the record on all 23 claims: 22 reproduced and `table2-temporal-variability` partially reproduced. All 23 are recorded under `verifications` with the verifier's reason and my response.

**Added to the notebook**
- **Turn rule:** I ran 31 settings of the rule that finds turns, including removing a fixed time around each turn.
    - With both feet pooled, the number of temporal coefficients of variation (CVs) that are larger in Parkinson's disease (PD) ranges from 0 to 6 of 6.
    - The stride-time symmetry test gives p from 0.02 to 0.39, and p ≤ 0.05 in 4 of the 31 settings. That claim of no difference is fragile.
    - Every other gait test in the sweep keeps its result, except the CVs above.
- **Turn removal by group:** 13.7% of strides are removed in PD and 15.2% in controls (p = 0.08).
- **CV reading:** pooling the feet is only slightly closer to the paper on the claims' own nine CVs (10% off, against 12%). It is clearly closer on the seven no claim rests on (11% against 21%).
- **Difference between the feet:** I added how much of the pooled variance is a constant left-right difference.
- **Studies:** the shorter stride and single support times in PD differ between the three studies, and the sign reverses in the largest, Si.
- **Missing second peaks:** losses are equal between groups. The control who drops out is JuCo09. Among people who lose few strides, the second peak's time as a percentage of stride time does differ (p = 0.041).

**Corrected**
- Both variability conclusions now say they rest on pooling the feet, a choice made after seeing the results. With a CV per foot, the temporal claim would not be reproduced and the force claim would be only partial.
- They also say the pooled CV does not by itself show more variation from stride to stride.
- The paper's 39 controls are now described as probable, not known.
- The start of the walk no longer counts as a turn.
- The 37 m between turns in Si is now given two possible causes: a longer path, or listed speeds that are too high.

**Not done**
- **Turn and pooling assumptions:** I kept the original turn rule and the pooled CV. Switching to the turn handling that gives 6 of 6 would have meant choosing it after seeing that it favours the paper. Both remain questions for the paper's authors.
- **Questions for a reader:** none, because the verifier found no misreading of the claims file that changes an outcome.
- **spm1d version:** the paper's 0.4.6 is not on PyPI, so 0.5.1 stays and the notebook now says so.
