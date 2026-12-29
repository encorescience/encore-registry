**Checker result:** `claims/kim-2025-collateralization.yaml: 34 claims, 33 quotes, 26 statistical values, 0 problems` (same before and after my edits).

**The file is ready for an attempt (`ready: true`).** I changed no ids, expected values, tolerances or recorded statistics. Nothing is committed.

**Changes, by claim**
- **Opening comment:** it placed the 6 week survival test in Figure S1. The figure shows 3 and 4.5 weeks; 6 weeks is only in the Methods.
- **`first-stream-common-targets`, `first-stream-cea-stria-terminalis`:** the paper cites the Paxinos and Watson atlas for infusion coordinates only. Using it to draw regions is now marked as an assumption. The first claim also gives the Methods' names for the BNST parts (vL, dM).
- **`collateral-weaker-than-infusion-site`:** the paper does not say whether mPFC means the average of PL and IL or each one. Both are now named, since the choice can change reading (b).
- **`nonparametric-site-and-location`:** the criterion stated that the Friedman blocks are the rats, but the paper does not name them. This is now open, with the five site averages as the other reading, which the printed statistic rules out.
- **`fig3-twelve-of-eighteen-regions`:** added that the points in Figure S3B to S3F support one value per rat.
- **`first-stream-cells-anterior-bl`:** the statement now says "significantly", as the paper does. The Wilcoxon test is marked as an assumption, because the paper names no test for this comparison.
- **`third-stream-cell-distribution`:** added the BLA infusion levels and the Figure 5A legend, which both bear on the caudal gradient.

**What remains open**
- **Qualitative terms:** the paper gives no thresholds for words such as "marked" or "extremely sparse". The criteria use contrasts between regions or groups, and the cutoffs for partial results are the claims file's own. `first-stream-unlabeled-regions` therefore tests lower labeling, not absence.
- **Image analysis:** the ImageJ function and threshold, normalization, weighting and cell detection rules are not in the paper. Density and count outcomes will rest on assumptions.
- **Inconsistencies in the paper:** the printed p = 0.028 does not follow from F = 4.08 with 4 and 15 degrees of freedom, which gives 0.020. The Methods mention 20 regions where the analysis uses 18.
- **Minor findings without a claim:** the few labeled cell bodies outside the BLA, the single-rat columns of Table 1, and its percentages based on CeA and BNST cells. All main findings have a claim, and every claim comes from this paper.
- **Main figures not seen:** the main article's PDF was not supplied, so I checked Figures 1 to 8 only through their legends and Figures S3 to S5.
