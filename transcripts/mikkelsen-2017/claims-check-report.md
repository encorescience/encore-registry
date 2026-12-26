The claims file is ready for an attempt (`ready: true`), with several points still open, mainly Figure 6, which I could not fetch.

**Checker:** `claims/mikkelsen-2017.yaml: 22 claims, 19 quotes, 0 statistical values, 0 problems`

**Changes, by claim**
- **`abstract-kappa-range` (new):** the abstract's headline result, kappa in the range 0.5 to 0.8, had no claim. The abstract does not say which kappas it means, so the criterion uses the nine pooled values of Figure 4 and says why.
- **`sleep-quality-reports`:** the statement said all nine subjects fell asleep, but the quote and expected values did not. Both now do.
- **`cohort-of-30`:** the tolerance (0.45 to 0.55) admitted the paper's own nine-subject kappa of 0.45, so no rise at all could have passed. The value must now also be above the nine-subject kappa.
- **`rejected-electrodes`:** I added a likely origin for the paper's odd total of 72 ("eight ear-EEG channels" in nine subjects). I also noted that Figure 7 shows 14 markers above the threshold, as expected.
- **`fig5-subject-7`:** the statement now also gives the kappa as printed, 0.76482.
- **Header, O1:** Appendix B counts 31 Welch segments per epoch, but the stated settings give 29. This is now recorded.

The other claims are unchanged. Their numbers agree with the text and Table 2, and with Figures 3, 4, 5, 7 and 8, which I viewed again. The equation for the three derivations matches the article's XML.

**Still open**
- **Figure 6:** the publisher returned HTTP 503. I could not check the three `fig6-*` claims against it, including which class the 0.52 and 0.94 belong to.
- **References 15, 29 and 32:** they hold most feature definitions and the extrapolation procedure, but are not under `paper/` and were not read. The staging claims and `cohort-of-30` rest on them.
- **Rules the paper does not give:** the tests for "clearly separated", "very well" and "very low variation" are the file's own, and outcomes on them depend on that choice.
- **Two minor remarks without a claim:** ear-EEG stage signatures are not completely identical to scalp EEG, and the selected features depend on the subjects and partition. The paper gives no measure for either.

Nothing was committed or pushed, and I did not look at the dataset.
