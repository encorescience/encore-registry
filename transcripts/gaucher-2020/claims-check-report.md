`claims/gaucher-2020.yaml` is **ready for an attempt** (`ready: true`). I corrected ten claims and added two header notes. No claim was added or removed, no ids changed, and no expected values or tolerances changed. Nothing was committed.

**Checker result:** `claims/gaucher-2020.yaml: 53 claims, 53 quotes, 67 statistical values, 2 problems`

The checker's two problems are number formatting. It can't find p = 5.0e-7 (`fig4s3b-non-deconvolved-response-strength`) or p = 2.0e-5 (`fig5d-mouse-complex-most-variable`), but both are printed in the Results.

I fetched the eLife supplement again; its checksum matches the one recorded. I recomputed several printed t values and the Figure 5C chi2 values from it and the paper's counts, and they match.

**Changes**
- **Header:**
  - Only ferret neurons in A1 are analyzed (figure legend).
  - Two more doubtful printed values are noted: a mouse p of 0.0010 that its t does not give, and a likely misprinted SEM of 0.016.
- **`gcamp6m-more-sensitive-neurons`:** added the reading where only ferrets 3 and 7 swap indicator. Counts derived from the result no longer help choose the groups.
- **`fig2f-microelectrodes-oversample-single`:** the criterion required more than 80% single-peaked units, but the statement and quote did not say so. Both now do, citing the Discussion.
- **`fig3g-complex-no-distance-effect`, `fig5d-mouse-single-double-equal`, `fig4s3de-non-deconvolved-global`:** some outcomes had no verdict; these now count as partially reproduced.
- **`fig5f-class-effect-on-expected-range`:** added the field's average BF as a possible center, from the Figure 5F legend.
- **`discussion-expected-range-percentages`:** the paper says "both ferrets and mice" only for the single-peaked value, so I reworded the statement.
- **`fig5s2bc-bandwidth-not-predictive`:** noted that the mouse r and p fit about 390 neurons, which neither named sample gives.
- **`fig5s4a-all-neurons-class-proportions`:** the test entry now says what it compares and that its p bound comes from the legend's stars.

**Still open**
- The paper's Matlab scripts are inside the dataset, so I did not read them. They may settle how local BF variance, the tonotopic fit, the correlation pairs and the Figure 5F range were computed.
- I saw no figures, so values printed only in figures are not recorded.
- The paper does not explain three samples:
  - the 709 mouse neurons in Figure 5E
  - the four complex neurons missing from Figure 4C
  - the mouse bandwidth correlation sample
