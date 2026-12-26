**Checker result:** `claims/vazquez-millan-2026.yaml: 38 claims, 38 quotes, 113 statistical values, 0 problems`, both before and after my edits.

**The file is ready for an attempt** (`ready: true`).

I checked every claim against the main text and supplement. I also downloaded the five R scripts, two of the helper functions and the task code. The md5s of the R scripts match the ones recorded in the file. The numbers printed inside Figures 3, 4 and 5 match the authors' manuscript images. I opened no data files, and no expected value, statistic, quote, statement or id needed changing.

**Changes by claim**
- **Header:** it now says that the 0.61 in Figure 5 and the axis of Figure 6A were also read from the manuscript PDF.
- **`fig2-liking-bayes`:** the cue-only model is to be picked by name, because the code divides model 1 by model 3 without naming them.
- **`fig3-training-effect`:** the post hoc contrasts are judged on p alone. The printed t values have opposite signs, but the Figure 3 means imply the same sign for both cues.
- **`disc-misclassified-low-baseline`:** the baseline is now defined. The thresholds are marked as this file's reading, since the paper gives none.
- **`supp-b3-ocir-bdi-no-moderation`:** the statement says "the same three factors", but the criterion tested only the two added scores. It now also tests that the 13 original subscales keep their factors.
- **`reanalysis-pci-interaction`:** the code filters for session 3 in the Pool data but not in the Gera data, so the attempt must check this.

**Still open (recorded under `checks`)**
- **Bayes factors for liking:** the code computes the inverse of what the text says. The text is judged, and the code is a variant.
- **Devaluation efficacy index:** the Methods subtract raw ratings, but the code z-scores only the valued one. The Methods are judged, and the code is a variant.
- **Undefined terms:** the paper does not define the validity coefficients, what "r² = 0.61" correlates, or "comparable" cluster means. The criteria list the possible readings.
- **Reanalysis correlations:** the text names Tukey's correction, but the code uses Holm's. Holm's is used.
- **Preregistration:** I did not reread it, so the header's quote from it is unchecked. The Methods and code give the same exclusion rule.

Nothing was committed or pushed.
