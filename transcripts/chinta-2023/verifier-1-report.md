Verifier report, round 1: doi:10.1038/s41467-023-41755-z, DANDI:000301 version 0.230806.0034.

The claims file has 40 claims. The notebook tests 22 and treats 18 as blocked, and the ids match. I read the stored outputs, ran the helper functions on synthetic data and queried the archive's API. I did not download or stream any data file.

## A. Outcomes

"K, a, i" means contact classes from whisker kinematics, trough-to-trough window, movement types tested alone.

| Claim | My outcome | Reason |
|---|---|---|
| tactile-responsive-fraction | reproduced | K, a, i gives 61.8% (mean over mice), just inside 61 to 73%. 11 of 24 readings pass. Every pooled-trial reading (ii) fails, at 42 to 60%. |
| running-and-whisking-rates | blocked (data_missing) | No running speed is available. The whisking half can be tested and misses 19 ± 1 Hz: 13.4 and 13.9 Hz by cycles, 10.2 Hz by highest peak (cell 32). |
| fig1a-whiskers-track-surface | reproduced | The order holds in 9/12 mice (all still time, p = 0.0095) and 7/12 (sustained window, p = 0.0081). M26, M27 and M38 fail in both. |
| figs1c-whisk-frequency-stable | reproduced | ANOVA p = 0.96 and 0.97, or 0.90 and 0.97 with a fixed split at 11 Hz. Peaks in M37 (4.2/7.4 Hz) and M38 (17/22 Hz) are not the paper's pair unless the fixed split is used. |
| fig2a-no-transient-without-contact-change | partially_reproduced | 17.0% of neurons are transient without a contact change, against 61.4% with one, and the share is lower in 7/7 mice. This is above the 5% limit. One of 8 readings (K, b, ii) fails the "every mouse" condition. |
| fig2-single-whisker-sufficient | reproduced, low confidence | Gains p = 6e-9 and losses p = 1e-4 (window a); both also hold in window b. "Single" means one tracked whisker (B5). |
| figs2b-gow-preferred | reproduced | K, a, i gives 52.1% with mouse set ii, and GoW is the top preference. 12 of 48 readings meet both conditions; GoW is top in 45. |
| fig2c-transient-larger-than-self | reproduced | The transient rate is higher at p < 0.0001 in 24/24 readings. |
| fig2c-mean-rates | partially_reproduced | With exchanged labels, the self rate matches (10.8 or 10.1 against 10.4 ± 0.7). The transient rate, 13.1 to 16.5, never reaches 17.7 ± 1. Nothing matches the labels as printed. |
| figs2c-whisker-trimming | partially_reproduced | The share falls in both mice in 48/48 readings, and no reading has both values within tolerance. This depends on where trimming starts in M38 (B1). |
| fig2d-gow-and-low-facilitated | reproduced | K, a, i gives 51.4% (all movements pooled) or 46.9% (largest response), within 42.7 to 52.1. Opposite signs (42 to 45%) exceed both-lower (5%). 10 of 24 readings pass. |
| fig2g-consecutive-gow | blocked (metadata_insufficient) | No whisker labels are deposited. A partial test was possible (B7). |
| figs3-velocity-no-effect | blocked (data_missing) | No file is labelled as having two velocities. Absence was not fully shown (B8). |
| figs4e-gow-whisker-number | not_reproduced, low confidence | The raw rate differs at p = 1e-5 in window a and p = 0.19 in window b. The window a result is probably a window artefact (B3). The two-against-six comparison cannot be run. |
| figs4f-low-whisker-number | partially_reproduced, low confidence | More whiskers give a larger response in window a (p = 0.014), but not in window b (p = 0.08). The second group is not testable. |
| fig3e-external-over-self-gow | blocked (metadata_insufficient) | No touch times are deposited, and 2 of 4 mice are absent. The sign changes with the detector and the baseline. |
| fig3b-almost-all-prefer-external | blocked (metadata_insufficient) | Same reason. The share is below 90% in all 48 readings (28.6 to 78.6%). |
| figs5d-pretouch-rates-equal | blocked (metadata_insufficient) | Same reason. All 8 pooled readings point to "not reproduced" (p ≤ 0.04). |
| figs5e-raw-touch-rates | blocked (metadata_insufficient) | Same reason. All 8 pooled readings point to "reproduced" (p ≤ 0.011). |
| fig3d-curvature-similar | blocked (metadata_insufficient) | Same reason. All 4 detectors differ when pooled (p ≤ 1.5e-6). M50 drives this; M52 has p ≥ 0.22. |
| figs5c-angle-no-correlation | blocked (metadata_insufficient) | Same reason. M52 has a significant R of 0.42 to 0.60 (responsive units) under all 4 detectors. |
| fig3f-external-faster-rate | blocked (metadata_insufficient) | Same reason. The three curvature detectors give the opposite sign, and the position detector gives p = 0.69. |
| fig3g-run-speed-differs | blocked (data_missing) | No running speed is available. |
| fig4d-external-over-self-matched, fig4c-kinematics-matched, fig4d-self-response-scales, fig4e-repetition-rate-equal, figs6c-external-habituation, figs6c-self-stable | blocked (data_missing) | The 14 files are 12 main mice (873 units) and M50 and M52. No file matches the pneumatic one-whisker experiment. |
| fig5e-transient-habituation | reproduced | The largest GoW movement gives p = 2e-12, n = 255. Taking each GoW movement in turn is weaker (rank 2: p = 0.042 or 0.074; rank 3: p = 0.22 or 0.70). Over mouse means, p = 0.061. |
| fig5e-self-response-stable | reproduced | p = 0.18 for the adopted choice. It fails with N classes (p = 0.014) and O classes (p = 0.0024) under the same drift rule. |
| fig5-gow-interval | reproduced | 67.4 ± 3.5 s for the selected movement, over 10 mice where the paper has 8. |
| fig5b-whisking-stable | not_reproduced | p = 0.035 (window a) and 0.012 (window b). The slope is small, 0.3% of range per repetition. Only O, window a passes (p = 0.059). |
| fig5f-spike-amplitude-stable | blocked (data_missing) | The units table has no amplitudes or waveforms. |
| fig6a-decoding-accuracy | reproduced | M42 peaks at 96% (defaults) and 89.4% (simultaneous trials), against a lower limit of 89.1%. The timing condition is only clearly met with simultaneous trials (B4). |
| fig6a-chance-before-motion | reproduced, borderline | M42 averages 36.1% over 5 seeds, limit 36.7%; one seed gives 36.95%. Simultaneous trials (36.99%) and z-scoring first (37.25%) fall outside. The chance level, 33.3%, matches the paper's. |
| fig6b-self-persistent-external-transient | partially_reproduced | In assignment 1 the peaks are unequal (71% against 95%), but the time course holds. Assignment 2 fails both parts. |
| fig6d-accuracy-follows-contact-change | partially_reproduced, low confidence | No reading matches the values. The group order fails at the adopted threshold but holds at the other five listed (B2). |
| figs7b-self-code-persists | reproduced | All three groups are above 36.7% in every run. The lowest is 38.1%. |
| figs8d-whisker-map | reproduced | M41 matches the shank counts 30/23/43. The W1/W3 gain peaks on the posterior shank (62 against 14). The W4 gain peaks on the anterior shank (15 against 7). This holds for all three baselines. |

