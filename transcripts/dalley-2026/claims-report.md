I wrote `claims/dalley-2026.yaml`: 96 claims, and every quote passes the checker. It still exits non-zero because 47 p-values are printed only in figures, so the extracted text lacks them. I confirmed all 47 on the rendered pages: most are printed numbers, a few are bounds read from significance stars.

**Text read**
- I read the version of record (Cell Reports 45, 118269) with full Methods and Figures S1 to S12. Figures 2 to 7 and the main supplementary panels were read as rendered pages.
- I also read the paper's GitHub code at commit `a80766e`. I did not open its data tables or stored notebook outputs.
- From DANDI I saw only the title, description and archive summary. The summary lists 163 files from 59 subjects, against 1504 neurons in the paper; the file header says so.

**Claims**

| | Count |
|---|---|
| Claims | 96 |
| With quotes | 96 |
| With statistics | 37 (81 values) |
| With expected values | 29 |
| With criteria | 96 |
| Testable on the recordings plus cell-type labels (`with_labels`) | 48 |
| Also needing morphology, expression or other species (`with_inputs`) | 16 |
| On other archives' data (`elsewhere`) | 32 |

**Details the paper leaves open, with the readings named**
- **"Combined" spike and passive features:** the long-square value, or the mean across stimuli.
- **Resting potential:** the first-minute sweep, or the mean sweep baseline.
- **Membrane time constant:** not defined anywhere. The standard fit from IPFX, the paper's feature-extraction package, is used and stated as such.
- **Classifier split:** stratified by type, or by type and recording paradigm.
- **ANOVA for Figure S3:** type II or type III; the code is not in the repository.
- **Lobe and acute/culture percentages:** which cells form the denominator.
- **3- to 4-fold rheobase:** means or medians, pooled or per subclass.
- **K⁺ currents:** the time at which each current is read.
- **Spike-frequency accommodation in L5/6 NP:** adaptation index, or ISI adaptation ratio.
- **No measure given:** a few descriptive claims (the L3 gradient, L6 IT Car3 shape, NP accommodation test) use a measure I chose, marked as mine.

**Where the paper disagrees with itself or its code**
- **L5 ET input resistance:** the text says human and macaque exceed mouse; Figure 7E shows the opposite.
- **L6 classifier accuracy:** 86% in the text, 0.895 in the legend. The figure's matrix gives 0.895.
- **Figure 4G:** values are printed as r, but the legend calls them R².
- **Figure 7F, p = 0.31:** the species term in the legend, the interaction in the panel.
- **L4 IT_3:** said to be excluded, but it appears in the electrophysiology matrix.
- **Code against Methods:** the cross-species FDR scope and the d′ minimum cell count differ. The Methods are followed and the code is a variant.

**Missing**
- **Tables S1 to S3** were not supplied. Table S2 would settle the exact test behind "no morphological differences across covariates" and give the exact values for starred pairs. I judged no claim to depend on them entirely, so I went ahead.
- **Code not in the repository:** feature extraction, nucleated-patch analysis, the KCND2/KCND3 regressions and the imputation.
