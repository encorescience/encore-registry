`claims/alatorre-cruz-2022.yaml` is written with 28 claims, and the quote checker reports 0 problems. The other untracked names in `git status` (`.bashrc`, `.vscode`, `scripts` and similar) are not files I made. They look like sandbox placeholders and should not be committed.

**Text read**
- I read the full text as served by PubMed Central (PMC8960456), including the Methods, legends and Tables 1 to 4.
- The paper cites no supplement and links no analysis code.
- No PDF was supplied, so I did not see the figures. Every number in the file is printed in the text or a table.
- I did not look at the dataset or its archive page.

**Claims**

| Total | With quote | Inferred | With statistics | With expected values | With criterion |
|---|---|---|---|---|---|
| 28 | 27 | 1 (Table 4 null results) | 20 | 18 | 28 |

**Details the paper leaves open, and the readings named**
- **ERP windows:** either the printed ranges are the measurement windows (best supported), or they only bound a search on the collapsed average.
- **Peak latency:** found per sensor then averaged, or found on the region's average waveform.
- **FDR correction:** the set of tests corrected together is not defined. The printed ERP p-values are the uncorrected ones.
    - Positive ERP claims are judged on uncorrected p, with FDR shown beside.
    - ERP claims of no difference use FDR over the regions of one component, measure and effect, as an assumption.
- **K-means inputs:** raw or z-scored, with accuracy as a percentage or arcsine transformed.
- **Response times:** correct trials only, or all answered trials. For accuracy, a missing response counts as not correct, with answered trials only as a variant.
- **Post hoc family for Tukey's test:** within each skill level, or all four groups.
- **Accepted segment count:** before or after keeping correct trials only.
- **Mean CAS (arithmetic pre-test) scores:** over participants, or marginal means.
- **sLORETA:** window mean or each time frame, and untransformed or log-transformed values.
- **No reading possible:** ICA components and segments were rejected by eye, so any automatic substitute is an assumption.

**Missing or inconsistent in the paper**
- **Central N400 latency:** the printed means (obese 431.0 ms, non-obese 404.81 ms) contradict the sentence, the legend and Cohen's d. The claim follows those three and gives no expected values.
- **Source analysis:** the promised MNI coordinates are not printed. The result has p = 0.05 against a threshold of p < 0.05.
- **Table 3:** one accuracy value (1.86) is impossible under the arcsine transform.
- **Sex and accepted-segment tests:** the chi-squared values for sex, and the t for subtraction segments, do not match their printed p-values.
- **High-skill N400 difference:** its direction is not printed. The F values fit only if it is opposite to the low-skill one.
- **Missing psychometric data:** the degrees of freedom imply one participant without the trail making (TM) test and two without the WRAT-4. The paper does not say who.
