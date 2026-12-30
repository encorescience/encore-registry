I wrote `claims/jeong-2026.yaml` with 43 claims from the full paper. The quote checker reports 0 problems when Supplementary File 1 is checked alongside the main text. Against the main text alone it flags two p-values, 0.008 and 0.701, which appear only in that supplement.

**Text read**
- **Paper:** the version of record (PMC12768408), with Results, Methods, Discussion and all legends, plus Supplementary File 1. No PDF or images were supplied, so values shown only in figures were not read.
- **Code:** `knowblesse/Lobster` at 2b74d2c. Three helper functions deleted from the repository were read from its history. I did not open the derived data files in that repository, or any Dryad data.

**Counts**

| Item | Claims |
|---|---|
| Total | 43 |
| With a quote | 43 |
| With statistics | 26 (56 entries) |
| With expected values | 20 |
| With a criterion | 43 |

**Details the paper leaves open, with the readings named**
- **Head entry:** first lick (the code) or beam break.
- **Avoidance and escape percentages:** which sessions, and whether trials are pooled or session rates averaged.
- **Pre-surgery behaviour:** mean or median, exact or approximate p, the number of Dunn comparisons, and how the two rats that made no approach in Lob2 were entered.
- **Withdrawal-time clock:** starts at the first lick or the first beam break.
- **Linear model outcome:** mean absolute or mean squared error.
- **Equalised data:** drawn with or without replacement.
- **Non-navigational behaviour:** what the 20% rule means, and which time bins the full-data regressor is scored on.
- **PCA:** all components or the first two; mean or median distance.
- **Clustering:** weighted or unweighted averaging of merged units; the code's average linkage is a variant.
- **Peak width and run-and-stop speed:** the zero level for half maximum, and how speed is smoothed.
- **Unit importance:** what is shuffled, what the 20% removal is compared with, and how the "1% of outliers" is chosen.
- **"Over 80% of units" (Discussion):** three readings of a distance-encoding unit.

**Missing from the paper**
- **No test or measure given:** single-unit place fields, the absence of a 3 s withdrawal peak, run-and-stop responses, clustering robustness, and importance by unit type. Where I had to supply a threshold, the criterion says so. The place-field claim may end up blocked.
- **Zone boundaries and most network settings:** these come only from the code. The code also stops training using the test fold.

**Inconsistencies in the paper, noted in the file**
- The two chi-square values for Type 1 and Type 2 units appear swapped: the printed counts give 34.85 for Type 1 and 18.07 for Type 2.
- The Figure 3D and 3E legends say N = 40, but the text uses 21 sessions.
- Text and legend name different tests for Figure 7C and Figure 4-figure supplement 1.
- The Figure 6D legend contradicts itself about Type 2 units.
- Supplementary File 1 prints the same t value with two different p-values.
- The Methods set the responsive-unit threshold at 3 sigma; the code uses 4. The file follows the Methods.
