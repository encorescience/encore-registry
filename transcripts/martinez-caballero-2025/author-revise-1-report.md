The verifier's round-1 review is answered and no outcome changed: 20 claims reproduced, 1 partially reproduced and 2 blocked, and the verifier agreed with all 23. The entry re-ran cleanly from a fresh environment with 0 check errors. I checked the conclusions I edited against the new numbers.

**Assumption marking**
- `dip-frequency-anova-no-effect` is now marked as resting on an assumption, so seven outcomes are. It holds only with Type III sums of squares (the SPSS default), which the paper does not name. Type II would give not reproduced.
- I added a ninth finding that asks the paper's authors which type they used.

**Corrected**
- **Bonferroni claims (six):** the conclusions now say that these p-values are in effect uncorrected. The notebook no longer treats agreement with the paper's own significance levels as independent support.
- **`fig3-cpp-only-running-group`:** the conclusion says that paired t tests would give partially reproduced, and that the groups are not shown to differ in their change.
- **Outliers:** the evidence that they were already removed now rests on the matching F values, not on the weak comparison with Table S1. Changes seen only when the data are screened a second time are described as fragility.
- **Over-all-mice screening column:** it now really covers the place preference data. It had repeated the within-group screening; the outcomes are the same.

**Added outputs**
- The readme's definitions of the group codes, which match the labels used.
- Uncorrected p-values for every pair of groups.
- Tests of the discrimination index against zero in each group.
- The z-score (2.73) of the one arm-entry total that can be restored. That blank may be an outlier removal the paper does not list.

**Not done**
- **Table 1:** its body is still missing. It is not in the supplied text, and one request to the publisher's page returned a 503 error.
- **Figure comparison:** group means could not be compared with Figures 2 and 3, because the images were not supplied.
- **Authors' data needed:** the reasons for the blank cells, the place preference exclusion threshold and the original outlier z-scores need the authors' unscreened data.
- **Reader questions:** none were added, because the verifier found no misreading in the claims file that changes a test.

The round is recorded under `verifications` with the verifier's own reasons. Nothing was committed or pushed.
