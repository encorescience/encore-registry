I wrote `claims/matran-fernandez-2017.yaml`. The quote checker passes it: 26 claims, 26 quotes, 0 problems. Nothing is committed.

**Text read:** the version of record, open access, from Europe PMC (PMC5451058), in `paper/10.1371-journal.pone.0178498.txt`. It has the full main text, Methods, Tables 1 to 10 and the figure legends. The paper has no supplement and links no code. There was no PDF, so I did not see Figures 4 to 9.

**Counts:**
- **Claims:** 26, all with quotes.
- **Statistics:** 5 claims have them, 8 values in all.
- **Criteria:** all 26 claims have one.
- **Expected values:** 470. Most are the full cell sets of Tables 2 to 10.
- **Tolerances:** the stated SD where a table gives one, otherwise 10% of the value. Table 6 values near zero get at least 0.5 percentage points, and the 0% cells of Table 3 get 1 point; the file gives the reasons.

**Details the paper leaves open, and the readings named:**
- **Which epochs the ERP and Fig 5 use:** (a) the training set of one outer split, or (b) all lateral-target epochs.
- **What the N2pc peak-amplitude test compares:** (a) per epoch, the value at the grand-average peak latency; (b) per epoch, the minimum in 200 to 400 ms; (c) one peak per participant.
- **A misprint:** the text gives "p = 6.7e-8 for 5 vs 6 Hz", then says 5 and 6 Hz do not differ. Readings: (a) a misprint for 6 vs 10 Hz; (b) as printed.
- **Window for the latency peak:** (a) 200 to 400 ms, the paper's N2pc window; (b) 170 to 300 ms, the range the Introduction cites.
- **Fig 5 test, "for all samples in the interval":** (a) all sample values pooled; (b) one value per epoch.
- **Table 2 "two-sided paired Mann-Whitney U" test:** (a) Wilcoxon signed-rank; (b) Mann-Whitney U. The outer-loop value per participant is either the mean or the median over the 10 test sets.
- **Unnamed test of differences between rates:** Kruskal-Wallis, pairwise Mann-Whitney, or pairwise Wilcoxon signed-rank, Bonferroni over three pairs for the pairwise tests.
- **Units of delta:** absolute AUC difference or relative. The absolute reading reproduces Table 3's 15% and 1% from Table 2's rounded means, so it is the main reading.
- **Training data for the LDA combiners (LDA-cBCI and the cNN-BCI regressor):** outer-split training outputs or inner cross-validated outputs.
- **How the trial split is drawn for a group:** one split of the trials common to all members, or each member's own split.
- **The median in Tables 4 to 6:** over groups and splits pooled, or over groups' mean values.
- **Percent units in Tables 5 and 6:** absolute or relative change.
- **The Bonferroni family for the Kolmogorov-Smirnov tests:** the whole table, one method, or one row.
- **Targets in the correlation and slope (Tables 7 to 10):** lateral only, or all targets.
- **Which AUCs are on the Fig 6 axes:** inner-loop or outer-test.
- **Measures fixed here because the paper reports no test:** Spearman correlation for the Fig 6 surface, and the per-rate versus pooled reading of "top quartile".
- **Implementation settings not given:** the SVM C grid and the neural network training. A standard choice is made and the outcome rests on it.

**Missing from the paper:**
- The bold significance marks in Tables 5 and 6 are lost in the flattened text, and no PDF was supplied to recover them. For Table 6 the paper's prose only says "most" cells are significant, so that criterion uses "more than half".
- The equations in the Group-member selection and Theoretical analysis sections are missing from the text. I rebuilt the model in the Fig 7 claim from the prose and the legend, and the criterion says so.
