**A. Outcomes**

The claims file has 42 claims. The notebook tests 12 and treats 30 as blocked.

| Claim | Outcome | Reason |
|---|---|---|
| methods-recording-yield | reproduced | Cell 17 gives 1451 cells (expected 1366 ± 136.6), 36 mice, and 261 or 264 sessions (expected 271 ± 27.1), all in the left hemisphere. Penetrations come to 528 only if each probe shank counts as one (264 files gives 264). That reading is the author's, but it fits the paper's exact 542 = 2 × 271 and its 2-shank probes. |
| methods-expert-performance | reproduced | Cell 19 gives 76.91% (pooled trials) and 76.55% (mean of sessions), both within 78.55 ± 6.83. |
| fig2e-selective-counts | partially_reproduced | Cell 21 gives at most 30/104/292 against 42/134/402. All 8 combinations of readings W, T and E fall outside tolerance, but sample < delay < response holds in every one. |
| ed4c-preference-counts | not_reproduced | Cell 23 gives at most 162 right and 181 left against 248 ± 24.8 and 289 ± 28.9, under every reading. The intermingling part needs unit regions and was not tested. |
| fig2e-selectivity-dynamics | partially_reproduced | Under T b, parts 1 and 2 hold in all 5 seeds (cell 25). Under T a, part 2 fails because the peak sits at 2.295 s against a 2.30 s bound. Part 3 was not tested. |
| fig2e-response-collapse | partially_reproduced | Cell 27: response-epoch selectivity is 0.51 Hz against 6.20 Hz in the late delay, and 23 of 49 cells (47%) invert, so both conditions hold. The lobule condition was not tested. |
| ed4fg-ramping | reproduced | Cell 29: 80 to 88% of delay-selective cells ramp, and 62 to 63% of those ramp up. All four combinations of test and population hold. |
| methods-purkinje-count | partially_reproduced | Cell 31 gives 250 cells, or 249 after removing a duplicate (244 ± 24.4). The three region counts were not tested. |
| ed9b-few-cs-selective | not_reproduced (marginal) | Cell 33: the delay-epoch CS fraction is 0.052 (13/250) against the claim's bound of < 5%, the same under every reading. Removing the duplicate cell could tip it either way (problem 5). |
| fig7c-six-cs-types | not_reproduced | Cell 35: the best k is 2 in all four runs, driven by one outlier cell (clusters of 242 and 1). Without outliers the best k is 2 or 5, and the score at k = 6 is never within 0.02 of the best. |
| fig7c-cs-correct-error-same | reproduced (weak) | Cell 37: no type × epoch test is significant after Bonferroni. Two seeds give one significant test each, both in the response epoch, which the criterion excuses. The six types are imposed (k = 6 was not found by the clustering), one type has n = 1 and cannot be tested, and another has n = 6. |
| fig5c-cerebellar-selectivity-abolished | partially_reproduced | Cell 39: n = 53 against 88 ± 8.8. The criterion holds under 3 of 8 readings, but marginally (P against 0 = 0.055 for site i, inclusion a, preference a; 4 of 5 seeds). It also rests on an untested region assumption and on files whose laser power does not match the paper (problems 1 to 3). |
| methods-anatomy-counts, fig1e-alm-input-divergent, ed1h-contralateral-stronger, ed1eg-cre-control-similar, fig1h-output-purkinje, ed3ab-vm-projecting-caudal-fn, ed3fj-dentate-distinct, fig3b-input-output-misaligned | blocked: data_missing | The archive API lists 289 assets, all `*_ecephys+ogen.nwb`. Its variableMeasured field lists only OptogeneticSeries, SpikeEventSeries, ElectrodeGroup and Units, so there is no tracing data. The units-past-template part also needs unit CCF positions. |
| ed2-mouselight-divergent | blocked: data_missing | The ALM-recipient pons comes from the paper's anatomy, which is not in the archive. The count of 21 MouseLight neurons could have been queried from MouseLight itself; the notebook did not try. |
| ed2ei-functional-alm-input | blocked: metadata_insufficient | The data hold one Sim1 mouse (25 files, two of them duplicates) against the paper's 2, and no unit regions. The overall fraction of responsive neurons and effect sizes, and site-level regions, could have been computed. |
| ed6a-fraction-conjunction, fig3c-selectivity-conjunction, fig3e-medial-vs-lateral, ed6g-voxel-product, ed7d-dentate-no-localization, fig7b-ss-selectivity, fig7b-cs-no-selectivity, fig7d-cs-types-not-localized | blocked: metadata_insufficient | The data have no per-unit positions (cell 15: the electrodes table has one row holding the craniotomy coordinates and depth). ed6g, ed7d and fig3e (medial against lateral) cannot be tested at all. ed6a, fig3c, fig7b and fig7d could be approximated by craniotomy site, the same way the notebook did for fig5c (problem 4). |
| ed5-movement-not-explaining | blocked: data_missing | The archive has no video assets. |
| fig4a-mapping-counts, fig4c-sample-little-effect, fig4c-delay-spots, fig4c-response-left-bias, ed8cd-reaction-ignore, fig4d-conjunction-strongest, ed8e-side-by-side, ed8f-dentate-misaligned | blocked: data_missing | Every asset is an ecephys recording, so the behaviour-only mapping sessions (4 mice, 153 sessions) and the four-spot sessions are not in the archive. |
| fig6b-alm-activity-changes, fig6c-alm-selectivity-conjunction, fig6c-both-alm-hemispheres | blocked: data_missing | The only recording location in the data is "Left cerebellar cortex", so there are no ALM recordings. |

