**Checker:** `claims/mazor-2020.yaml: 38 claims, 38 quotes, 46 statistical values, 0 problems` (37 claims before my changes).

**Ready:** yes, `ready: true` is recorded under `checks`.

I checked the claims against the full text, the code (300b454), the pre-registration, the authors' pre-registered results and MetaLabCore (5b540b3). I opened no data files and saw no figures. The statements, printed statistics, expected values and tolerances I compared with the text agreed with it, except the sample sizes under `switch-against-repeat`.

**Changes by claim**
- **`quadratic-similar-for-yes-and-no` (new):** the Discussion says "yes" and "no" responses had similar quadratic profiles, and the paper uses this against the signal detection model. No claim covered it. The test comes from `compareCoefs.m`.
- **`metacognitive-efficiency-uncorrelated`:** the criterion did not say which reading decides, or what one significant correlation would mean. Both are now set.
- **`switch-against-repeat`:** the sample size was given as 35 as if printed; it now says it is not printed.
- **`cross-classification-visibility`:** Bonferroni is now marked as a choice, since the paper only says "family-wise error". One-tailed and two-tailed are listed as readings.
- **`model-dynamic-criterion`:** added that detection bins are taken separately for "yes" and "no". The code's signed ratio is now a variant.

**Changes to the opening comment**
- **M6:** the contrast between the two discrimination responses was missing, and `confidence-linear-no-interaction-rois` needs it.
- **O1:** the code applies the 80% confidence rule to the last run only; added as a variant.
- **O5:** corrected an error. Orthogonalization leaves the last dummy's beta unchanged, not the first's.
- **Disagreements:** the authors' pre-registered results say no region survived correction in the cross-classification, against Appendix 8.

**Still open**
- Neither the paper nor the code gives the repeat/switch model, the zROC fit, the physiological regressors or the atlas mask thresholds. The listed readings stand.
- Appendix 8 prints t(29), but the run counts give 29 participants, so 28 degrees of freedom.
- Appendix 3 does not name its correction or which ROIs it covers.
- For `confidence-linear-rois`, the authors' own value for the ventral striatum is p = 0.093. Reading (a) may therefore fail there.

Nothing was committed or pushed.
