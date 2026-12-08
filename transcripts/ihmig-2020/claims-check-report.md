I checked `claims/ihmig-2020.yaml` against the paper and made five changes. The file is ready for an attempt, with four problems left open and recorded in the file.

**Checker result:** before my edits, `claims/ihmig-2020.yaml: 24 claims, 16 quotes, 0 statistical values, 0 problems`. After them, `claims/ihmig-2020.yaml: 25 claims, 17 quotes, 0 statistical values, 0 problems`.

Every expected value matches Tables 1, 3, 4 and 5 and the paragraphs on Figs 6 and 7. The sources point at the right places. The file has no statistics entries, which is correct because the paper reports no tests. The label rules, features, classifier settings and the reading of THR/TMR/TLR as recall all match the Methods.

**Changes, by claim:**
- **Opening comment (Bagged Trees):** the Methods print "subspace dimension = 1", and the two listed readings did not include taking that literally. I added reading (c): one feature drawn at each split.
- **table4-sb-60s-svm:** the paper does not say how the three classes are coded for the SVM, and this could change the result. I named it as open, with two readings: one-against-one (the MATLAB default) and one-against-all.
- **kappa-bands:** removed a 0.02 margin above 0.60 that the paper does not give. The three-level band now ends below 0.61, where Landis and Koch's substantial band starts. I also marked the ranking test as this file's own reading of "consistent trend".
- **two-level-above-three-level:** the old criterion trained models for eight settings the paper never reports, such as HR2 two-level and EDA2 three-level. I replaced it with the paper's own comparison: in each window length, every three-level accuracy (Table 4) must be below every two-level accuracy (Table 3). I listed the twelve table-row claims under `depends_on`.
- **literature-comparison (new):** the comparison with related work (Discussion, Table 6, Conclusion) had no claim. I added one for coverage; it adds no test of its own.

**Open (recorded in `checks`):**
- **bagged-trees-most-suitable:** the paper's selection cannot be redone. It used 19 feature combinations and 18 model variations that are not listed, and it gives no numeric rule for "balanced" class rates. The current criterion is the first reader's stand-in, not the paper's method.
- **relevant-features:** the paper does not say how relevance was judged. The rule for counting it and the thresholds in the criterion were written by the first reader.
- **sb-comparable-to-hr:** the thresholds for "comparable" (within 5 points, or within 10%) are not from the paper. The criterion also judges on accuracy alone, while the paper speaks of performance measures in general.
- **General:** there was no PDF, so the figures were not seen and the ROC values come from the Results text. The Table 1 counts fall 1 to 12 short of the expected window counts, and the paper does not say why.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.
