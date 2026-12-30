**Checker result:** `claims/robinson-2025.yaml: 49 claims, 44 quotes, 42 statistical values, 0 problems`. It was 47 claims with 0 problems before my edits.

I checked the claims against the main text, the supplement (text, plus most of its figures) and the linked code at the cited commit. The dataset was not opened, and nothing was committed.

**Changes, by claim**
- **`fig2c-single-right-stronger-ipsi`, `figs12-consistency-each-hemifield` (and header M5):** the file preferred the rule of 10 consecutive time points with BF > 10 for every effect. The paper's own plots show no such run for these two, so its own result would have failed. The pointwise rule (BF > 3) is now adopted there if the two rules disagree.
- **`table1-single-peak-times`, `table1-dual-peak-times` (and header):** lopsided intervals were limited side by side only for the dual condition. The same rule now applies to all onsets and peak times.
- **Header M6:** added the demeaning step that the split-half code applies and the Methods omit.
- **`fig2-fig3-ipsilateral-above-chance`, `fig8b-ipsi-reflects-behavior`:** two new claims, for stated findings that had none.
- **`fig7-tasks-correlated`:** had no criterion; one was added.
- **`fig8c-image-unique-both`:** the choice of neural matrices is now named as open, with its support and a variant.
- **`figs2-searchlight-contralateral`:** added the averaging of 5 ms either side from the plotting code, and how a midline electrode counts.
- **`figs5-frontal-minimal-decoding`:** the statement went further than the supplement, so it was reworded.

**Still open (recorded under `checks`)**
- The paper never says which rule backs "one time course is above another", and the pointwise rule is lenient.
- In the repository's version of Figure 5C, the dual condition shows no clear order, so a partial outcome for `fig5c-contra-times-earlier` may match the paper's own plot.
- The code's Bayes factor for the image-versus-concept difference in Figure 8B does not test that difference.
- The paper and code do not give:
  - the CSD spline settings
  - the split-half folds in the single condition
  - the test behind the z values
  - the commonality regression unit and permutation scheme
  - the condition shown in Figure S5
- The final Figures 5D and 8C could not be seen, so those claims rest on the legends and the Results.

**Ready:** yes, the file is marked `ready: true`.
