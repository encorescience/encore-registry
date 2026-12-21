**A. Outcomes**

The claims file has 30 claims. The notebook tests 3 of them and treats the other 27 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| link-authors-deposit | reproduced | Cell 11: all 16 of 16 areas have at least one annotation name in the dataset. Cell 12: all 106 of 106 deposit sessions match a dataset file, 106 distinct files, and every one of the 101 days has as many files as named sessions. |
| data-scale | reproduced | Cell 16: in all 174 sessions there are 69,453 `classification`="good" units (46,658 above 2 Hz), spread over 13 major divisions with ALM counted apart. That passes the criterion, which accepts either the pre- or post-2 Hz count. The result depends on the reading: the paper's 106 sessions with the `classification` label give only 42,259 (they pass only with `unit_quality`), and the 71 sessions with video in the newest version fail both the unit count and the structure count. |
| fig6e-marker-clustering | partially_reproduced | Cell 20: clustering by mouse is significant in all 20 runs (p = 0/1000). The null mean is 1.03–1.06, against the paper's 1.05 ± 0.54. Both kinds of mice occur (3–4 "nose" mice, 5–7 "jaw" mice). But the CH score is 6.3–10.8 in every combination of decoder reading, AUC kind and seed, so it is never within 12.57 ± 1.257. |
| fig2b-medulla-vs-midbrain, fig2b-area-ordering, edfig3-epochs, fig2e-method-improvement, fig2-ordering-across-methods, edfig1-reliable-unpredicted | blocked (data_missing) | The pinned version holds no video: I checked the API, and 0 of 174 assets are `+image`. Version 0.231012.2129 has 71 video files, which cover only 34 of the paper's 106 sessions (cell 8). The end-to-end network and the embedding need raw video. |
| fig3-thalamus-nonuniform, fig3e-nearest-neighbor, fig3f-thalamic-nuclei, thalamus-ev-not-rate, supfig2-noise-injection | blocked (data_missing) | The neuron set needs embedding explained variance above 0.01, and the embedding cannot be built (same reason as above). |
| fig4b-medulla-leads, edfig6-offset-ev-correlation, fig5a-somatosensory-vs-alm, fig5b-po-vs-vm, fig5c-pretectal-vs-scm, fig5-significant-offsets, fig4e-alm-depth | blocked (data_missing) | All of these need explained variance from the embedding at each time shift. |
| fig6a-choice-from-video, fig6d-mouse-clustering, edfig7-performance-correlation, fig7b-jaw-differs, fig7c-modulation-nonuniform, fig7d-alm-midbrain-vs-medulla, edfig10-subtraction-consistent | blocked (data_missing) | All of these need the embedding-based choice decoder or embedding predictions. |
| fig6-marker-vs-embedding-decoding | blocked (data_missing), with a testable half | The embedding half cannot be run. The marker half (response-epoch AUC 0.88) could be computed from the dataset's tracking with the notebook's own decoder, and was not. |
| supp-session-independent-autoencoder | blocked (data_missing; too_large for the subset that has video) | Cell 9: streaming one session's video takes about 3.5 h, so about 120 h for the 34 sessions with video, before any training. 72 of the 106 sessions have no video in any version. |

**B. Problems**