**B. Problems**

1. [affects a conclusion] Cells 13 and 39 (fig5c): in 51 task files the laser peak is about 0.14 mW, against about 1.7 mW in 97 files. The paper gives 0.8 to 1.2 mW. Cell 13 flags this, but `fig5` counts any trial above 0.05 mW as photostimulated, never resolves the units, and never reruns the analysis without the low-power files.
2. [affects a conclusion] Cell 39 (fig5c), region assumption. Reading (i) counts every photostimulation recording as conjunction region. Reading (ii) counts the Crus 2 site (3.0 mm lateral) as medial, but the Methods put the Crus 2 split at 2.7 mm. It also includes the shared lobule VII/VIII/IX site. Neither reading is checked against the list of sites, which is never printed.
3. [affects a conclusion] Cell 39 (fig5c): cells are selected on the delay-epoch t-test over all control trials, and the "control" selectivity is then measured on those same trials. This inflates control against stimulation and pushes the test toward "significantly lower than control". The sample-stimulation value (4.57 against 6.23) is consistent with that inflation.
4. [affects a conclusion] Cells 0, 25, 27, 31, 39: the notebook uses craniotomy coordinates as regions for fig5c but declares region analyses impossible elsewhere. The lobule parts of fig2e-selectivity-dynamics and fig2e-response-collapse, the Purkinje region split, and parts of ed6a, fig3c, fig7b and fig7d could have been run at site level under the same assumption, or fig5c should be blocked for the same reason.
5. [affects a conclusion] Cell 33 (ed9b): the population still contains both units of the duplicate pair (cell 10), and the result (13/250 = 5.2%) is 0.2 points from the bound.
6. [could affect a conclusion] `_laser_epochs`: it assumes a fixed 100,000 laser samples (5 s) per trial (`per = shape // n_trials`), but cell 4 shows trial windows of 0 s and 8 s as well as NaN. If any trial differs, the laser indexing shifts for every later trial and misclassifies the stimulation epochs in fig5c. The "data check" for this is not in the notebook.
7. [does not affect a conclusion] `boxcar` with an even width of 20 bins: each point is labelled 5 ms before its window's centre. This alone causes the T a part 2 failures in fig2e-selectivity-dynamics (peak labelled 2.295 s, window centred at 2.30 s). T b passes either way. I confirmed the offset on synthetic input; `selectivity_timecourse` otherwise gives correct values there.
8. [does not affect a conclusion] Cell 35, reading (a): 22 bins of 200 ms are interpolated up to 102 points, while the Methods say "downsampled". A 200 ms sliding window sampled at 102 points was not run. Given the outlier-free runs, it is unlikely to produce a peak at k = 6.
9. [does not affect a conclusion] `control_mask` and cells 21, 23, 25, 27, 29: the analyses use only non-photostimulation correct trials. The paper says "correct trials" and this choice is an unstated assumption. It is reasonable, but including the stimulation trials was not run as a variant for the counts claims.
10. [does not affect a conclusion] `load_session`: CueTime is taken from `CueTime[:, 1]` without showing what column 0 holds. The 1.3 s delay in cell 4 supports the choice. Cell 17 computes `n_pen` but never prints it. In 50 of 264 files the clock check (cell 6) cannot confirm alignment.

The helpers `counts_in`, `binned`, `split_15`, the spike-to-trial assignment, `selectivity_test` and `selectivity_timecourse` gave correct results on synthetic inputs.

**C. What I could not check, and the output that would settle it**

- fig5c: which files and sites the 53 cells come from, with each file's laser power class. Also the result restricted to files with a peak of at least 0.5 mW, and a version where the control value comes from trials not used to select the cells.
- ed9b: whether the duplicate unit's CS is delay-selective, that is, the count of CS-delay-selective cells after removing the duplicate (12 or 13 of 249).
- Laser indexing: per file, laser samples against 100,000 × number of trials, and the number of trials whose window is not 5 s.
- Region approximations: the 10 recording sites with cells per site, so the site-level region parts could be judged.
- fig2e-selective-counts and ed4c: counts with photostimulation correct trials included, as a check on where the deficit comes from.
- ed2-mouselight: the MouseLight count for soma in pons and axon in cerebellum.
- methods-recording-yield: the distribution of penetrationN and `n_pen`, to support the shank reading.
