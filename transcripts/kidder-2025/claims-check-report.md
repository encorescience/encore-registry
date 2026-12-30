`claims/kidder-2025.yaml` is ready for an attempt. I checked it against the full text and the paper's code at the recorded commit (`604c30b`), corrected it, and added the `checks` entry with `ready: true`. No figure image was supplied, so nothing was checked against a plot, and I did not open the dataset's data.

**Checker:** `claims/kidder-2025.yaml: 39 claims, 39 quotes, 0 statistical values, 0 problems` (38 claims before my changes). All reported numbers and tolerances already in the file match the paper.

**Changes, by claim**
- **Opening comment:**
  - The re-reference is in the code, but the Methods say no additional preprocessing was done. The comment called them silent; it is reworded, with the reason for following the code.
  - Added that the paper contradicts itself on whether off-diagonal classification means transient or stable information. The claims take it as stable, as the paper's later sentences do.
- **`fig2a-aspect-difference-period`:** the statement now says "strong evidence", as the paper does.
- **`fig4a-aspect-intact-transient`:** the comparison with animacy and category is now marked as the registry's. It now says that the paper leaves open whether one or both times must be after 500 ms.
- **`fig4a-animacy-intact-generalizes`:** the 90 ms start is now an expected value, with two more readings of "began".
- **`fig4-stability-reverses`:** the criterion now says that "more strongly represented" is reported but not tested.
- **`fig4c-generalization-differs`:** the Figure 4 legend is added as the source of "strong evidence".
- **`fig5-aspect-first`:**
  - Added two readings for whether trials were averaged before pairwise decoding, which the paper leaves open.
  - Corrected an ambiguous description of the Jaccard distance.
- **`fig5b-category-absent-silhouette`:** the exception is about 25 ms after stimulus offset, not around it.
- **`fig5-pixel-not-above-dominant`:** new claim. The Figure 5 legend says the pixel model does not beat the dominant dimension, and no claim covered that.

**Still open**
- **Re-referencing:** it is unclear whether the paper's data were re-referenced. The version without it is to be run as a variant.
- **Evidence rules:** the paper does not define "strong evidence", onsets, offsets or periods. The BF > 10 threshold and the marked cut-offs are the registry's.
- **`fig4b-animacy-category-silhouette-little`:** the paper's sentence names neither the dimension nor the stimulus type, so the claim relies on context.

Nothing was committed or pushed.
