I wrote `claims/miltiadous-2021.yaml` with 15 claims, and the quote checker reports 0 problems. Nothing was committed or pushed.

**Text read**
- I read the open access full text from Europe PMC (PMC8391578), including the Methods and Tables 1 to 5. The paper names no supplement and links no code.
- The stored text drops Equations 1 to 4 and both figures, so I read those from the same article at Europe PMC and PubMed Central. They show that the SD uses divisor N, and that band energy is an FFT spectrum average.

**Counts**

| Item | Claims |
|---|---|
| Total | 15 |
| With a quote | 13 |
| Marked `inferred` (numbers only in Tables 2 and 4) | 2 |
| With statistics (the paper reports no test, p-value or interval) | 0 |
| With a criterion | 15 |
| With expected values | 11 |

**Details the paper leaves open, with the readings named**
- **Montage:** the 17 channels are not listed. Readings are 16 lateral plus Fz-Cz, 16 lateral plus Cz-Pz, or all 18.
- **Artifact removal:** no rule is given. Readings are to remove segments marked in the files, or to use the recordings as deposited.
- **Band energy:** FFT amplitude average, FFT power average, or energy after band-pass filtering.
- **Random forest "maxFolds = 8":** Weka documents no option by that name. Readings are maximum depth, backfitting folds, or J48's pruning folds.
- **ANN, SVM, Naive Bayes and kNN settings:** none are given, not even k. Weka's defaults are used as an assumption, with k = 3 and 5 as variants.
- **Leave-one-patient-out pairing:** all pairs, one iteration per patient, or one per participant of the smaller class.
- **Averaging of sensitivity and specificity (Table 4):** per iteration, or from summed counts.
- **Positive class for AD/FTD:** AD or FTD.
- **Epoch length choice:** the paper does not say which results decided it, so three readings are named.
- **"Most FTD cases" classified as AD:** by epochs, by participants, or as a relative tendency.

The paper sets no bounds for "low", "far above" or "almost all". The cut-offs in those criteria are mine, set from its tables, so the second reader should check them.

**Missing from the paper**
- **Participant identifiers:** only Table 1's group summaries and the recording lengths could link the 28 participants to a larger dataset. All the accuracy claims rest on those 28.
- **Epoch lengths:** no accuracies are given for the 2 s and 10 s epochs.
- **FTD called AD:** no numbers support this tendency.

**Inconsistencies in the paper, noted in the file**
- kNN accuracy for FTD/CN is 67.3% in Table 3 but 69.7% in the text.
- It describes training on nine controls when only eight exist, which leaves seven.
- Filtering and resampling are in opposite orders in the Methods and Figure 1.
