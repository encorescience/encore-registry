**A. Outcomes**

These are my own decisions from the printed outputs. They use seed 0, which is the paper's `random_state=99` split for the SVM. The claims file has 35 claims. I count 24 reproduced, 8 partially reproduced, 2 not reproduced and 1 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| contacts-analyzed | reproduced | 978 contacts against 979 (tolerance 9.79), mean 122.25, SD 2.31. Without the excluded contacts there are exactly 925 (cell 17). |
| table1-response-times | partially_reproduced | Readings (a), (b) and (c) each give 7 of 8. Subject 11 is 0.875 s against 0.595 s. Only the all-rows variant, which does not decide, gives 8 of 8 (cell 19). |
| table1-task-accuracy | reproduced | Reading (a) gives 8 of 8 within 1 point, and the missed-trial counts match (cell 21). |
| table1-events-used | reproduced | 8 of 8 are within 10% under both readings (cell 23). |
| pca-optimal-components | blocked (other: not run) | No output exists. "Too large" is not supported (see B1). |
| pca-variance-explained | reproduced | 60.6 ± 11.7% for 925 contacts and 61.2 ± 12.0% for 978, against 60.2 ± 11.8% (cell 25). |
| fig3-accuracy-above-null | reproduced | 0.615 against 0.508, t(924) = 30.0. For 978 contacts t(977) = 30.3. Both p < 0.001 (cell 27). Subject 12 alone shows no effect (0.524 against 0.526). |
| fig3-significant-contacts | partially_reproduced | 337 of 925 (36.4%) and 348 of 978 (35.6%), just below the 37.35% limit and far above 1%. The null rate is 1.08% (cell 29). Fragile, see B2 and B3. |
| fig3-accuracy-distribution-unimodal-skewed | reproduced | Skewness is 0.60 and 0.63, dip test p is 0.96 and 0.99 (cell 31). |
| fig4-accuracy-by-lobe | reproduced | Sensorimotor 0.821 > frontal 0.643 > temporal 0.590, with the same order in all four readings (cell 33). Sensorimotor is only 12 contacts from 3 patients. |
| fig4-temporal-coverage-and-significance | reproduced | 302 temporal contacts against 118 frontal and 12 sensorimotor, with the lowest mean. 73 of 285 are significant, p = 1.8e-78 (cell 35). |
| fig5-unlabelled-contacts | not_reproduced | 41, 41 and 39 contacts, or 43, 43 and 41 with the code's voxel-centred distance. The lower limit is 43.2 (cell 37). |
| fig6-csp-beta-five-patients | partially_reproduced | O7 (a) gives 8 patients and (b) gives 4 (cell 40). |
| fig6-csp-alpha-four-patients | partially_reproduced | O7 (b) gives 5 patients, not 4. Subject 10 is alpha-only, as claimed (cell 42). |
| fig6-csp-subjects-11-12-not-classified | reproduced | Under O7 (b) exactly Subjects 11 and 12 have no cell at 0.75. Under (a) both exceed chance, with 30 and 36 of 500 cells (cell 44). |
| fig6-csp-svm-correlation | reproduced | r = 0.932, p = 7.5e-4 for set (a). r = 0.938, p = 5.6e-4 for set (b) (cell 46). |
| fig6-csp-features-match-svm | partially_reproduced | r = 0.832 with map a and 0.910 with map b. Both would need 0.9 (cell 50). |
| fig7-sub1-lpm1 | reproduced | All five parts hold. The accuracy rank is 7 and the label is white matter (cell 54). |
| fig7-sub5-rpls4 | reproduced | Negative beta clusters cover 0.70 before and 0.81 after. Gamma is positive in all four windows. Labels are precentral and pars opercularis (cell 56). |
| fig7-sub10-lacing6 | reproduced | Alpha is positive in 0.74 and 0.55 of the two boxes, delta in 0.95 before and 0.53 after (cell 58). The label is rostral middle frontal, not cingulate. |
| fig8-svm-clusters-agree | not_reproduced | r = 0.814, 0.714 and 0.498, and the last is below 0.5. All five seeds agree (cell 60). Two alternative readings give partial, see B4. |
| fig8ab-delta-alpha-beta-prominent | reproduced | Delta, alpha and beta exceed the range above 30 Hz in both maps and both summaries (cell 62). |
| fig8ab-alpha-most-contacts | reproduced | Alpha is highest among the deciding boxes in every reading at seed 0 (cell 64). In map a, delta and the evoked potential have higher peaks. |
| fig8ab-gamma-fewer-locations | reproduced | Gamma is below beta in all eight comparisons (cell 66). |
| fig8cd-consistent-directions | reproduced | All five directions hold in both maps and both box sets (cell 68). |
| fig8cd-alpha-mixed-direction | reproduced | The positive share is 0.468 to 0.554 and is always the closest to 0.5 (cell 70). |
| fig8ef-beta-gamma-highest-accuracy | reproduced | Beta and gamma are above alpha in all readings. The smallest margin is 0.744 against 0.741 (cell 72). |
| fig9-beta-desynchronization-frontal | reproduced | Significant contacts: 7 sensorimotor, 8 inferior frontal, 1 superior frontal, or 5 with the wider list (cell 76). |
| fig9-gamma-more-frontal-less-temporal | partially_reproduced | Frontal share is 0.40 against 0.33, as claimed. Temporal is 0.25 against 0.20, the wrong way (cell 78). |
| fig9-alpha-distribution | reproduced | All five groups have contacts in every reading, at least 7 each (cell 80). |
| fig9-erp-distribution | partially_reproduced | Four of six combinations occur. Parietal positive and superior temporal negative are empty (cell 82). |
| fig9-delta-almost-all-areas | reproduced | 28 of 31 labels (90.3%) under one reading. The other three give 78 to 89% (cell 84). |
| fig10-distinct-anatomy-per-feature | reproduced | 9 distinct columns of 9 under both readings (cell 86). A weak test, as the claims file says. |
| fig11-cue-locked-more-smeared | reproduced | Cue against movement is 465 to 445 and 766 to 758 samples (cell 88). The differences are very small. |
| bipolar-reference-similar-count | reproduced | The percentage differs by +4.6% (set a) and +2.6% (set b). The counts differ by −13.1% and −13.8% (bipolar notebook, cell 6). |

