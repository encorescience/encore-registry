**Checker:** `claims/lerousseau-2022.yaml: 36 claims, 32 quotes, 29 statistical values, 0 problems`

**The file is ready for an attempt (`ready: true`).** I checked it against the article text, the Supplementary Information with its figures, the Peer Review File and the Reporting Summary. I did not open the dataset. Every main finding has a claim, and none comes from outside this paper. I recomputed the sound/flash row assignment and the sequence colours from the model equations and Table 1, and both hold. No claim id, statement or expected value changed.

**Changes to the opening comment (shared methods)**
- **Text read:** the source data file named in the Data availability statement was not supplied, and the file now says so.
- **Preprocessing:** I removed an unsupported prediction about which gradiometer unit would reject epochs.
- **Cluster test:** I added the legend's "one sample" t-test as support for sign flips. Both permutation schemes are to be run.
- **TRF, unit of the test (R6):** testing over 78 folds was called best supported, leaving out a Methods sentence and the Figure 4B participant dots that point the other way. Neither reading is now preferred.
- **TRF, reported rho (R7):** the MCD_A bars in the Peer Review File's Figure 4B are about 0.23 to 0.26, against 0.13 to 0.15 in the text. The text values remain the targets.

**Changes by claim**
- **`table1-time-constants`:** "task dependent" is now attributed to the Results, not the Methods. I also closed a gap in the partial rule.
- **`fig3d-cluster-sources`:** the criterion now notes that the Discussion lists different regions for the same figure.
- **`suppfig7-stable-across-halves`:** the partial rule now covers MCD_CORR holding in both tasks without MCD_V.
- **`suppfig9-sensitivity`:** I removed the statistics entry, because its p < 0.05 is a marking threshold and not a result.

**Still open (recorded under `checks`)**
- The TRF lags, ridge penalty, unit of the test and sensors behind each rho are not in the paper. The code deposited with the dataset may settle them.
- The reason the MCD_A bars differ from the text is unknown, and the final Figure 4 was not available.
- The Methods report clusters at p ≤ 0.01, while the legends say p < 0.05.
- The printed single-trial coefficients, uncertainties and p-values in the two `fig3c` claims do not agree with each other.
- Supplementary Figures 7 and 8 do not fully show the stability the text claims.

Nothing was committed or pushed. A final cleanup command was blocked, so my temporary files (extracted PDF pages, scripts and a PDF library) remain in `/tmp/claude-1001`, outside the repository.