## B. Problems

1. **[affects a conclusion]** Cells 48 and 49, `intact`: trimming in M38 is assumed to start at trial 206.
   - The notebook's own cell 10 shows the response unchanged in trials 206 to 233 (3.0 against 3.5 spikes/s) and gone from trial 234.
   - The trial 234 variant was run only for K classes, window a. With window b and pooled trials, M45 already gives 68% before and 4% after, so M38 could bring both means within tolerance. That could change the outcome to reproduced.

2. **[affects a conclusion]** Cells 28 and 87, `CONTACT_THRESHOLD = 2.0`: the fig6d order depends on this value, and decoding was not repeated at other thresholds.
   - I regrouped the printed per-mouse peaks (seed 0, external not sustained, reading b) using cell 28's groups. The unit classes stayed as computed at threshold 2.

   | Threshold | All | Half | None | Order holds |
   |---|---|---|---|---|
   | 0.5 and 1 | 56.7 | 52.5 | 48.3 | yes |
   | 2 (adopted) | 56.7 | 48.0 | 50.2 | no |
   | 3 | 61.0 | 48.0 | 44.2 | yes |
   | 5 | 56.6 | 52.5 | 44.2 | yes |
   | 7 | 56.6 | 49.0 | 45.0 | yes |

3. **[affects a conclusion]** `transient_window`, cells 30 and 55: one window from pooled movements can miss the response to a movement with a different latency.
   - M40's window is 0.35 to 0.80 s, but its rostral return peaks at about 0.17 s. M42's is 0.40 to 0.85 s, with a rostral return peak near 0.1 s. M41's is 0.05 to 0.30 s, with a return from location 4 peaking near 0.37 s.
   - M40's one-whisker gain therefore reads 10.4 spikes/s, against a peak of 16.3 in cell 5. This feeds the figs4e and figs4f results.
   - M37's window (0.65 to 0.95 s) follows no clear peak. I reproduced the failure on synthetic data. A single window per mouse is the paper's rule, but the paper checked it by eye and against kinematics.

4. **[affects a conclusion]** Cell 81: the fig6a timing condition is never evaluated.
   - Under the defaults, M42 peaks at 0.26 to 0.28 s. That is after movement ends (0.254 s) and before its window starts (0.40 s).
   - With simultaneous trials it peaks at 0.24 s and passes.

