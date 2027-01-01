The claims file for `direito-2021` is **ready for an attempt** (`ready: true`), after a few small corrections. No statement, quote, source or expected value needed changing.

**Checker:** `claims/direito-2021.yaml: 20 claims, 19 quotes, 3 statistical values, 0 problems`

I checked every claim against the full text and Figures 2 to 9, using the PubMed Central copy of the images. I did not view Figure 1, and I did not open the dataset. Each main finding has a claim, and no claim comes from outside the paper.

**Changes**
- **Shared method M1 (preprocessing):** the reason for the unsmoothed reading said the region was drawn "in native space", which the paper does not say. It now cites the online processing steps, which name motion correction only.
- **Shared method M6 (feedback events):** the paper does not say whether the 3-point smoothing used for the threshold also applied to the online signal. This is now named as open, with both readings.
- **Shared rule for outcomes:** some criteria left certain results without an outcome. One rule now says that anything meeting neither the reproduced nor the partially reproduced condition is not reproduced. It also says that all "partially reproduced" conditions are the registry's own.
- **`fig7cd-insula-4omi-greater`:** the "mean from the first peak" measure is not in the paper. It is now marked as set here, with its basis in Figures 7C and 7D.

**Still open** (also listed under `checks`)
- **`fig7cd-insula-4omi-greater`:** in Figure 7C the whole-block means for the two conditions are nearly equal, so the two measures may give different outcomes.
- **`text-four-of-ten-modulate`:** the paper does not say how the two neurofeedback runs combine into one verdict per participant.
- **`fig9-valence-betas`:** the paper does not explain the asterisks or name the test behind them.
- **`text-target-no-condition-difference`:** the text names two conditions, but F(2, 18) needs three levels. The file keeps the three-level reading.

The two correlations in `fig6-threshold-unrelated-to-success` stay out of `statistics`. The paper prints only "n.s.", and the format needs a p-value or an interval.
