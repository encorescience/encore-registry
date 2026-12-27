I wrote `claims/willmore-2010.yaml` with 33 claims, and `tools/claims_check.py` reports 0 problems. A second reader has not checked it yet.

**Text read**
- I read the version of record (the PubMed Central page as text): main text, Methods, legends and Table 1. It cites no supplement and links no code.
- I read the data set description only to see what the data set holds.

**Counts**

| Item | Claims |
|---|---|
| Quote | 33 |
| Statistics | 14 (20 p-values) |
| Expected values | 12 |
| Criterion | 33 |

**Missing from the paper text**
- **Figures:** no PDF was supplied, so I saw no figures.
- **Equations:** all displayed equations are missing, including the definition of the excitation index E (Figure 6 inset). I reconstructed E from its legend ("contrast ratio" of summed weights) and the form of index C. A second reader should check it against the PDF.
- **Example cells:** the text does not name the cells in Figures 5 and 9, so three claims about them may only be testable as existence, or not at all. The Figure 9 selectivity claim has a cluster comparison as its main reading.
- **Cited methods:** the explainable-variance formula is only cited (David and Gallant, 2005), and I did not read that paper.

**V1 data:** the description says this data set holds V2 cells and that V1 cells are in CRCNS pvc-4. The paper does not say its 46 V1 neurons are those, and most of the main claims compare V1 with V2.

**Details left open, with readings named in the file**
- **Model fitting:**
  - how images map to the 27 x 27 grid, and the wavelet coefficient without an orientation
  - 10 or 11 time lags
  - how the reserved 10% subsets are formed, and the stopping rule
  - one fit or the jackknife mean, and which lags are summed
- **Prediction score:** mean or median, squared or plain correlation, and which validation data.
- **Clustering:** how vectors are reshuffled, how the primary wavelet is chosen, whether the coarsest wavelets count as inside the receptive field, and how the subcluster test is done.
- **Alternative models:** threshold before or after rectification, how the logistic model was fitted, and whether the contrast weight counts in E. Center-surround filter sizes are also open, but no readings are named; the simplest choice is a stated assumption.
- **No test or measure given:** differences between animals, Figures 7, 8, 9 and 10, subcluster A2 tuning, channel dominance and counts, and the diversity of suppression. These criteria rest on assumptions, marked in most of them.

**Inconsistencies in the paper, noted in the file**
- The Figure 4 chi-square gives n = 139, but the sample is 142. The paper's counts give 15.84, or 14.44 with continuity correction, against the printed 15.19.
- The text says p < 0.01 where Table 1 prints p = 0.014.
- The Table 1 legend says "seven" alternative models, but the table lists nine.
- The text says no spatial model predicts better, but Table 1 gives 0.31 against 0.30 for one in V2.

**Tolerances:** 10% throughout, except median and jackknife-mean E values, which use the paper's jackknife SEMs (0.073 in V1, 0.064 in V2). I carried those over to the alternative models, for which the paper gives none.
