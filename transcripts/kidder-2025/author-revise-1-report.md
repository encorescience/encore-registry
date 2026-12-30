The round-1 revision of `kidder-2025-01` is finished. The notebook ran cleanly from a fresh environment in 46 minutes, and the entry passes its checks with 0 errors. Nothing is committed.

## Outcomes
The totals are now 27 reproduced, 8 partially reproduced and 4 not reproduced, the same outcomes the verifier gave. Two changed from reproduced to partially reproduced:

- **`fig5-aspect-first`**: the 95 ms peak is robust, but aspect ratio being the first best model is not. The partial result depends on the authors' deposited coding of the median images, which the criterion does not list. With the coding the criterion does list, the strict result would be not reproduced; the record says so.
- **`fig5a-category-best-intact`**: every match needed averaged trials. The deposited dissimilarities of all 20 participants, for both stimulus types, come from single trials.

Figure 5 is now judged on the model setup the authors' deposited files support, using unbroken runs for starts and ends. This is recorded as an assumption, because those files cover only the models without the pixel predictor.

## Corrected or added
- **Searchlight:** it now uses the biosemi64 layout. Other tie-breaks and the old distances give the same outcomes. The ceiling in the posterior measure is stated.
- **Image format:** saving the images as JPG does not change `fig5a-pixel-intact`. MATLAB's pixel distance measures the area the two objects cover, not their overlap; this is a new finding.
- **Mean reference:** removing it would change two of the 13 cross-decoding and temporal generalization outcomes, `fig3b-animacy-silhouette-time-course` and `fig4-below-chance-at-offset`. The deposited accuracies fit the mean-referenced, unfiltered data best in 19 of 20 participants, so I kept it. This is also a new finding.
- **10% cut-offs:** the two Figure 4 claims that miss the registry's cut-off now say that the authors' own data miss it too.
- **Three-class category matrix:** the text no longer overstates its match to Figure 5.
- **Other outputs:**
  - one-sided Bayes factors for temporal generalization
  - windows near the real image offset at 100 ms
  - the first best model under each reading
  - all 52 image labels with their aspect ratios

## Not done
- **Figure 5 without the mean reference:** compared at 31 time points only, to stay within the time limit, so its outcomes were not re-judged. The betas correlate at 0.99 or more with the main ones.
- **Presented JPG files and the paper's figures:** neither could be checked, because the files are not public and no figure images were supplied.
- **Question for a reader:** none added. The points raised about the claims file concern the registry's measures or how the data differ from the paper, not a misreading of the paper.
