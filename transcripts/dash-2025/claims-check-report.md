`claims/dash-2025.yaml` is ready for an attempt (`ready: true`). I checked it against the full text and the authors' code at the commit the file names.

**Checker:** `claims/dash-2025.yaml: 51 claims, 51 quotes, 29 statistical values, 2 problems`

Both problems are p-values the checker can't match in the form printed. I confirmed them by reading: 1.8326e-04 (Figure 3 supplement 6) and 5.3013e-04 (Results and Figure 5 supplement 4). Every quote matches word for word, and the file passes the schema.

**Changes to the shared methods**
- **P4 (hybrid regions):** I removed the reading that adds the sulci to the gyri. The paper ranks 148 single regions and counts 8 overlapping parcels, and the code joins single atlas labels.
- **N2 (distance space):** I added the Figure 3 supplement 5 legend, which says LDA reduction was used for all contextualization analyses. Which classes that LDA separates is now named as open.
- **D2 (decoder):** I added how the code oversamples keypresses.

**Changes by claim**
- **`fig2bc-contralateral-importance`:** new claim. The paper states that whole-brain decoders rely more on the contralateral hemisphere, and no claim covered it.
- **`fig4a-tsne-subclusters`:** it had no criterion, so I wrote one from the Methods and code. The parts that are not the paper's are marked as assumptions.
- **`figs3-2-dimension-reduction-methods`:** the saturation rule is stated for MRMR only, not PCA. How MDS places test samples is now named as open, with readings.
- **`figs3-4-day2-generalization`:** the source for head position is given, and the Day 2 noise covariance is named as open.
- **`fig4c-op1-op5-decoding-rises`:** I added the number of LDA dimensions (1 by the Methods, 4 in the code).
- **`fig1b-early-learning-trial-11`:** it now says the paper does not test the plateau.
- **`fig3b-lda-reduction-gains`:** it now points to the claim that tests "largest gain".
- **`figs5-6-adjacent-transitions`:** I added the printed F value to the criterion, because the statistics field needs a p-value and the paper prints none.

**Still open**
- **t-SNE maps:** the paper judges them by eye and does not identify the participant.
- **Contralateral weighting:** the paper shows maps only, with no number or test, so that outcome will rest on an assumption.
- **Distance space:** the Methods and code use hybrid features, while the legend says LDA. Both readings are run.
- **Figure 3 supplement 2:** the post hoc p-values are misplaced against the method names. I kept the reading that fits the legend's own sentence.
- **Figures:** neither reader saw the images, so values shown only in a figure are unchecked.

Nothing was committed or pushed.
