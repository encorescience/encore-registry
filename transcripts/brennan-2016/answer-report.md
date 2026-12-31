All three questions on `brennan-2016` are answered, and the claims file changed for each. `tools/claims_check.py` finds 0 problems (25 claims, 25 quotes, 24 statistical values).

All three ask the same thing. The criterion of `fig4-cfg-surprisal-all-rois` said "Only the syntactic predictors are orthogonalised". The paper says "We orthogonalize all syntactic predictors against this baseline" and never says how word frequency and prosodic breaks were treated. I removed "Only" and added two readings to its point (4):
- **(a)** Word frequency and prosodic breaks were not made orthogonal to Word Rate. The paper's wording favours this one.
- **(b)** Both were made orthogonal to Word Rate. The paper's r of -0.54 bears on this but does not settle it, because the paper does not say how word frequency was built or centred.

| Question | Claims file changed | Answer |
|---|---|---|
| `predictor-correlations` | Yes, criterion | The two readings now apply to the correlation with word frequency, and all six values must agree under one combination of readings. |
| `table1-roi-timecourse-counts` | Yes, criterion | The two readings now apply to the localizer that includes the other non-syntactic predictors; the localizer with Word Rate alone is unaffected. |
| `fig5-word-rate-localizer` | Yes, criterion | The choice is now listed as open point (4), because it changes what the Word Rate effect measures. |

No statement, source, quote, expected value or statistic changed.

**For the author run:** the `why` of the `fig5-word-rate-localizer` question says its outcome goes from not reproduced to reproduced under (b). A match under (b) alone does not settle that claim. Where the readings disagree, the author adopts the better supported one as an assumption and shows both (Author, step 1.6). The questions quoted results from the data, but I decided from the paper's text only. The paper's authors could settle which reading is right.
