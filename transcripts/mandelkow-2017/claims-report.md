I wrote `claims/mandelkow-2017.yaml` with 35 claims. Every quote was found word for word, and the file passes the schema.

**Text read**
- I read the PubMed Central full text (PMC9881349): main text, Methods, the legends of Figures 1 to 8 and Table 1.
- No PDF was supplied, so I saw no figures.
- The paper links no code. I read only the dataset's title and README on OpenNeuro.

**Counts:** all 35 claims have a quote and a criterion, 2 have statistics, and 2 have expected values (3 numbers in total).

**Checker:** it exits non-zero on two p-values, which I confirmed by reading:
- **p < 0.01** is printed as "<1%".
- **p < 1e-10** is printed as "≪1010". I read this as 10^-10 with the minus sign lost; the PDF should confirm it.

**Missing from the paper**
- **Supplement:** Sup. Figs. 9 to 15 were not supplied. I went ahead because the main findings rest on Figures 1 to 8 and the Methods.
    - Five claims rest on the main-text sentence alone: the two `supfig10-*` claims, `supfig11-*`, `supfig14-*` and `supfig15-*`.
    - The classifier comparison, the Gaussian Naive Bayes (GNB) claim and the small functional ROI (fROI) claims rest on it in part.
- **Mandelkow et al. (2016):** the paper cites this for the fuller classification method. It was not supplied and could settle several open details.

**Open details shared by many claims**

| Detail | Readings named |
|---|---|
| Runs and movie | one movie per subject, or each movie analysed alone and averaged; all runs, or the first 8 |
| Runs in the F-statistic that selects voxels | all runs, or training runs only |
| PCA fit | training runs, or all runs |
| Z-score and regression span | movie volumes, or whole run |
| Bootstrap unit | runs, or subjects |
| Smoothing levels and fROI sizes | the levels the text names; powers of two |

**Open details in single claims** (readings are in each criterion)
- **Measures:** maximum tSNR, the reference and unit of smoothing loss, the GNB variance, the similarity of temporal components, and how gaze axes are combined.
- **Conditions:** smoothing in Figure 4, the classifier in Sup. Fig. 10, and the classifier settings behind the gaze, motion and cross-movie claims.
- **Regions:** the borders of visual cortex.
- **Motion claim:** this is a claim of absence, so it has one test. The 1% level is taken from the paper's other tests.

**Bounds I set:** the paper gives no number for "almost everywhere", "broad", "remained similar", "close to chance" or "tended to". Those criteria use a bound I chose and say so, so the second reader should look at them first.

**Left out:** "rarely more than one focus of attention" has no claim, because the paper gives neither a method nor a number for it.
