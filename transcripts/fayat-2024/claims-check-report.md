I checked `claims/fayat-2024.yaml` against the paper, corrected it, and marked it **ready for an attempt**.

**Checker result:** `56 claims, 55 quotes, 11 statistical values, 1 problems` (exit code 1). The one problem is a false alarm. The checker looks for `9×10-5` in `fig7d-rotations-track-susm`, but the paper prints "p = 9.0×10–5", which I confirmed by reading.

I compared the claims with the text, the supplement, Figs 1 to 8 and the released code. I did not open the dataset's data or the code's `data_example` files. Values read from figures are by eye.

**Changes to criteria** (no ids, statements, quotes or expected values changed)
- **`fig1c-outliers-wet-dog-shakes`**: the Methods give 17% immobility and 21% vigorous movements, but the bar in Fig 1C shows about 8% and 9%. The conflict is now stated, and a match to the bar counts as partial.
- **`fig2b-constant-rotation-angle`**: the file favored 16 clusters for both numbers. Points read from Fig 2B show the mean of 42.8 fits all 18, and r = 0.033 fits the 16. The test is now judged on the 16.
- **`fig3c-rapid-locomotion-step-rhythm`, `fig3d-sniffing-locomotion-10hz`, `fig5c-body-licking-4hz`**: the legend says log-magnitude, but the axes look linear. Both are now readings.
- **`fig3f-roll-bimodal-in-rapid-locomotion`**: Fig 3F draws the left mode near -4 degrees, outside the text's 5 to 10. Modes at the drawn positions now also count, within a 1 degree margin that is my choice.
- **The four claims using the score under the sham model (SUSM)**: I added that PD mice are scored with the single model trained on all sham mice.
- **`fig7c-susm-falls-after-ldopa`**: it now also names the bin used as the value before injection.
- **`s2-cpd-beats-fixed-windows`**: the two excluded shares are now described as checks; the likelihood comparison decides the outcome.

**New claims:** `s12g-category-purity` and `s12-category-granularity` cover two comparisons with Keypoint-MoSeq that the Results state and no claim covered. The 10% margin for "comparable" in the first is marked as an assumption.

**Still open**
- S1 to S14 Figs and S1 and S2 Data were not supplied, so claims on them were checked only against legends and text.
- The paper contradicts itself on three points:
  - the outlier percentages;
  - whether seven or eight clusters have a high sniffing score;
  - the direction of the small SUSM difference before L-DOPA.
- Claims on numbered clusters depend on `data_example` covering all recordings, which is unknown.
- Several claims need the observer's labels or the videos.

Nothing was committed or pushed.
