I wrote `claims/giancardo-2016.yaml`. The quote checker reports 24 claims, 18 quotes, 34 statistical values and 0 problems. Nothing is committed.

**Text read:** the version of record, open-access JATS from Europe PMC (PMC5050498). It includes the main text, Experimental Procedures, Methods, figure legends and Tables 1 to 4.
- **Supplement missing:** the text holds only the title of the Supplementary Information (Figs S.1 to S.5), and there was no PDF. I went ahead because every result the supplement is cited for is stated in the main text with its covariates: the adjusted p-values (S.3, S.4) and the window-level AUC (S.5). What only the supplement would show, the fitted logistic models, is named as open. A second reader or the user may decide this calls for a stop.
- **Equations lost:** the display equations of the Methods (window, feature vector, SVR model) were dropped when the JATS was flattened.
- **No code:** the paper links none. neuroqwerty.com offers only the key-logging software. The archive lists Python and notebook files in the dataset, but I did not open them, as the rules require.

**Claims:** 24 in all.
- 18 have quotes and 6 are marked `inferred` because their numbers appear only in Tables 1 to 3.
- 17 have statistics and all 24 have criteria.
- They cover:
  - the PD vs control nQi difference, adjusted and unadjusted, and the covariates being non-significant;
  - de-novo and early PD each vs controls;
  - AUCs for nQi, alternating tapping and single key tapping, and the three DeLong comparisons between them;
  - the cross-cohort AUCs (0.92 and 0.77) and the window-level AUC (0.79);
  - the Table 2 cut-offs;
  - mean tapping and UPDRS-III scores;
  - Table 3 cohort matching (three claims);
  - mean typing duration.

**Details left open, with the readings named:**
- **O1, v_de per window:** mean or median of the clipped overlaps.
- **O2, histogram normalization:** over all hold times in the window, or only those from 0 to 0.5 s.
- **O3, feature scaling:** raw features, or standardized on the training cohort.
- **O4, "normalized UPDRS":** divided by the maximum possible score, min-max scaled, or z-scored.
- **O5, Early-PD subjects' two typing sessions:** windows pooled, or the mean of the two session means.
- **O6, windows:** whether the 30-press minimum counts presses before or after the key filter. The first window starting at the first kept key press is a standard choice.
- **O7, bootstrap:** resampling the training windows follows the Methods. Sample size and seeds are standard choices.
- **O8, logistic regression p-value:** Wald test or likelihood-ratio test.
- **O9, AUC confidence interval:** DeLong or bootstrap.
- **Figure 2b controls:** all 43, or only the controls of the same cohort.
- **Generalized Youden index:** with or without the 43/42 prevalence weight.
- **Typing speed:** counted over all keys or only the kept keys.
- **Typing duration:** averaged per typing test or per subject.
- **Alternating tapping:** how Figure 3 handles the 9 subjects who lack the test is not said. The criterion leaves them out.

**Inconsistency in the paper:** the adjusted p-value for single key tapping is printed as 0.35 in the Results and 0.035 in Table 1. Both are recorded, and the criterion reports which one the result matches.

**Missing from the paper:**
- The supplement's models.
- Reference 35's definition of the generalized Youden index.
- The lost equations, most importantly how v_de is aggregated per window.
- The parameter-tuning set (7 PD, 18 controls) is not in the dataset. It is not needed because C = 0.094 and ε = 0.052 are given.
