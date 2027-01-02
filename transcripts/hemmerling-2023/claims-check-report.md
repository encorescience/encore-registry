The claims file is **ready for an attempt**, and I've recorded that under `checks`. I checked all 28 claims against the paper and its supplement.

**Checker:** `claims/hemmerling-2023.yaml: 28 claims, 28 quotes, 2 statistical values, 0 problems`

## Changes
No claim id, quote, expected value or tolerance was changed.

- **`ventral-dorsal-index-ideal`, `ventral-dorsal-index-mvc`, `unit-mvc-ventral-dorsal-equal`** (shared detail O3): this is the change most likely to affect outcomes. The dorsal-ventral mask gap is now 1 voxel. The file had 3, carried over from the left-right masks without a source. The Figure S2B mask drawing measures one voxel row, and S11B looks the same. The 3-voxel gap stays as a variant that does not decide.
- **Shared methods:** I added three details the paper gives:
  - The cord mask leaves out the top and bottom slices.
  - All input regressors are demeaned.
  - The group test is one-tailed.
- **`ideal-mvc-regressor-correlation`:** removed "strongly", which the paper does not say.
- **`laterality-index-ideal`, `laterality-index-mvc`:** "almost wholly" is now "primarily", the paper's word.
- **`tsnr-drop-c8`:** the statement now gives the substantial decrease at C8. The paper does not say that C5 to C7 are similar.
- **`c8-increase-mvc`:** the boundary for "minimal" is now marked as the reader's.
- **`two-runs-versus-more-subjects`:** the statement now names R > 0, the contrast the text gives for its example.
- **`unit-mvc-dice`:** "little" overlap is now "much less". Scaling per hand and scan is marked as not stated by the paper.

## Still open
- **`mvc-decrease-after-aih`:** the text and Table S2 swap the hands. Recomputing the table gives left 5.35 ± 9.13 and right 4.95 ± 9.51. Both readings stay.
- **`ventral-dorsal-index-mvc`:** for R > L the text gives 0.202, but the Figure S2B bars give 0.15. The text's value stays, and 0.15 is within tolerance.
- **`two-runs-versus-more-subjects`:** the text says R > 0 but cites panels showing L > 0. I measured the Figure S6 bars, and they match what the criterion says of its four readings.
- **Main figures:** these were not supplied, so values printed only in Figures 2 to 7 could not be checked.
- **Methods the paper leaves out:** it does not name the haemodynamic response function (HRF), the cluster-enhancement (TFCE) setting, which subjects form the smaller samples, or the correction used in the intermittent hypoxia (AIH) test. The file's readings of these are the reader's.
