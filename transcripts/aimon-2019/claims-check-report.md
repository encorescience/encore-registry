The file is ready for an attempt: the check entry is added with `ready: true`. Nothing is committed and only `claims/aimon-2019.yaml` was changed.

**Checker result** (after my edits): `claims/aimon-2019.yaml: 27 claims, 27 quotes, 0 statistical values, 0 problems`. The paper reports no statistical tests, so no claim having `statistics` is correct.

**Changes, by claim:**
- **Header:** it said the S1 Data spreadsheet was not supplied, but it is under `paper/`. I read it and the header now says so. It holds per-fly values for S2, S7, S8, S14B/C, S22 and S23 Figs.
- **s2-psf-resolution:** `where` now points to that S1 Data file. The criterion now says the bounds are judged as ranges widened by 10% of each bound. Judged one bound at a time, the paper's own bead data would fail (20x axial is 6.7 to 31.1 µm against 6 and 35). The S1 Data ranges are now listed.
- **th-walk-locked:** part (3) used R² > 0.1 but called it the S14 Fig B threshold. That figure uses a correlation coefficient > 0.1, so the criterion now uses the coefficient.
- **s22-component-counts:** the statement now says "typically fewer per brain region", as the paper does. In S1 Data, ArcLight has more components than GCaMP6 in the mushroom body. I also added the S22 totals for the five GCaMP6 flies with stimuli: mean 131, against 174 in the text.
- **s28-fast-activity:** the ArcLight count had tolerance 0, while the criterion accepted 3 to 5 flies and gave its reason. The tolerance is now 1 to match.
- **s9-calcium-voltage-similar and s23-arclight-components-similar:** the ArcLight sign flip is now applied once, as the preprocessing does, so preprocessed data are not flipped twice.
- **s23-arclight-components-similar:** "in the median fly" now reads as the median over flies above zero.
- **fig2c-stimulus-regions, s14-stimulus-components, s14c-pn-components:** added pointers to the matching S1 Data sheets. The paper's own values fit each criterion.
- **Code:** I checked out the cited FlyLFM commit. Everything the header says the code settles matches: walk/groom columns and thresholds, left minus right turning, the 0.85 rule on z-scored regressors, `np.correlate` lags, and the component filters.

**Still open:**
- Several criteria use measures the paper never defines: local grooming activation, antisymmetry, step detection, spike-like transients, the spontaneous-activity measure, the top 10% of walking components, and the Spearman similarity test. Each is labelled as fixed in the claims file, so outcomes on those claims rest on that choice.
- The paper does not say which flies make up N = 12, N = 6 and the five grooming flies. The criteria list the possible readings.
- Reference 26 (the two-photon data behind s27) can't be identified, because the extracted text has no reference list.
- The S29 Fig blue-light control and other minor findings have no claim. I judged them not to be main findings.
