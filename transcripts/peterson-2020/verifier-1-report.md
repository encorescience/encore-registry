**A. Outcomes**

Tally over the 16 claims in the claims file: 6 reproduced, 1 partially reproduced, 4 not reproduced, 5 blocked.

| Claim | My outcome | Reason |
|---|---|---|
| mcat-trial-counts | reproduced | Cell 16 gives 150 trials for sub-02 and 160 for the other nine, with MCATs 85/150 = 56.667% and 90/160 = 56.25%. I recomputed both thresholds. The short run is run 3, not RUN4 as the paper says (cell 10). |
| emg-one-subject-excluded | blocked (metadata_insufficient) | S13's cue times are missing. The 10 retained subjects have 0% contaminated trials (cell 19). With cue times borrowed from other runs, S13 gets 36 to 56%, and more than half of its trials in only 6% of combinations. |
| fig7-filter-removes-50hz | reproduced | Reading (b) holds in 50 of 50 runs, with ratios of at most 0.052 (cell 21). Reading (a) fails: a residual 50 Hz peak remains in 22 of 50 runs with 2-s segments. |
| fig7-50hz-noise-2-to-4-times | reproduced | With 2-s segments, runs of five subjects fall within 1.8 to 4.4 under reading (a) and of four under reading (b) (cell 23). Some runs exceed the range, up to 8.97. |
| fig8-csp-variance-separation | reproduced, fragile | It holds for 6 of 10 subjects under some readings, which meets "more than half under one reading". The adopted reading gives 5 of 10, and the count runs from 4 to 6 across seeds (cell 39). |
| fig9-csp-accuracy | not_reproduced, near miss | At the claim's seed, 0 of 16 readings are within 71.03 to 75.27. They run from 75.32 to 77.95, so the lowest misses by 0.05 points, and all are above the paper's value (cell 27). See B1 and B2. |
| fig9-pfbcsp-accuracy | reproduced | 20 of 32 readings are in tolerance. The adopted one gives 75.65 and stays in tolerance on all five seeds (cell 29). |
| fig9-ptfbcsp-accuracy | not_reproduced | 0 of 32 readings are in tolerance on any of five seeds. The highest is 80.34 against a lower bound of 80.72, and the adopted reading gives 74.07 (cell 31). |
| fig9-time-frequency-improves | not_reproduced, rests on an assumption | PTFBCSP exceeds CSP in only 13 of 32 readings. The adopted reading gives -1.52 points, negative on all five seeds (cell 35). See B3. |
| fig9-subject9-below-mcat | not_reproduced | sub-10 scores 57.50 to 60.94% at the claim's seed, above 56.25% in all 16 readings (cell 37). It is the lowest-scoring subject under the adopted reading. See B2. |
| comparable-to-clinical-grade | blocked (data_missing) | The Ant Neuro recordings are not in the snapshot or the linked repositories. |
| noisy-signals-same-accuracy | reproduced | Differences are -0.36, -0.07 and +0.14 points, against bounds of 2.12, 1.82 and 3.08. They stay within bounds on all seeds and with log variance (cell 41). |
| fig10-maps-contralateral-motor | partially_reproduced | The PFBCSP pattern peaks at C3 or a neighbour in up to 70 of 100 training sets, and CSP in at most 30 (cell 44). PFBCSP passes only with "filter, then cut, zero-phase"; the adopted reading gives 15 to 25. |
| fig11-kviq-no-correlation | blocked (data_missing) | `participants.tsv` holds only ID, gender, age and handedness. No KVIQ scores are deposited. |
| cost-10-to-20-percent | blocked (data_missing) | The paper gives no prices and names no comparison device for the cost. |
| unstable-communication | blocked (data_missing) | There is no log or count. The criterion sets no outcome. |

**Chance level.** The paper's MCATs match the notebook's. Decoding before the cue averages 50.0% (cell 7).

**Archive check for blocked claims.** I queried the API for snapshot 2.0.2.
- It has 160 files: 50 EDFs, their sidecars, top-level metadata and one demo notebook. By file name and metadata it holds no EMG, KVIQ, S13 or clinical-grade data.
- The linked MI-OpenBCI repository has S13 EMG but no S13 EEG, so S13's cue times are missing there too.
- The only testable part of a blocked claim is that the 10 retained subjects are not contaminated, which cell 19 shows.

**B. Problems**

1. **[affects a conclusion] "Three spatial filters" was never run (cell 27, `cv_csp`; claims file O2).**
   - The paper says "the number of spatial filters in CSP was set to 3". The claims file reads this as three pairs and says three filters in all "cannot be run".
   - It can be run under stated choices: two from one end and one from the other, both ways, or the three eigenvalues furthest from 0.5.
   - The best reading misses tolerance by 0.05 points, so this could change fig9-csp-accuracy. It could also change fig9-subject9-below-mcat and fig9-time-frequency-improves.

