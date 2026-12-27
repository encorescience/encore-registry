I wrote `claims/jamshidi-2025.yaml` with 16 claims. The quote checker reports 0 problems, and nothing is committed.

## Text read
- **Paper:** the published open-access article (PMC12719220), including the Methods and all three supplements. The text file drops the equations of Supplement 3, so I recovered their symbols from the images in the docx.
- **Paper's own code:** not found. The lab's Datasets page has no entry for this paper.
- **Earlier code:** that page does link the code of the 2020 LEAPD paper, which the supplement cites for the method. I read only its source files, not its recordings. It settles the zero-phase filtering, the distance formula and the range of hyperplane dimensions. Where it differs from this paper's Methods, it is named as a variant.

## Counts

| | Claims |
|---|---|
| Total | 16 |
| With quotes | 16 |
| With statistics | 4 (12 p-values) |
| With criteria | 16 |
| With expected values | 13 |

## Details left open, and the readings named
- **Which 22 living patients form the 44, and which 30 form the training set:** the dataset's own marking if there is one, otherwise random draws.
- **Search grid steps and low cutoffs:** 0.1 to 0.5 Hz, or the same plus 1 Hz and up.
- **"Centered by subtracting their mean":** the group mean, or each vector's own mean first.
- **Two-minute segment:** the recording as deposited, or its first 120 s.
- **Artifact handling:** no settings are given, so the signals are used as deposited.
- **Truncation hyperplanes:** full-length data from the other 43 subjects, from all 44, or rebuilt from truncated data. Cutting before or after filtering is also open.
- **Out-of-sample tuples:** the reported ones, or searched again on each training set. With random splits, the reported ones are not strictly out of sample.
- **Out-of-sample AUC:** over 7 deceased and 57 living, or the mean over the 7-vs-7 draws.
- **"Virtually unchanged" correlations:** the top five channels, or all 59. The 10% bound is the registry's.
- **Accuracy of the strongly correlating channels:** at the tuples chosen for accuracy, or those chosen for correlation.
- **Tuples behind the five-channel correlations:** searched again, or those of Table A2.

The rules for summarising random draws, the number of draws and the thresholds for partial reproduction are mine, not the paper's.

## Missing from the paper
- Subject lists for the 44 and the 30, and how the five channels were chosen.
- Adjusted correlation values, and p-values for the out-of-sample correlations.
- The figures were not supplied, so the truncation accuracies of CP4, PO4 and P2 were not read.
- **Dataset limit:** the archive's description says only the living or deceased label is shared. The three clinical claims and six time-to-death claims may therefore not be testable.

## Inconsistencies recorded in the file
- The lowest accuracy is 93.33% in the text and 93.182% in Table A1. Only the second is possible with 44 subjects.
- P6 has 100% accuracy in the text and 95.455% in Table A1.
- PO4 is called a top-five channel but has 95.455% in Table A1.
- The Hoehn-Yahr and LEDD values differ between Table 1 and the text.
- Mortality is called "3-year", but the median time to death is 45 months.
- The p-value for F4 is larger than for AFz, although its correlation is stronger.
