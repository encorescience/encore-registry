`claims/rose-2025.yaml` is **ready for an attempt** (`ready: true`). I made corrections and added one missing claim.

**Checker:** `claims/rose-2025.yaml: 27 claims, 27 quotes, 24 statistical values, 2 problems`. The two problems are p = 0.29 and p = 0.18 in `tables3-pipelines-not-different`. Table S3 is an image in the supplement, so the text search can't find them. I read the image, and all ten p-values are as recorded.

I checked the file against the text, supplement images, Figures 2 to 6 in the PDF, and the linked code at the cited commit. No expected value, tolerance or recorded statistic needed changing.

**Changes**
- **Opening comment, sleep staging:**
  - The code skips a recording named "12", which the paper never mentions.
  - An earlier script sums both EEG channels; this is now a variant.
- **Opening comment, classifier:**
  - The code implies 29 mice (10 WT), but the text says 30 (11 WT). The conflict is now stated.
  - One copy of the script breaks penalty ties at random, so `fig4c-important-features` was updated too.
  - The final model's seed and the order in which the code joins predictions are now noted.
- **`fig2b-emg-lor-wake-misclassified`:** notes a misprint in the paper's log-odds formula. The criterion already had the right one.
- **`fig3ab-misclassified-at-transitions`:** new claim, because Figure 3A and 3B had none.
- **`fig3cd-both-models-sleep-in-scored-wake`:** added the omitted finding of high EMG amplitude when UsleepEMG indicates wakefulness. In Figure 3D only UsleepEEG predicts sleep, although the Results say both models do.
- **`fig3e-delta-attacks-as-nrem`:** added the omitted signs of NREM sleep, high delta power and low EMG amplitude.
- **`fig3f-cataplexy-by-model`:** the "more than half" rule is now marked as an assumption.
- **`fig4a-pca-separates-genotypes`:** Figure 4A shows 19 WT and 14 NT points, the reverse of Figures 4B and 5B. The criterion is unaffected.
- **`fig6ef-artifacts-degrade`:** corrected how the code selects recordings, and added readings for mice with two.

**Still open (the paper and code do not settle these)**
- Which mice are cohort F's 11 WT, and why the mouse counts differ.
- Which electrode is EEG2.
- Whether slow delta power in REM sleep rises (Results) or falls (Figure 4C) in NT1 mice.
- How cohort H was sorted by artifacts, and which mouse Figure 3 shows.

Nothing was committed or pushed.
