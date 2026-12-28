**Checker:** `claims/alagapan-2016.yaml: 26 claims, 26 quotes, 33 statistical values, 0 problems`, before and after my edits.

The file is **ready for an attempt** (`ready: true`). All printed MIs, errors and p-values match the paper, and no claim comes from outside it. I also checked the values read off Figures 1 to 4, S1 and S5 against the publisher's images. No ids, statements, statistics or expected values changed.

**Changes by claim**
- **`static-state-dependence`:** the rebuilt model now uses the sine itself where the sum does not exceed 0, as the Results say. The old wording read as zero there.
- **`network-eyes-closed`**, and the network claims that share its band: power is now the peak height in each epoch. Figure 2C's narrow peak moves from about 5.1 to 5.3 Hz, so a fixed frequency would show a false loss.
- **`network-no-thalamus`:** I removed the limit of twice the power before stimulation, which is not in the paper. It now uses the same comparison as `network-no-cortico-cortical`. The eyes-open input is named as open for both claims, because S1 Fig titles that panel "Resting State".
- **`artifact-suppression`:** it now says why the 10 Hz peak is not judged (Figure 3E shows no clear peak there).
- **`p001-peak-shift-during`:** 7.1 Hz is no longer labelled task-engaged, since the paper does not say which state it comes from. I added a reading over both states.
- **`p005-stimulation-after`:** "bar" is corrected to "error bar", which is what its tolerance rests on.
- **`figs5-local-enhancement`:** I added the electrode selection, the open question of how distance to an electrode pair is measured, and the bins whose error bars lie below 0.
- **Header:**
  - The missing 21 to 80 Hz wavelet steps are added.
  - Three inconsistencies in the paper are noted: electrode counts in Figure 3A against Table 1, P005's 10 Hz result, and the S1 Fig titles.
  - It now says why the spectral peaks have no claim of their own.

**Still open**
- The paper does not fix the unit of the t tests, the endogenous peaks of P005 and P008, or the band width. Figure 4A's shading is narrower than the bands in the Methods. The listed readings stay.
- The paper reports no tests for the two models or S5 Fig, so those criteria are comparisons written for this file.

Nothing was committed or pushed.
