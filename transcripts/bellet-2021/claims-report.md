I wrote `claims/bellet-2021.yaml` with 38 claims. The quote checker reports 0 problems. The two slope p values, garbled in the text extraction, were confirmed on the PDF page.

## Text read
- **Paper:** the file header says "preprint", but the PDF is the version of record (Cell Reports 43, 113952, 2024). It includes the STAR Methods and the supplement (Figures S1 to S6, Tables S1 to S4).
- **Code:** `mebellet/PFCSequenceModels`, v1.2 (commit a799d3e). I read all nine notebooks except some plotting code. Some hold printed outputs, for monkey A only.

## Claims

| | Count |
|---|---|
| Claims (37 findings, 1 link check on the Table S2 trial counts) | 38 |
| With quotes | 38 |
| With statistics | 20 |
| With criteria | 38 |
| With expected values | 7 |
| Marked `elsewhere` (monkey A control experiment, Figshare 24311929) | 5 |

The control experiment is marked `elsewhere` because the EBRAINS description names only the local-global recordings.

## Details left open or contradictory, with the readings named
- **"False discovery rate" correction:** Benjamini-Hochberg (Methods) or Holm-Sidak (what the code runs). The supplementary tables look like Holm-Sidak.
- **Trials in the channel context test:** all completed trials or test trials only.
- **Participation ratio:** fraction of significant sites (Methods) or a variance-based ratio (code). The code's printed values round to the paper's numbers for monkey A.
- **Channel numbers in figures:** counted from 0 or from 1.
- **Most informative channel:** judged at the peak bin or averaged over bins.
- **Cross-condition decoder:** training classes balanced or not; its penalty is assumed from the code's other decoders.
- **Habituation slope:** population axis unscaled or at unit length.
- **Context on the deviance axis:** AUROC pooled over trials or averaged over sessions.
- **Time windows not defined:** two readings each for first-item reactivation, aborted trials, the second phase of the global response, and the WXYZ response.
- **Thresholds I set:** "Close to 1" and "almost perfect" are read as an AUROC of at least 0.9. Where the paper shows an effect without a test, the decision rule is mine and the criterion says no test is given.

Where the code departs from the Methods (cluster threshold, trial balancing, trial selection, window lengths), the Methods give the main result and the code is a variant.

## Missing from the paper or its code
- **No published code:** eye movements, aborted trials, the cross-condition decoder, local-axis decoding of global deviance, spike sorting, and the multi-unit channel tests.
- **Data some claims need:** eye position, aborted trials and sorted single units. I did not check whether the dataset has them.
- **Paper inconsistencies:** the Methods once give 7 sessions for monkey A, but everything else says 6, which I used. One Discussion sentence on XXXY against WXYZ contradicts Figure 6C, so I did not claim it.
