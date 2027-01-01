The round-1 revision is finished: one outcome changed, and every point in the report is either fixed or answered. The final full run passes with 0 errors. The record, notebook conclusions, summary and README agree on all 32 outcomes. Nothing is committed.

## Outcomes
There are now 17 reproduced, 7 partially reproduced, 4 not reproduced and 4 blocked. The verifier agreed with all 32 original outcomes.

**`fig5ib-comprehension-production-dissociate` goes from reproduced to partially reproduced.** The verifier suspected that my robust ellipse fit ran longer than the R routine it cites.
- **Cause:** the source of that routine, `cov.trob`, confirms it stops earlier. Run that way, the index rises 39.34%, outside the 42.64 to 52.12 tolerance. My fully converged fit had given 43.62%.
- **Why it decides:** the criterion names the default of common plotting software, so the default run sets the outcome. The converged result is shown as a variant.
- **Other claims:** no other outcome changes under the corrected fit.

## Added
- A table of every laterality index with its outlier mark.
- The values behind each laterality claim, under all five selections of the indices.
- The fig5ib percentage at five stopping tolerances.
- A check of the printed W = 1998.5 for reading against speech in Experiment I. It fits 56 and 57 values, but the workbook has 56 of each.
- A new finding on the paper: two Figure 2 labels in Experiment I may be exchanged.
- Two questions for a reader: whether the paper supports a "fall" in cluster separation (`fig5iib-reading-speech-converge`), and which sample the laterality claims should use.

## Corrected
- The `exp2-ln-proficiency` failure is now attributed to the deposited score column, where the last eight subjects all have 46.
- Conclusions now say when an outcome depends on the selection of indices or on the ellipse fit.
- The Experiment I sample is called an unconfirmed assumption.
- The search pattern for audio files is fixed; it still finds none.

## Not done
- The laterality indices were not recomputed from the images, so the contrast and toolbox mean stay unverified, as the notebook says.
- Values printed only in the paper's figures could not be compared, because the figures were not supplied.
- Wrong and missing responses share one code in the files, so the other accuracy reading cannot be run.
