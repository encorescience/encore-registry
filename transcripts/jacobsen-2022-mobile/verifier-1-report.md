## A. Outcomes

The main sample is 16 distinct recordings for behaviour and 15 for EEG. All 30 claims are listed: 16 reproduced, 11 partially reproduced, 2 not reproduced, 1 blocked.

| Claim | My outcome | Reason |
|---|---|---|
| terrain-difficulty-rating | reproduced | Medians are 2 and 1, T = 171, p = 0.00015, R = 1 (cell 15). The ratings come from the authors' JASP file, not the dataset. |
| stride-time-terrain | reproduced | p = 3.7e-7, ηp² = 0.830 and d = −2.14, both within tolerance (cell 17). With 19 restored people d = −1.87, outside tolerance. |
| stride-time-task | partially_reproduced | The effect holds (p = 0.0009). ηp² = 0.532 (needs 0.54 or more) and d = −1.03 (needs 1.07 or more in size) both miss (cell 19). The paper's values return only with its repeated recordings. |
| stride-time-no-interaction | reproduced | p = 0.25; every sample gives p ≥ 0.13 (cell 21). |
| stride-variability-terrain | partially_reproduced | p = 0.009 in the claimed direction, but ηp² = 0.374 and d = −0.75 miss (cell 23). |
| stride-variability-no-task-effect | reproduced | p = 0.17 (cell 25). One variant (19 restored, time limits only) gives p = 0.048. |
| stride-variability-no-interaction | reproduced | p = 0.77 (cell 27). |
| gait-detection-accuracy | blocked (data_missing) | There is no motion capture in snapshots 1.0.0 or 1.0.2, or in the OSF record. |
| gait-cycles-detected | reproduced | Reading (a) gives 211.2, 227.6, 236.5, 191.6 and 189.2, all within tolerance (cell 29). |
| eeg-preprocessing-yield | partially_reproduced | Six of seven values fit. Channels removed average 4.3, against 2 ± 0.5 (cell 34). |
| gpm-cz-pattern-all-conditions | reproduced | All signs hold in all four conditions, all variants and all seeds (cell 37). The ST-even beta effect is tiny (−0.07 and +0.03 dB). |
| gpm-terrain-effect | reproduced, fragile | p = 0.008, 20–28 Hz, 4–16% (cell 39). It becomes p = 0.087 once two misaligned gait clocks are corrected (B1). |
| gpm-terrain-cluster | partially_reproduced | Placement and signs hold under every seed. d = 1.313 fits under the first seed, but three of five seeds give 1.39–1.43, above 1.342 (cell 41). The beta cluster is gone after clock correction. |
| gpm-no-task-effect | reproduced, fragile | p = 0.15 (cell 43). It is significant in five of eleven variants, including all three with the released code's settings. |
| gpm-no-interaction | reproduced, fragile | p = 0.26 (cell 45). It fails with 19 different people (p = 0.019). |
| gpm-modulation-greater-uneven | reproduced | Alpha and beta are larger on uneven terrain under both readings (cell 47). Across participants, p = 0.23 and 0.14. |
| terrain-cluster-topography | not_reproduced | The largest absolute difference is at I1 (−0.39 dB), ahead of Cz (+0.35), under all five seeds (cell 49). Cz is the largest positive difference. |
| terrain-cluster-sources | partially_reproduced | The peak is in the left lingual region. The sensorimotor/cortex ratio is 0.935, below 1 (cell 51). |
| footprint-features-decrease | reproduced | All five features fall in every variant (cell 54). |
| footprint-distance | partially_reproduced | The test holds, but the median is 2.11 against 2.94 ± 0.294. No variant exceeds 2.30 (cell 56). |
| ersp-cz-power-decreases | not_reproduced | Only two of six band values are below 0 dB under either reading (cell 58). The released code's settings reach four or five. |
| ersp-double-support-broadband-reduced | reproduced | Reading (a) goes from 2.02 to 0.43 dB and (b) from 0.84 to 0.08, in 15 of 15 participants (cell 60). |
| ersp-beta-topography | partially_reproduced | Parts 1 to 3 hold, but the minimum is at Cz, not a parietal channel (cell 62). Part 3 is marginal (−0.058 dB). |
| ersp-beta-sources | partially_reproduced | Temporal and occipital activity fall. Afterwards limbic (43) and occipital (35) exceed parietal (28) (cell 64). |
| gpm-cz-artifact-attenuation-pattern | reproduced | All signs match in every variant and seed (cell 66). |
| gpm-cz-spectra-high-frequency-reduction | partially_reproduced | The reduction is larger above 30 Hz (0.435 against 0.069 dB). The low band is not negligible: ratios are 0.159 and 0.169, limit 0.10 (cell 68). |
| gpm-beta-topography | partially_reproduced | The neck mean falls from 1.39 to 0.36 and stays above the median. The highest non-neck channel is Oz, together and in each condition (cell 70). |
| gpm-beta-sources | reproduced | Occipital is highest without attenuation (82) and falls to 19 (cell 72). |
| supp-pipeline-comparison | partially_reproduced | E has the largest decrease, but only 4 of 10 values fit (cell 76). D beats E under one of five clustering seeds. |
| supp-dipolar-clustering-similar | reproduced, weak | Both windows are positive (+0.071 and +0.006 dB) (cell 78). The second is near zero, and one of five seeds is only partial. |

## B. Problems