5. **[affects a conclusion]** `contact_index`, `whisker_sets`: the contact labels are weakly validated.
   - Two of 21 free-air whiskers score 20.6 and 40.2, far above the threshold of 2.
   - M42's rostral return is labelled "no change", yet the population rate rises from 7.8 to 23.3 spikes/s.
   - The groups are 3/4/5 mice, where the paper has 2/6/4.
   - Whisker counts cover only the 1 to 4 tracked whiskers. M45 has one tracked whisker, and its move out of the whole field counts as "single-whisker".
   - The notebook states that K is an assumption, but not this limit on the counts. It bears on fig2a, fig2-single, figs4e, figs4f and fig6d.

6. **[affects a conclusion]** Cells 59 to 71 and the `sc_touch.py` docstring: the reason given for blocking the Fig. 3 claims is partly wrong.
   - "The results change with the threshold" is true for fig3e and for partial against not in fig3b. The criterion result for figs5d, figs5e, fig3d, figs5c and fig3f is the same under all four detectors when pooled.
   - The sound reasons are that touch times are not deposited, two mice are missing, and self touches are not validly detected in M50. Its population step at self onset is -0.4 to -1.6 spikes/s under every detector.

7. **[affects a conclusion]** Cell 53: the fig2g search covers only the excursion and return of one trial.
   - By the notebook's own labels, a rostral return followed by a caudal excursion in the next trial gains different whiskers in M41 (W1 and W3, then W4). The same appears to hold in M27 (W1, then W2).
   - figs8d accepts the same kinematic labels for M41, so the two claims are treated inconsistently.

8. **[affects a conclusion]** Cell 14: the velocity experiment is declared absent without checking for two speeds within a mouse.
   - The 5th to 95th percentile of movement duration is 207 to 325 ms in M36 and M37, and 254 to 370 ms in M38. The other main mice also have long moves, probably to location 4.
   - Durations are not split by location.

9. **[affects a conclusion]** Cell 79: positions are averaged per repetition and then scaled to range. The Methods average an already normalized position. The scaling sets each mouse's weight in a t-test with p = 0.035 or 0.059, so the alternative should be run.

10. **[does not affect a conclusion]** Cell 38: "responsive" is defined on GoW/LoW movements only, so the comparison with no-change movements favours GoW/LoW. The criterion implies this selection.

11. **[does not affect a conclusion]** Cell 30: a neuron counts if any of up to 8 movement types is significant.
    - On flat synthetic Poisson data with 6 types, the ANOVA alone flags 27% of neurons and the sustained class 16%.
    - The notebook's own reference is 12 to 14%, which should accompany the 61.8%.

12. **[does not affect a conclusion]** `whisk_range`, `bouts`: the centred 100 ms filter marks whisking onset early, by 36 ms in my synthetic test. The "50 ms in air" baseline is then mostly rest, which inflates the self response in fig3e reading (a).

13. **[does not affect a conclusion]** `touches`: the docstring says 10th percentile for the contact angle, but the code uses the 25th. The phase test uses only the first whisker, though M50 has three.

14. **[does not affect a conclusion]** Cells 32 and 36, `spectra`: for the center location, frames before the excursion and after the return are joined, which adds phase jumps.

15. **[does not affect a conclusion]** Most tests treat neurons as independent. Fig. 5e is the one case where the mouse-level test was shown, and it is not significant. This follows the paper.

**Checks that passed**
- `anova_tukey` matches SciPy with no mismatches, and `svm_predict` matches sklearn's SVC on 3,000 predictions.
- `decode` stays near chance on null data in all modes. I found no leakage between training and test folds.
- The M36 and M37 radian conversion is justified by the stored ranges.
- All reported numbers derive from the loaded data.
- I found no place where the claims file misreads the paper.

**Archive check for blocked claims**
- The pinned version has 14 files, one per subject, and the draft has the same count and size.
- The version summary, and the two asset records I opened (M41, M52), list only Units, SpatialSeries, Position, ElectrodeGroup and ProcessingModule.
- This is consistent with no running speed, amplitudes or Fig. 4 files. The metadata cannot exclude them inside a file.

## C. What I could not check

1. Whether treadmill speed or touch events sit elsewhere in the files. The notebook lists only `processing/behavior`, `units` and `trials`. A full listing of HDF5 groups for one file per experiment would settle it.
2. That location 1 is caudal, 3 is rostral and 4 is outside, and that a larger angle is more rostral. No output shows this. Printing the `surface_location` column description would.
3. The M38 trimming result from trial 234 with window b, and with N and O classes. Adding those rows to cell 49 would settle B1.
4. fig6d with unit classes, windows and groups all recomputed at thresholds 0.5 to 7.
5. figs4e and figs4f with a window set for each movement type, or a peak response.
6. Whether any mouse has two movement speeds. Durations by mouse, kind and location would show it.
7. Whether the kinematic contact labels are right. Curvature against angle for each whisker and location, or video frames, would help.
8. The main figures and Source Data file, which are not in my materials.
