The claims file for `hammer-2015` is ready for an attempt (`ready: true`). I found no wrong quotes, expected values, tolerances, coordinates or volumes.

**Checker:** `claims/hammer-2015.yaml: 55 claims, 52 quotes, 70 statistical values, 0 problems`. Before my edits it was 53 claims, 50 quotes and 36 values, also with 0 problems.

**Changes**
- **Opening comment, M1:** the A-prime formula is 0/0 when hit and false-alarm rates are both 0 or both 1. The 0.5 is now stated as a convention.
- **Opening comment, M3:** t(16) = 2.91 fits one-sided and two-sided tests alike. The evidence for two-sided tests is now the correlation with p = 0.056 alone.
- **`table1-no-head-movement-difference`:** added the 12 unrecorded t-tests and corrected the wording on the printed p bounds.
- **`head-displacement-below-voxel`:** noted that Table 1 labels the rotations in millimeters.
- **`table4-activated-network-nc`, `table4-deactivated-network-nc`:** added the 18 peak p-values.
- **`table5-other-frontal-no-effects`:** added the printed p-values.
- **`rena-group-main-effect`:** the direction is now drawn from the Results paragraph, not the Discussion.
- **`fig5c-left-temporal-group-difference`:** the medial temporal gyrus is now reported, but does not decide the outcome.
- **`fig5-prefrontal-differences-restricted`:** added the missing dependencies on the Table 4 claims.
- **New, `fig2a-adhd-single-factor-no-gain`:** neither large reward nor feedback alone improves accuracy in ADHD.
- **New, `fig5-group-differences-other-conditions`:** the whole brain analysis finds group differences in each of the other three conditions.

**Still open**
- **Sample:** the paper does not identify its 34 boys, and the dataset is said to hold 79 subjects.
- **Between-condition t-tests:** the paper is unclear on whether they are corrected.
- **`fig2a-large-reward-feedback-near-significant`:** the rounded values in Table 2 give a corrected p of about 0.044, against the printed 0.087. Rounding can explain this, but the outcome is fragile.
- **No measure or test in the paper:** this affects near-ceiling fixation, the NC and ADHD map comparisons, and "qualitatively similar". The decision rules there are the file's own.
- **Figure 5A and 5C clusters:** the text gives no coordinates or sign, so the expected signs are inferred. The figure images, which were not supplied, could settle them.

Nothing was committed or pushed.