1. **[affects a conclusion] Two recordings enter the main EEG analysis with wrong gait timing** (cells 9, 10, 32).
   - In sub-017, head-acceleration locking is 0.01–0.10, against 0.64 or more in the well-timed recordings. In sub-011 the phase lag drifts from 0.16 to 0.44 of a stride.
   - Keeping the stored events follows the criterion and is stated. But these two people's gait-cycle maps are not aligned to real heel strikes.
   - Correcting them changes gpm-terrain-effect from p = 0.008 to 0.087, and removes the beta cluster and its topography.
   - With 19 people and corrected clocks the significant cluster is at 6–14 Hz, 22–45%, not in beta. The conclusion must say this.

2. **[affects a conclusion] The choice of sample decides several outcomes** (cells 12, 32).
   - Dropping the repeated recordings is right, and the evidence is strong: identical checksums, and identical rows in the authors' file.
   - It leaves 15 people, so the "no effect" claims have less power than in the paper.
   - The 19 restored people change gpm-no-interaction to not reproduced and terrain-cluster-topography to reproduced. They also move stride-time-terrain outside tolerance.

3. **[affects a conclusion] The d of the terrain cluster depends on the random draw in channel rejection** (cell 41). Three of five seeds fall outside tolerance. Reporting only the first seed's "reproduced" would overstate the result.

4. **[affects a conclusion] Channel rejection removes about twice as many channels as the paper** (`bad_channels`, cell 32).
   - The mean is 4.3 and the maximum 9, against 2 and 5. Fz is rejected in 12 of 19 recordings.
   - By reading, the function follows clean_rawdata's rule and defaults, and seeds do not explain the gap. The cause is not investigated.
   - It decides eeg-preprocessing-yield and feeds every EEG result.

5. **[does not affect a conclusion] The claims file and notebook misdescribe the significance level of the authors' cluster test** (gpm-terrain-effect criterion, `cluster_test`).
   - EEGLAB 2020.0 sets `correcttail = 'alpha'`. FieldTrip then returns one-tail p-values without doubling them.
   - The authors' scripts threshold those at 0.05, which is a two-sided level of 0.10. The notebook doubles p.
   - Halving p leaves the main outcomes unchanged: terrain 0.004, task 0.075, interaction 0.13.
   - It would make the clock-corrected terrain test significant (about 0.044), in a 6–10 Hz cluster. The "released code" rows therefore do not reproduce the authors' decision rule.

6. **[does not affect a conclusion] The printed values for pipelines C and D probably come from a bug the notebook does not mention** (cell 76).
   - In `task_gaitERSP_cluster.m`, `pop_subcomp(EEG, find(kpClust), 0)` removes the first one or few components instead of keeping the cluster.
   - This would explain why the printed C and D rows look like raw data, while the notebook's do not (feature C is 1.03 and 1.00, against 1.94 and 1.79).
   - The notebook follows the supplement's text, which is right. C and D values are not among the ten judged.

7. **[affects a conclusion] The topography claim turns on using absolute differences** (cell 49).
   - The notebook follows the criterion. The paper does not say whether "greatest effect" is signed.
   - On the signed reading, Cz is the largest in the main analysis and all seeds. That reading should be stated beside the outcome.

8. **[does not affect a conclusion, as far as shown] ICA convergence is not reported** (`decompose`).
   - Picard replaces AMICA and is capped at 100 full-data iterations. `n_iter` is stored but never printed.
   - The substitution is stated and reasonable, since only eye components are removed. Fewer muscle components pass 90% than in the paper (2.53 against 6.74), which bears on pipeline B.

9. **[does not affect a conclusion] ersp-cz-power-decreases depends on two code faults** (cell 58).
   - Averaging rejected strides as zeros lowers the ERSPs, and the zapline output is discarded.
   - With both included the claim becomes partially reproduced. This is a likely source of the paper's result and worth stating.

**Checks that passed**
- **Synthetic tests:** `rm_anova`, wavelet width and amplitude, high-pass gains, stride resampling, `spca`, `zapline` and `strides` behaved as expected. `cluster_test` gave 6% false positives in 150 null runs.
- **Against the authors' code:** footprint channels, sample windows and formulas match.
- **Channel order:** it is identical in all 19 channel tables and matches the source-kernel template's channel list. The notebook never checks this.
- **Data origin and leakage:** results derive from loaded data. The typed-in numbers are the paper's values and tolerances. No train/test split is involved.

**Blocked claim**
- I listed the files of 1.0.0 and 1.0.2 through the API. They hold only EEG, events, channel, electrode and participant files.
- The OSF top level holds four experiment scripts and a stimuli folder.
- Channel tables list 64 EEG and 3 head-acceleration channels. Sub-018 has six undocumented extra channels, but without motion capture no part of the claim can be tested.

## C. What I could not check

- **ICA convergence and eye-component choice:** print `n_iter`, the final gradient, and the IClabel eye probabilities per recording.
- **Why Fz and others are rejected:** print, per channel, the share of windows below 0.8 correlation and the line-noise z. A comparison with clean_rawdata itself on one recording would help.
- **How much each misaligned recording drives the terrain effect:** add a run without sub-011 and sub-017, and a leave-one-out table of p, cluster extent and d.
- **Clock correction:** print the locking and lag of these two per condition after correction. Only pooled values are shown.
- **The authors' decision rule:** print undoubled p-values for the released-code rows.
- **ASR, IClabel, dipole fits and clustering:** I read these but did not run them. A comparison of `asr` with the asrpy or MATLAB output on one segment would settle the first.
- **The real data path:** I did not download recordings or re-run the notebook, so I rely on its printed outputs.
