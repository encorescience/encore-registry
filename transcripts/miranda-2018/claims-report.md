I wrote `claims/miranda-2018.yaml`, and the quote checker passes it: 19 claims, 19 quotes, 60 statistical values, 0 problems. Nothing is committed.

**Text read:** the version of record (Europe PMC JATS, PMC6110807) with its Results, legends, Methods and Table 1, plus the Supplementary Information (Tables S1 to S5, Figures S1 to S5). I read Equations 1 to 6 from the PDF, and Tables 1 and S1 by rendering the PDF pages, because the flattened text loses their layout. The paper links no code ("available upon request"), so no repository was read and every method comes from the text.

**Claims:**
- 19 claims, all quoted, none inferred.
- 6 claims carry statistics: Friedman (1), Conover tests for "1D without targets" against each other task (12), one-sample t-tests with 95% intervals (12), Wilcoxon tests from Table S2 (9), Friedman tests from Table S3 (2).
- 18 claims have expected values. For the mean ± SD results, the tolerance is the paper's SD.
- All 19 have criteria.
- The noise-robustness claim (Figures S1 to S3) is `data: elsewhere`: it is a simulation whose code is not public.

**Details the paper leaves open, and the readings named:**
- **Filter design:** only the 10 Hz cut-off is given. Readings: zero-phase Butterworth of order 4 or order 2.
- **Velocity estimate:** central difference as the standard choice; forward difference as a variant.
- **Marker:** pen tip or hand marker for the random 3D movements. Laboratory coordinates, with positions relative to the sternum as a variant.
- **1 cm/s velocity threshold:** applied to the element's mean speed or to its peak speed.
- **Per-subject shape correlation:** mean or median of the per-element correlations.
- **Units of K:** D in m, cm or mm. K depends on this; its coefficient of variation does not.
- **Reference value in Table S4:** 0.66 (the table header) or 2/3 (the Methods).
- **Paired units in Tables S2 and S3:** not described. The W and Z values imply 20 pairs, not 10 subjects. Readings: 20 time points of the pooled mean profile, or of per-subject profiles averaged. This claim may end up blocked as underspecified.
- **Representative subject in Figures 1 to 5:** not named, so every subject is tested.

**Thresholds I set myself:** the paper gives no measure for "most" intervals including 2/3, for "very close", or for "very large" variability. I took these thresholds from Table S4 and Table 1 and marked each as the reader's choice.

**Inconsistencies in the paper, recorded in the file:**
- The ellipse K is 0.43 in the Results but 4.43 in Table 1. The Table S5 column averages to 0.433, so I used 0.43.
- The Harvard capitals K is "7.42" in the Results and 7.42E-3 in the tables. I used 7.42E-3.
- The Friedman test is reported with 13 degrees of freedom, but Table S1 compares 13 tasks, which gives 12.
- In Table S2, the p-values of the two Boston rows match each other's Z values, and the same is true of the two Harvard rows.

**Missing:** the analysis and simulation code is not public. Apart from that, no part of the text, Methods or supplement that a claim needed was missing.

To read the table pages I installed PyMuPDF in a temporary venv under `$TMPDIR`; nothing in the repository depends on it.
