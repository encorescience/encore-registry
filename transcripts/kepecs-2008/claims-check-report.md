The claims file is **ready for an attempt**. I corrected 14 claims plus paragraph numbers and header notes, and added two claims. I also checked the figures against rendered PDF pages, and measured the points in some panels.

**Checker:** `claims/kepecs-2008.yaml: 36 claims, 36 quotes, 3 statistical values, 0 problems` (it was 34 claims, 0 problems before my edits).

**Changes by claim**
- **Sources:** Results paragraph numbers from 5 onward were one too high. I corrected them in every affected claim and stated the counting rule in the header.
- **`fig1c`:** it required every rat's mean to rise at each step, but the paper shows one session of one rat. The rat means are now only reported.
- **`fig2ef-difficulty-counts`:** which trials reading (b) uses is now named as open, and the unpaired test is marked as an assumption.
- **`fig3ab`:** the significance requirement now cites its source in the Methods.
- **`fig4bcd`:** the choice function was in the statement but not tested, so I added it to the criterion.
- **`suppfig7`, `suppfig6`:** I added mixtures near 50% for the low-noise case and corrected the wording on calibration.
- **`fig4f`:** bin centres are now taken from the panel (five bins, 6 spikes/s apart).
- **`fig4h`, `suppfig4d`:** the main choice is now the panels' 14 bins, not ten.
- **`fig4f`, `fig4h`, `suppfig4d`:** the rank-correlation tests are marked as not the paper's.
- **`suppfig4c`:** the statement now includes the larger difference for easier mixtures, which the criterion already tested.
- **`suppfig3c`:** the 19 neurons significant for both mixtures are now the primary reading for the correlation.
- **`suppfig8` correlation:**
  - The panel gives 0.76 only for the 83 neurons significant for both indices, and about 0.44 over all distinguishable dots. The 83 are now an allowed reading of the 0.75, and a positive correlation over all neurons is still required.
  - The file said the shared correct trials push the correlation up; they push it down, so I corrected that.
- **New claims:** `suppfig2c-model-beyond-stimulus` and `example-history-model-comparison`, two reported results that had no claim.
- **Header:** I added how tied rates count in the ROC area, why the panels support dividing by the maximum, and three more places where the paper disagrees with itself.

**Still open**
- **`suppfig3c`:** the printed r² of 0.66 does not match the paper's own panel, which gives about 0.53 for the 19 neurons and 0.07 for all. I left the expected value as printed.
- **`suppfig8`:** only the authors can say which neurons the 0.75 covers.
- **Regression claims:** the paper does not say which 116 neurons were compared, how that permutation test worked, or how the regressors were coded. The possible readings are listed in the claims.

Nothing was committed or pushed.
