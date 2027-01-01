`claims/freedberg-2020.yaml` is ready for an attempt (`ready: true`). I read it against the full text and the publisher's images of Figures 1, 3, 4, 5 and 6. I measured the shaded bands of Figures 5 and 6 again, and they match the file's values to about 2 ms. I did not look at the dataset.

**Checker:** `claims/freedberg-2020.yaml: 16 claims, 16 quotes, 0 statistical values, 0 problems`

No claim was added or removed, and no id, statement, expected value or tolerance changed. All the main findings have a claim, and all claims come from this paper.

**Changes by claim**
- **`fig5-repeatability-duration`, `fig6-common-epochs`, `fig6-early-similarity-by-comparison`, `fig6-m1-ppc-early-similarity`:** I removed the `statistics` entries. Each held only p < 0.05, which in the Methods is the threshold that forms clusters. The paper prints no p-value or interval for any result. The test is still described in M5.
- **`fig4-topographies-converge`:** the reason for not judging 300 ms now also says that the Figure 4 maps visibly differ there.
- **`fig5-repeatability-drop`:** the search window and slope span are now called the file's own choices, and the outcome is marked as resting on them.
- **`fig6-early-similarity-by-comparison`, `fig6-first-onset-by-comparison-type`:** I added outcomes for cases that had none.
- **`fig6-no-common-early-epoch`:** I noted that Figure 6 shows a maximum overlap of three, or four at most near 54 ms.
- **`early-components-site-specific`:** the quote now includes the Abstract sentence that states "only" and the 80 ms bound.
- **Opening comment:**
  - It now notes that the Methods sum p-values, while the method article they cite sums the test statistic. The test stays as written, and the other version is a variant that does not decide.
  - I added three places where the paper disagrees with itself, and the Figure 5 maps to the "not claimed" list.

**Still open**
- Whether the authors really summed p-values. This matters because such a sum is small when the effect is strong.
- The pointwise test, baseline value, Hjorth neighbours and handling of removed channels. The paper does not give them and links no code, so the file lists readings.
- Which components were rejected by eye in the second ICA round, so the preprocessing cannot be repeated exactly.
- Which comparison type has the 30 ms onset, since the text and Figure 6 disagree. Both readings are kept.
- The 112 ms onset for active M1-DLPFC, which Figure 6 puts near 123 ms.
- How the 136, 90 and 196 ms latencies were taken.
