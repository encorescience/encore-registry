I wrote `claims/trepka-2022.yaml`. All 42 quotes match the text word for word, and the file passes the schema. The quote checker still reports 5 problems. These are all p-values from Table 1, which the paper prints as "4.00*10 –5", a form the checker can't parse. I read each one against the table and they match.

**Text read**
- **Paper:** the version of record from PubMed Central (PMC9662816), with Methods, Tables 1 and 2 and the figure supplement legends. The paper cites no other supplement.
- **Code:** the paper's GitHub repository at its archived commit 39dda9d, including the outputs printed in its figure notebook. I did not fetch its `.mat` result files or look at the dataset's files.

**Counts:** 43 claims. 42 have quotes and 1 is marked inferred (the distance effects in Table 1). 17 have statistics, 26 have expected values and all 43 have criteria.

**Details the paper leaves open, with readings named**

| Detail | Readings |
|---|---|
| Which neurons count as "visually responsive" | stored flag; at least 3 spikes/s |
| Modulation ratio (F1/F0) | stored value; computed from the Methods |
| Trials and window for signal correlation | all trials to trial end (code); all trials, 1 s; preferred spatial frequency only |
| Outlier removal in the peak lag regression | none; by efficacy; by lag |
| "Highest" against "uncorrelated" pairs | top bin over bin nearest zero; top over lowest bin; fitted line |
| CCGs entering the median efficacies | one direction per pair; both |
| Expected counts, simple-complex test | equal; proportional to class size |
| Pairs used for the input layer distances | significant only; all recorded |
| Width for the "under 5 ms" rule | code width; bin count; interpolated |
| What the 20% spike overlap is a share of | the neuron with fewer spikes; either neuron; both together |
| Shared preferred orientation (Fig. 3a) | peak of the averaged tuning; most frequent preference |

- **Rule I set myself:** the paper gives no measure for the Figure 3a alignment, so the 30-degree limit and "more than half of neurons" are mine. The criterion says so.
- **No reading possible:** nothing defines what counts as a waveform measurement (mean 4.52 per neuron). That claim needs stored counts.
- **MATLAB t-SNE:** a substitute, if one is needed, is to be recorded as a deviation.

**Problems in the paper or code, noted in the criteria**
- The code draws the lag axis mirrored relative to the Methods formula, which could swap forward and reverse classes. The criteria follow the Methods and show the mirrored version as a variant.
- One chi-squared test in the code uses doubled expected counts, so it can come out significant even when the counts are equal.
- Troughs are called about 40 times rarer than peaks, but Table 2 gives 75 times.
- The paper reports 5,122 matched pairs, but 10,246 CCGs give 5,123.

**Missing:** no PDF or figure images were supplied. The class percentages in Figure 4c and the bar heights in Figures 5d, 6 and 7 are therefore not used as expected values. The slopes for Figure 3c to 3f come from the panels stored in the code notebook, and each criterion says so.
