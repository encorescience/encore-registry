I've checked and corrected `claims/herman-2020.yaml` and marked it ready for an attempt. Nothing is committed.

**Checker:** `claims/herman-2020.yaml: 25 claims, 25 quotes, 81 statistical values, 0 problems` (it was 75 values before I added three intervals).

**Changes, by claim:**
- **Opening comment:**
  - For Figure 1 the paper names cue-contra and cue-ipsi relative to the inactivated SC, not the caudate. The comment now says so.
  - The Methods define a significant ROC area in a way that, taken literally, cannot work: the interval comes from shuffling the labels, which centres it near 0.5, yet it must exclude 0.5. The Figure 2C legend calls the same intervals "bootstrapped". The file had quietly picked one reading. Both readings are now named and used in every criterion that counts significant ROC areas.
- **fig2abcd-example-same-side:** the criterion required ten epoch results to match, but the text states only nine (epoch 5 before is not given). It now judges the nine.
- **fig2efgh-example-opposite-side:** requiring every epoch's ROC area to move closer to 0.5 went beyond "weaker cue-ipsi preferences". It now uses the across-epoch ROC area shown in Figure 2G and 2H.
- **fig3s1-no-epoch-dependence:** the statement limited prevalence to continuously isolated neurons. The figure shows the independent subpopulation, and the Methods test all four models. Statement and criterion now cover both, plus the epoch by state interaction the Methods report.
- **fig3ab, fig4-independent-proportions, fig3s1gh:** these now run under both ROC interval readings.
- **fig4-logistic-same-side and fig4-logistic-opposite-side:** the paper implies eight coefficients but not which eight. A second reading (epoch as one numeric term, full factorial) is now named; it fits the single epoch tStat per model and the reported epoch by state interaction. The opposite-side criterion now also judges the epoch term, which its statement claims.
- **methods-opposite-side-mean-skew:** added the two skewness intervals, which were used for the tolerances but missing from the statistics.
- **fig4s3-not-microsaccades:** the detection thresholds come from outside the paper. The criterion now says so.
- **fig3s1ip-population-rates-unchanged:** added the missing opposite-side continuously isolated "during" interval. Also added the coefficient counts the paper's degrees of freedom imply (163 and 65) as a check on the assumed model.
- **fig6-same-side-classifier:** the statement now includes the significant result that cue-side errors rose more than epoch errors.
- **methods-bdt-best-classifier:** the criterion required the during rate to fall in all 13 sessions, which the paper never claims (opposite-side rates rose from 71% to 72%). It is now limited to the two datasets where naive Bayes wins. "Significantly" was added to the statement, as printed.

The file's other numbers check out: 0.6928 is the uncorrected chi-square, the Figure 3 counts give 26.77 and 11.76 against the printed 27.94 and 9.38, and F = 0.9 gives p = 0.46 against the printed 0.98.

**Still open** (all recorded under `checks`):
- **Garbled signs:** three p-value relation signs are lost in the text. I recorded them as "<", which the surrounding wording supports.
- **Unstated methods:** the paper does not give the epoch windows, the per-trial rate window, the form of the bootstrap test on the stable-distribution fits, the Figure 5 skewness measure, which interactions the firing-rate model includes, the classifier hyperparameter search, or the microsaccade threshold. Each criterion names the readings it allows.
- **Absence claims on an open model:** two absence claims (fig4-logistic-opposite-side and fig3s1-no-epoch-dependence) rest on the logistic model the paper leaves open, so they are judged under both readings.
- **File's own thresholds:** the pass rules for fig1e and fig1g (more than half of sessions, mean change) are the file's own; the paper gives no threshold for "increased" or "little change" in false-alarm rate.
- **No claim:** the logistic regressions on the continuously isolated subpopulation and on microsaccade-free trials. They only support findings that already have claims.

**Ready:** yes. The file covers the paper's main findings, and nothing in it comes from outside the paper apart from the microsaccade threshold readings, which are labelled as such.