**B. Problems**

1. **[affects a conclusion] Blocking of pca-optimal-components (main notebook, cell 0).**
   - The stated reason is that the notebook "did not finish in the time left", which is a scheduling limit and not a size limit.
   - The archive holds all eight recordings that the search needs. The helpers `_components`, `run_components` and `component_draws` are already written.
   - I timed `_components` on synthetic data for one contact with 280 trials. 89 component numbers took 18 s, which implies roughly 70 s for all 353. Forty contacts on four processes would take roughly a quarter of an hour per draw, plus spectrogram time. The code's own draw could therefore have been run.
   - The archive also holds the authors' own search, `derivatives/analysis_data/n_components_dist.npz` (208,596 bytes). Cell 5 lists it, but it is never opened.
   - The stored analysis used 46 components (cell 12). That is within the tolerance of 5 but is not an independent test.

2. **[affects a conclusion] Exact PCA replaces the randomized solver (`seeg._pca`, `seeg.svm`).**
   - M5 specifies the randomized solver, with the protocol's seeds applied to the PCA. The helper states the change, but its effect is checked on one contact only (cell 8). There, accuracy moved between 0.900 and 0.925.
   - fig3-significant-contacts misses its tolerance by about 9 contacts of 925, so solver noise could change the outcome. No all-contact run with the randomized solver is shown.

3. **[affects a conclusion] The trial set decides fig3-significant-contacts (cell 29).**
   - Excluding wrong-key and no-key trials follows the Methods and M2, so the choice is legitimate.
   - Table 1's "Events Used" equals the count of all photodiode-timed trials in all eight patients (cell 23). The linked code does not exclude wrong or missing keys either.
   - On the code's trials the result is 378 of 925 (40.9%), which is within tolerance. Four of the five splits also fall within tolerance. The partial outcome should be reported with this.
   - The claims file's list of inconsistencies does not mention that Table 1 contradicts the stated exclusions.

