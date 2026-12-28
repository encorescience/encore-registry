Round 2 is done: no outcome changed and none is proposed for change. The record stays at 21 reproduced and 7 partially reproduced, and the verifier agreed with all 28. The entry re-ran in 106 s and its checks give 0 errors. I compared the corrected conclusions with the new outputs, and they match.

**fig3e, the one outcome that rests on an assumption**
- It stays partially reproduced, because the claims file's criterion counts only permuted values above the observed one (p = 0.041 for cluster 1).
- The conclusion, notes and assumption now quote the rule in the paper's Methods, "superior to 95% or more of the H0 distribution". The observed value exceeds only 93.3% of the null, so by that rule the claim would be reproduced.
- I added that percentage and the 1000-draw p to the notebook, each under five seeds. The 1000-draw p is 0.051 under the claim's seed and ranges from 0.028 to 0.051.
- The text now says that this criterion has no partial level.

**Corrected wording and outputs**
- **Workbook check:** it covers 2,448 cells, not 2,304. The 48 NeuN densities in the granule cell layer that it leaves out are now reported.
- **fig4d and fig5 calibration:** "below 0.001" now reads as no null draw, out of 300, going beyond the observed value. In fig4d, "always" is now "tend to".
- **fig3a cluster 2:** the time constant is now named beside input resistance as higher than in cluster 3.
- **fig2e:** the note on the verifier's disagreement is dated to round 1.
- **Findings 1, 2, 3, 16 and 18:** the statements are more precise, and the cells for 2, 3 and 16 now print the numbers they cite.

**Critical findings:** the verifier agreed with the rating of all three (1, 2 and 3), so their severity is unchanged. This is recorded with the round.

**Questions for a reader:** I added two to `questions/perrenoud-2022.yaml`. One asks whether the fig3e criterion should follow the Methods rule, which would decide that outcome. The other concerns the claims file's wrong iteration count for the Fig 3E legend.

**Not done**
- The claims file is unchanged. Its wrong author list was already asked about in round 1 and is still open.
- I did not raise the 300 draws in the calibration check, so rates below 0.001 are still not measured there.
- Nothing is committed. The modified files under `tools/` were already changed before this run, and I left them alone.
