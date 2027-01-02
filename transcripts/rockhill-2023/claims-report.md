I wrote `claims/rockhill-2023.yaml` with 34 claims. The quote checker passes it with 0 problems.

**Text read**
- I read the full text as served by PubMed Central (PMC9976588): main text, Methods, all figure legends and Table 1. The text cites no supplement.
- No PDF was supplied, so I could not look at any figure.
- I also read the paper's code, `github.com/alexrockhill/EMU_analysis`, at commit `588177d`. I did not look at the dataset's files.
- The paper names ds004085. The repository's match record says OpenNeuro redirects it to ds004473, and the code's README names ds004473.

**Claims**

| Field | Claims |
|---|---|
| Criterion | 34 |
| Quote | 32 |
| Inferred (numbers only in Table 1) | 2 |
| Expected values | 11 |
| Statistics | 2 |

All claims use the dataset's own data.

**Details the paper leaves open, with the readings named**
- **Contact set:** 925 or 979 contacts. The code drops 54 contacts as epileptogenic, which the paper never mentions.
- **Lobes:** label lists for sensorimotor, frontal and temporal, each in a narrower and a wider version.
- **Frequency bands:** the boxes in the code for Figure 9, or the bands in the abstract.
- **Reading the feature maps (Figures 8 and 11):** mean or peak of a region, judged on both the SVM and the cluster maps.
- **Contacts with a feature:** significant contacts only (Figure 10 legend), or all contacts (code).
- **CSP "important" or "effective" bands:** a fold-wise t-test at 0.01, or a score of at least 0.75. The paper supports neither directly.
- **Table 1:** which trials the mean response time covers, the accuracy denominator, and the step at which events are counted.
- **Words with no number or test:** "almost exact", "about as many", "almost all", "similar number", "smeared" and "not bimodal". Their thresholds or measures are mine and are marked as assumptions.

**Where the paper and code disagree**
- **Null for SVM coefficients:** the paper takes it per time-frequency point, while the code pools all points. The Methods and Results version is the main one, and the code's is a variant.
- **CSP score:** the paper calls it accuracy, but the code computes area under the ROC curve. I followed the code because the Methods do not define the score.

**Inconsistencies in the paper**
- The same t-test has df = 977 in the Results and 924 in the Figure 3 legend.
- Subject 5 has 12 missed trials but 291 events used, out of 300.

**Missing from the paper**
- **Values shown only in figures:** mean accuracies (Figure 3), contact counts per region (Figure 4d), CSP maps (Figure 6), accuracies of the example contacts (Figure 7) and the label table (Figure 10).
- **Numbers not given anywhere in the text:** which five patients showed CSP beta, and the counts from the bipolar rerun.

I left out the statement that patients' power spectra were similar, because it is a supporting remark with no measure. Comparisons with earlier literature are not tested either.