1. **[affects a conclusion] Cell 0 table / blocked claims: the authors' embeddings were never tried.** The claims file names "the authors' embeddings" (a Google Drive folder linked from the code's README) as the alternative input. The notebook never mentions trying it. I listed the Zenodo deposit: its `session_latents.pkl` holds 106 sessions, each a list of 16 arrays of shape (120, 112). Those look like spatial components, not per-frame time series, so they do not substitute for the embeddings. Whether the Drive embeddings are reachable was not checked. If they are, most of Figs. 3–7 could be tested against the dataset's spike times.
2. **[affects a conclusion] `session_marker_aucs` / `marker_windows`: marker features may not match the paper.** Each marker enters as x and y (10 features, or 2 for a single frame). The Methods (Prediction of neural activity) give the marker features as "15-dimensional (3 markers times the 5 time points)", which means one value per marker per frame. Fig. 7b also uses "jaw height". The reading of one coordinate per marker was not run, and it could change which sessions reach 0.65 and therefore the CH score.
3. **[affects a conclusion] Cell 12: trial selection differs from the authors' and was not investigated.** The dataset keeps more correct trials than the deposit's trial groups (median +27, equal in only 1 of 106 sessions). For SC065 the NWB file and the authors' own export agree at 276 trials, while `cal4cat` has 244. So the authors applied a further exclusion that the notebook does not reproduce. CH depends on which of roughly 35 sessions cross 0.65, so this could move the score.
4. **[does not affect a conclusion] Cell 20: run-to-run spread exceeds the tolerance.** CH varies from 6.6 to 10.1 across seeds alone, which is more than the ±1.257 tolerance. The miss against 12.57 is consistent across runs, but the precision of any single run is low.
5. **[does not affect a conclusion] `fit_logistic` docstring: the stated check is missing.** The docstring says it is "checked against scikit-learn in the notebook's data-check section", and no such cell exists. I ran the check myself: coefficients agree with sklearn to 3e-8 for every C in the grid, and also on separable data.
6. **[does not affect a conclusion] I tested the other helpers on synthetic data, and they behave correctly.**
   - `decode_auc` on random labels gives 0.480 ± 0.068 over 20 draws, so chance is correct and there is no leakage. Standardization is fit inside each outer training fold.
   - `_auc` equals `roc_auc_score`, including with ties.
   - `calinski_null` gives p ≈ 0.57 on unstructured data.
7. **[does not affect a conclusion] `clean_marker`: outlier threshold computed per trial window.** The five-sigma velocity threshold is computed within each roughly 1 s trial window rather than across the session. In synthetic tests it touched only 1–2 transition frames and left movement amplitude unchanged.
8. **[does not affect a conclusion] `marker_windows`: frame choice.** It takes the first frame at or after t, not the nearest as the docstring says. The difference is at most one 3.4 ms frame.
9. **[does not affect a conclusion] Deviation from the paper's time bins.** The delay epoch is decoded at 10 bins spaced 100 ms apart instead of every 3.4 ms. This is stated as a run-time deviation.
10. **[does not affect a conclusion] Cell 16, data-scale: "area groups" double-counts nested structures.** The count of 16 includes Thalamus together with its nuclei MD/VM/VAL, and Midbrain together with SC/MRN/SNr/PPN. The major-division count (13) is the valid one, and it still passes.
11. **[does not affect a conclusion] Blocked reason wording.** The notebook says "need the video embedding". The archive-level reason is data_missing: the pinned version has no video, and 72 of the 106 paper sessions have none in any version. I confirmed both versions' asset lists via the API (version 0.231012.2129: 71 `+image` files, 65.7 TB).

**C. What I could not check, and which output would have settled it**

- **Units per major division (data-scale).** The table shows how many divisions have units, not how many units each has. If Olfactory areas, Cortical subplate or Pallidum have only a handful, the "more than 12" result is fragile. A per-division unit count would settle it.
- **Pre-sample marker AUC for fig6e.** The notebook gives no chance-level check for the marker decoder. An AUC from the bins before sample onset, which should be about 0.5 as in the paper's embedding value of 0.51, would have provided one.
- **Where the CH gap comes from.** These additional runs would show it:
  - a run using only the vertical coordinate per marker;
  - a run restricted to the trials in the deposit's `cal4cat` trial groups;
  - the number of sessions and mice the paper's Fig. 6e selects, which the paper does not print;
  - the per-session marker AUCs from the authors' `auc_delay_data_new.pickle`, if it holds them, shown for comparison only.
- **Whether the Google Drive embeddings are accessible.** A cell attempting to fetch them and recording the result would settle whether 25 of the blocked claims can be tested.
- **The marker half of fig6-marker-vs-embedding-decoding.** A response-epoch marker AUC per session, using the existing helper, was not produced.
