I wrote `claims/brandmeyer-2020.yaml` with 22 claims. All 20 quotes pass the checker and the schema is valid, but the checker still exits non-zero on four values. These are the Figure 7 p-values (.004, .04, .07, .03), which are printed only in the image; I confirmed them by eye.

**Text read**
- **Paper:** the PubMed Central version of record (PMC7344173), including the Methods, Table 1 and the figure legends. I read the Table 1 footnote at Europe PMC and Figures 5 to 8 as images at the publisher's site, because no PDF was supplied.
- **Supplement:** a single video of a feedback block. No result rests on it, and I did not view it.
- **Code:** `neurofeedbacklab` at commits d15ae199 and 92e9f350. It covers real-time feedback only, with nothing for the tasks, offline EEG or statistics.

**Counts**

| Item | Claims |
|---|---|
| Total | 22 |
| With a quote | 20 |
| Marked inferred (Figure 7 values; Table 1 group terms) | 2 |
| With statistics (23 entries) | 10 |
| With expected values | 6 |
| With a criterion | 22 |

**Details left open, with the readings named**
- **Reaction time model:** subject means or single trials, and whether the log is taken before or after averaging.
- **Figure 7 contrasts:** model contrasts or t-tests. The test and the error bars are not identified.
- **SART and local-global models:** the factors are not listed. For local-global, either attended level with congruency or attended level alone.
- **2-back reaction time (Discussion only):** the group by session interaction, or the groups compared after training.
- **Gamma analysis:** continuous data or epochs, and a threshold of 0.01 or 0.05. The spectral method and permutation statistic use standard choices. Electrodes and components were removed by eye and are not listed.
- **SART and local-global EEG:** neither the measure nor the contrast is named, so the Figure 8 test is assumed.
- **Training theta:**
  - The change is in percent or absolute units, on log or linear power.
  - "Session" means block or day.
  - The model terms are not stated.
  - Non-responders are defined by total or daily scores. Three cannot arise from totals within a group of 12.
  - The set of tests for the Figure 6 FDR correction is not stated.

**Missing or inconsistent in the paper**
- **Training recordings:** the archive description of ds004350 names only the three tasks. The paper's data link, ds001787, is described there as a different study. The eight theta and spectra claims may therefore be untestable, and so may the self-report claim.
- **Missing statistics:** no F or p is given for the reaction time interaction or for the theta group and session effects.
- **Unreported analyses:** the planned repeated-measures ANOVAs and slope tests do not appear in the Results.
- **Table 1:** it prints 2 degrees of freedom for response type, but its own error term implies 1.
- **Figure 7:** the groups already differed before training (p = .004), and the neurofeedback group's own speeding was not significant (p = .07). The text mentions neither.
- **Feedback script:** it reads the 3, 4 and 5 Hz bins, not the 4, 5 and 6 Hz stated in the Methods. The criteria follow the Methods, with the script's version as a variant.
