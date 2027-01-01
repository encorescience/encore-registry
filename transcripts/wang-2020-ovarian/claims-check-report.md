The claims file for `wang-2020-ovarian` is **ready for an attempt** (`ready: true`). I checked it against the main text and S1 to S4 Tables. No quote, statistic, expected value or claim id needed changing.

**Checker, after my edits:** `claims/wang-2020-ovarian.yaml: 25 claims, 23 quotes, 45 statistical values, 0 problems`

**Coverage:** each of the paper's main findings has a claim, and none comes from outside the paper.

## Changes
- **Opening comment, new rule D1:** the criteria listed open method readings (O1 to O4) but not which one decides when they disagree. D1 now sets this.
- **Opening comment, O2:** the Methods say each 6 mm sphere holds 28 voxels. The file had left this out, and a centred 3 mm grid gives 33 (or 27 without the boundary).
- **Nine imaging claims** (three `tab4` regressions, three `tab5` regressions, `fig3`, two `fig4`): each criterion now points to D1.
- **`fig3-prog-vta-ofc-negative`:** a match with or without controlling for E2 counts. The text says E2 was controlled, but the printed p = 0.049 fits the uncontrolled form.
- **`fig2-conditional-e2-bis-tendencies`:** the statement says neither effect is significant, but the criterion did not require it. Full reproduction now does.
- **`rsfc-no-group-difference`:** the test without age as a covariate now decides, as a stated assumption. Normalisation is named as open.
- **`tab5-bas-reward-rsn-negative`:** the statement said the text calls all three frontal clusters dlPFC. The text does not say which it means, so the statement now separates text from table.
- **`tab3-subscale-intercorrelations`:** the "four of six pairs" limit is now marked as the reader's own.

## Still open
- **Imaging methods:** the cluster-forming threshold, normalisation and some software settings are not stated in any source supplied. Whole-brain outcomes may therefore rest on assumptions.
- **Judging rules:** the 6 mm rule for matching clusters and the partial-outcome rules are the reader's, not the paper's.
- **PROG = 7.210:** the tables label it -1 SD, but the mean minus 1 SD is about -18. It is used as printed.
- **PROG with BAS drive:** the printed p = 0.061 matches neither the zero-order value (about 0.064) nor the partial one (about 0.067).
- **Figures:** no images were supplied, so only the legends were checked. No claim rests on a value read from a figure.

Nothing was committed or pushed, and I did not look at the dataset.