2. **[affects a conclusion] The unfiltered signal was not run as a reading for the accuracy claims (cells 5, 6, 27, 37, 41).**
   - Cell 5 shows that the epochs the authors released as "filtered" match the recorded, unfiltered signal. The authors' own input may therefore have been unfiltered.
   - The criterion (M2) and the authors' `GenerateData.m` both specify the 1 to 40 Hz filter, so my outcomes stand as the claims file is written.
   - On recorded signals, sub-10's CSP accuracy is 55.9% (seeds 54.7 to 56.4), below the MCAT. The CSP average drops by 0.36 to 0.66 points, enough to reach tolerance in the closest readings.
   - Any conclusion on fig9-csp-accuracy and fig9-subject9-below-mcat should state this.

3. **[affects a conclusion] fig9-time-frequency-improves depends on the choice between variance and log variance (cells 24, 35).**
   - Variance features give a gain in 2 of 16 readings, and log variance in 11 of 16. With log variance and GSDA (a), all 8 readings are positive, from 0.07 to 3.45 points.
   - Adopting variance follows the paper's text. The claims file says the toolbox the paper names computes the logarithm.
   - The adoption is reasonable but is an assumption, and the conclusion must say so. No reading reaches 83%.

4. **[affects a conclusion] The fig8 and fig10 outcomes each rest on a subset of readings (cells 39, 44).** Both fail under the adopted reading and pass only because the criteria accept any one reading. This should be reported with the outcome.

5. **[affects a conclusion] The GSDA settings are not the paper's (O5).**
   - They come from the first author's example code, because reference [26] could not be read. The PTFBCSP failure is therefore a failure under two assumed settings.
   - The shortfall is not explained by a porting error (see the checks below).

6. **[does not affect a conclusion] The EMG detector is insensitive in some subjects (cell 18).** It flags none of the real grasps in RUN0 for sub-02, sub-03, sub-04 and sub-09. sub-09 shows no grasp-related rise at all, so its 0% contamination is weak evidence.

7. **[does not affect a conclusion] `gsda` omits the class priors that O5 specifies.** It uses the midpoint between class means. This matters only when training classes are unequal. With 76 against 70 trials, adding the prior changed no predicted label in my tests.

8. **[does not affect a conclusion] The helper docstring overstates one check.** It says the notebook shows epochs match the released ones "sample for sample". Cell 5 shows a median correlation of 1.0 on C3 only.

9. **[does not affect a conclusion] The leakage diagnostic does not explain the paper's values (cell 32).** Learning filters on all trials gives 81 to 83% for CSP and 92 to 97% for PTFBCSP, both above the paper. It is correctly labelled as a diagnostic.

**Claims file against the paper.** The only misreading I found is the "cannot be run" statement in O2 (B1). The paper's RUN4 is run 3 in both the dataset and the linked repository.

**Helper checks on synthetic data**
- `csp`, `lda_weights`, `held_out_variances` and the 0.5 s window start matched independent calculations to numerical precision.
- `gsda` matched my own port of `gslda.m`, `BestBeta.m` and `larsen.m`, with relative error below 1e-12 and no differing labels. This covered both settings with 34 and 170 features, except setting (b) with variance features at 170.
- Class-free noise decoded at 52 to 53%, near chance, on one synthetic dataset.
- I found no leakage in the cross-validation code. Filters, scaling, GSDA and LDA are all fit on training folds.
- The EMG functions follow the linked Matlab code on reading; I did not run them.

**C. What I could not check**

1. **Three-filter CSP.** Needs a table of averages and sub-10 accuracy for each three-filter choice, over all O1, O3 and O6 readings.
2. **Unfiltered input.** Needs the CSP, PFBCSP and PTFBCSP tables on recorded signals over all readings and seeds, with sub-10 listed.
3. **Exact match to the released epochs.** Needs the maximum absolute difference over all channels, trials and samples.
4. **EMG timing.** Needs the RUN0 envelope aligned to cues for each subject, with an estimated EMG-to-EEG offset.
5. **The paper's figures.** Figures 9 to 11 were not supplied, so per-subject accuracies, maps and correlations could not be compared.
6. **The RCSP toolbox and reference [26].** I did not read either, so the toolbox defaults and the paper's true GSDA settings are unverified.
7. **The search for the clinical data.** I checked the linked repositories, the authors' GitHub listings and two Zenodo queries, but not DataCite. The notebook states its own search in prose with no output, so the queries and results should be printed.