4. **[affects a conclusion] fig8-svm-clusters-agree sits on a threshold (cell 60).**
   - The third correlation is 0.498 against a limit of 0.5.
   - The pooled null quantile, which the code uses and the Figure 8 legend permits, gives 0.540. The 978 contacts give 0.505. Both are partial.
   - M7 makes the per-point quantile the main one, so I keep not_reproduced. "Almost exact" fails in every reading.

5. **[affects a conclusion] Several outcomes change with the random split (seeds_line outputs).**
   - Bipolar: split 2 gives partial and split 3 gives not reproduced.
   - fig11: seed 2 gives not reproduced and seed 3 gives partial.
   - fig6-csp-alpha: seeds 1 and 3 give reproduced. fig6-csp-beta: seed 2 gives reproduced.
   - fig8ef: seed 3 gives partial. fig9-erp: seed 2 gives not reproduced.
   - These outcomes need that caveat.

6. **[affects a conclusion] The criterion for table1-response-times conflicts with Table 1 (claims file, cell 19).**
   - It calls reading (a) "all trials with a response time, as the code has it". The code averages every row, including no-key rows stored as RT 0.
   - The published 0.595 ± 0.485 s for Subject 11 is reproduced exactly by all 225 rows, 72 of which are zeros. The code's cut to 153 trials gives 0.875 s.
   - The published mean therefore comes from rows with no response. This is worth reporting to the authors.

7. **[does not affect a conclusion] A variant named in M12 was not run and this is not stated (`seeg.labels`, cells 3 and 33).** The code breaks ties between labels by distance on the template brain. Cell 33 instead counts contacts in every lobe within 2 mm, and the lobe order holds. Claims that rest on single contacts, such as superior frontal beta (n = 1), were not checked this way.

8. **[does not affect a conclusion] The two measures for fig9-gamma are the same test (`compare`, cell 78; also the criterion).** Measure (b) is measure (a) divided by a constant per lobe, so the gamma and beta order can never differ between them. Also, 24 of the 31 significant gamma contacts come from Subject 2.

9. **[does not affect a conclusion] O1 in the claims file explains 925 as 979 − 54.** One excluded contact, `sub-12_LSTGPH6`, is already a bad channel, and `sub-10_LAH10` is bad and has no position. The actual arithmetic is 978 − 53 = 925 (cell 17). This also explains df = 977.

10. **[does not affect a conclusion] The clock check does not verify Subject 12 (cells 6 and 7).** The stored and exchanged response times give 4.3 and 4.2. The notebook says so. Subject 12 adds 1 significant contact of 104.

11. **[does not affect a conclusion] Electrode positions are assumed to match the segmentation (`seeg.channels`, `seeg.labels`).** They come from the ACPC electrode table, while the code uses the positions in `info.fif` with a head-to-MRI transform. No comparison is shown. The labels of LPM 1 and RPLS 4 match the paper, which supports the assumption.

**What I checked and found correct**
- On synthetic data, `svm` matches scikit-learn with a full PCA, `clusters` matches MNE at 100% of points, and `_auc` matches scikit-learn. `box` selects the expected rows and samples.
- The 2 mm voxel neighbourhood used for `code_all` equals MNE's.
- The excluded contacts, epochs, frequencies, boxes and CSP bands match the linked code at the cited commit.
- Every quote in the claims file is in the paper.
- I found no leakage. PCA, SVM and CSP are fitted on training trials only.
- The EDF units are microvolts and the 5 mV limit is applied in microvolts.

**C. What I could not check**

1. **The optimal number of components.** The smoothed validation curve and its maximum for the code's draw, plus the maximum recomputed from `n_components_dist.npz`, would have allowed it.
2. **Whether solver noise moves the 36.4%.** The significant count for all contacts with the randomized PCA under the five seeds would show this.
3. **The effect of the template tie-break.** The number of contacts with more than one gray matter label, and the Figure 9 counts under the code's choice, would show this.
4. **Agreement of electrode positions.** The largest distance between `electrodes.tsv` and the transformed `info.fif` positions, per patient, would settle it.
5. **Figure values.** No figures were supplied, so the means in Figure 3 and the label table in Figure 10 could not be compared.
6. **Real-data numbers.** I did not download the dataset or re-run the notebook, so its printed values are taken as given.
