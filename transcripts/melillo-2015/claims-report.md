I stopped without writing `claims/melillo-2015.yaml`. The paper's two supplements are missing, and the results depend on both.

**Text read:** the version of record, from Europe PMC (PMC4368686, open-access JATS), in `paper/10.1371-journal.pone.0118504.txt`. It has the main text, Methods, Tables 1 to 4 and the legends for Figures 1 to 3. There is no PDF in `paper/`. The paper links no analysis code; ref. 43 is an in-house MATLAB HRV program with no repository given.

**What is missing:** the text has only the titles and "(DOCX)" placeholders for the two supplements:
- **S1 Appendix, "Nonlinear HRV measurements":** the Methods send readers here for how the nonlinear features are computed. These are correlation dimension, sample and approximate entropy, recurrence plot measures, DFA and Poincaré. Two of them, correlation dimension and sample entropy, are the top-ranked features in Figure 1 and the chi-squared ranking. They also drive the decision rules in Figure 3. Settings such as embedding dimension, tolerance and recurrence threshold could change those values.
- **S2 Appendix, "Data-mining methods":** the Methods say "More details about the algorithms and the optimal parameter choice could be found in S2 Appendix." The classifier results in Tables 2 and 3 depend on it, including the headline random forest result of 85.7% accuracy, 71.4% sensitivity and 87.8% specificity. It is also the only place for the parameter search grid and the implementation, which the parameter names suggest is Weka.

Without these, the criteria for the feature selection, feature importance, cross-validation and hold-out claims would have to invent the methods. The protocol does not allow that.

**Claims written:** none, so there are no quotes, statistics or criteria and the quote checker was not run.

To go ahead, add both DOCX supplements (S1 and S2 Appendix of doi:10.1371/journal.pone.0118504, from PLOS or Europe PMC) to `paper/` as text, then rerun the reader. Once they are there, I would expect claims on:
- Table 1: no baseline differences between groups.
- The feature selection subsets.
- Figure 1: the random forest importance ranking.
- Table 2: 10-fold cross-validation performance.
- Table 3: the hold-out performance.
- Table 4 and Figure 2: echographic parameters against HRV.
- Figure 3: the AdaBoost decision tree rules.

**Open details already visible in the main text, for the next reader:**
- The 60/40 split is not stratified and has no seed.
- The 5-minute daytime segment is chosen at random, with no seed and no definition of "daytime".
- The QRS detector (ref. 29) has no version.
- The LF threshold in Figure 3 is 0.001 s² in the legend and 0.011 s² in the Results text.
- The Table 3 subtotals imply about 56 test subjects (7 high-risk, 49 low-risk), which should be checked against 40% of 139.
