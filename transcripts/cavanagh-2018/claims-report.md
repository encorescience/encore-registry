I wrote `claims/cavanagh-2018.yaml`. The quote checker reports 0 problems, and I did not commit or push.

**Text read**
- I read the accepted author manuscript (PMC5999543): main text, Methods, Table 1 and figure legends. It cites no supplement.
- I read the paper's analysis scripts from the PRED+CT website (tool t001, files dated 2017, no version or commit).
- I opened no recordings, `.mat` files or spreadsheets. On the archive I read only the title and README text.
- That README says the dataset's own code folder also holds "code to re-create the paper". I left it unopened because it is part of the dataset.

**Claims:** 35 in total.

| Field | Claims |
|---|---|
| Quote | 35 |
| Criterion | 35 |
| Statistics | 7 |
| Expected values | 7 |

**Details the paper leaves open** (O1 to O9 in the file)

| Detail | Readings named |
|---|---|
| Blink components (the authors chose them by eye) | match to the eye channel (VEOG), or to a frontopolar template |
| Sign of the change over trials | first minus last (Methods, code), or last minus first (Figure 2 legend, wording of the Results) |
| FFT feature | absolute value (code), or its square ("power") |
| Correlation with classifier confidence | Spearman, or Pearson |
| Difference between thirds for classification | difference of spectra, spectrum of trial differences, or spectrum of the averaged difference |
| Rules fixed in the file, not run as alternatives | first 50 FFT coefficients; absolute confidence; trials in time order; "frontal midline" read at Fz and FCz |

Single criteria name further readings, such as what the target-count percentages are of, and which electrodes the standard and target habituation tests used. Words like "specific to" and "similarly" have no rule in the paper, so those thresholds are mine and are described as such.

**The sign matters most.** The direction of the main habituation finding depends on it. Direction claims are judged on the paper's words. For three of the main direction claims, a significant effect of the opposite sign counts as partially reproduced.

**Where Methods and code disagree**
- The main result follows the Methods, with the code as a variant. This covers the P3a measure, wavelet width, number of permutations, and paired tests between separate groups.
- For Figure 1 targets, the legend's electrode is used over the code's.
- The code also leaves trials shuffled before splitting them into thirds for some people.

**Missing from what I had**
- **Figures:** there was no PDF or image, so values shown only in figures are absent. These include accuracies other than 82%, the correlations in Figures 5C and 6C, and the significance bars.
- **Code:** the scripts lack the confidence correlations, and the classification of the first and middle thirds and of the difference.
- **Cluster p values:** the paper prints none for its permutation tests.
