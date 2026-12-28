## A. Outcomes

The claims file has 56 claims. The notebooks test 37 and block 19. "Seed 0" is the claim's own seed.

| Claim | My outcome | Reason |
|---|---|---|
| cluster-identity-link | reproduced | All 240 features match the code release within 3.1e-5 SD. S6 shares match for 45/45 clusters with outliers left out of the denominator (34/45 on time over all segments). |
| segmentation-durations | reproduced | With reference RF010-00 of 22 Dec: 44,727 segments, median 373, mean 696, quartiles 200/813 ms. This rests on inferring the reference; only 5 of 32 references pass all five values, and the pooled reading fails (51,337; 337 ms). |
| pca-30-components | reproduced | "Smooth" returns 30. GCV, the function's default, never turns (230), and the lowest smooth error is at 38. |
| gmm-48-clusters | reproduced | Full covariance is best, at 50 components. Reduced grids with other seeds give 50, 48, 52 and 48. |
| outlier-segments-share | reproduced | 1.697% of segments and 3.694% of time; identical to the deposited flags. |
| fig1c-outliers-wet-dog-shakes | partially_reproduced | No reading gives both 17% and 21%. Shakes are the largest class only with neighbours left out (67.6% max, 44.4% mean). |
| sparse-clusters-share | reproduced | Clusters 36, 35 and 31 have the largest traces: 2.06% and 0.99%. |
| s2-cpd-beats-fixed-windows | reproduced | Outliers removed: windows win before ablation at all four K, change points win after at 25, 48 and 100. Outliers kept: the "before" half fails at 25, 48 and 100, so that reading is partial. |
| s3-gaussian-kernel-isolates-shakes | partially_reproduced | By the segment holding the shake, Gaussian is closer in 26–85% of shakes, depending on settings. By nearest change point, it is closer in only 2–27%. |
| s2c-parallel-cpd-equivalent | reproduced | Adjusted Rand index is at least 0.996 from 5 min; null 0.31. |
| fig1d-category-shares | reproduced | 17.98/35.65% and 18.95/22.65%. |
| fig2a-rapid-rotation-clusters | reproduced | Heading angle, sparse clusters left out: 18 clusters, 178.9 ms, 37.31%, 10.85%, with a trough at 125–175 deg/s. |
| fig2b-constant-rotation-angle | reproduced | 16 clusters: r = 0.033, p = 0.90. Mean is 42.8 over 18. |
| fig2b-duration-falls-with-speed | reproduced | r = -0.864, p = 1.6e-5, n = 16. |
| fig2c-pitch-separates-categories | reproduced | Grooming at most -50.4, orienting -43 to -14, rearing at least 9.3 degrees. Grooming azimuth speeds are at most 84, against an orienting median of 218. |
| fig3a-fastest-clusters | reproduced | Share is 70.1% frame to frame; smoothed is 74.9%, just over the 74.8 limit. Sparse cluster 36 ranks third (second when smoothed), but Fig 3A shows no such point, so I rank without it. |
| fig3a-idle-clusters-immobile | reproduced | Immobile share is 0.553 (6), 0.443 (38), 0 elsewhere. Mean durations are 1.87 and 4.54 s. |
| fig3c-rapid-locomotion-step-rhythm | reproduced | a_nG,z peaks at 6.2–6.4 Hz (46) and 7.1–7.6 Hz (13), and is the largest axis in standardised units. In g, x narrowly exceeds z for 46 (2.39 against 2.37). |
| fig3d-sniffing-locomotion-10hz | reproduced | 9.3–9.7 Hz and 9.33 Hz, each the largest of its sensor. |
| fig3e-sniffing-locomotion-pitch | reproduced | Median -42.2, mean -42.6; clusters 46 and 13 are at -14.8 and -0.8. |
| fig3f-roll-bimodal-in-rapid-locomotion | reproduced | Modes at -3.8 and 8.7 match the figure, not the text's 5–10. Cluster 37 has one mode. Both signs occur in 32/32 blocks. |
| locomotion-roll-follows-turning | reproduced | r = 0.154, p = 9e-17. The sign was checked against video. |
| fig4b-high-sniffing-clusters | partially_reproduced | With the printed deg/s, the best reading has 6 of 7 clusters but the wrong order. See B1: rad/s meets the full rule. |
| fig4c-sniffing-pitch-bimodal | reproduced | Modes at -43.9 and 50.8 around rest at -18.2. The other clusters have one mode. |
| sniffing-peak-frequencies | reproduced | Over clusters: 9.43 and 9.06 Hz. Over segments, pitch velocity fails (5.39) unless the search is limited to 5–15 Hz. |
| fig5a-roll-yaw-coupling | reproduced | r = 0.950 (34) and 0.954 (31). Residuals are 0.60 in grooming, 0.07 elsewhere. |
| fig5a-body-licking-tilt | reproduced | Clusters 0, 17 and 26 have rolls of 101–115 degrees; the next is 43. All have negative pitch. |
| fig5c-body-licking-4hz | not_reproduced | The a_nG,x peak of cluster 17 is at 7.85 Hz, with 4 Hz second, in every reading. ω,x does show 3.92 then 7.58 Hz; see B2. |
| fig6a-hmm-16-states | partially_reproduced | Seed 0 gives 17, but other seeds give 10, 16, 7 and 11. Baum-Welch gives 18, outside tolerance. See B3. |
| fig6b-transitions-within-categories | partially_reproduced | Both parts hold for seed 0 only when categories use summed emission. By most likely cluster, the first part fails in all six models. |
| fig6c-characteristic-sequences | partially_reproduced | Seed 0 completes 2 of 4 sequences. Other models complete 0–3. |
| s8-hmm-groups-left-right | reproduced | 4 pairs for seed 0, 5–6 in the other models. Shuffled states reach 4 in 1.35%. |
| s11-hmm-splits-mixed-clusters | not_reproduced | It fails in all five Viterbi models. Baum-Welch meets the rule for cluster 19 only. |
| s12b-kpms-fewer-syllables | reproduced | 23/36 for time and 23/43 for instances, from the deposited syllables, not a new fit. |
| s12a-kpms-instance-durations | partially_reproduced | Median 366.7 ms. Intermediate share is higher (0.348 against 0.336). Strictly under 0.2 s it is lower (0.215 against 0.243). |
| dissect-kpms-rand-index | reproduced | 0.174, inside 0.171–0.209. Adding the S13 5% exclusions gives 0.166 or 0.356, outside. |
| kpms-misses-fine-motifs | partially_reproduced | Substitute test. No common syllable is mostly scratching, hindpaw licking or shakes. Body licking and facial grooming overlap by 0.43–0.62, and share a main syllable in some rats. |
| fig1f-cluster-purity, fig1c-categories-split, s12c-random-selection-purity, fig5b-grooming-components, s12f-syllable-purity-robust, s12g-category-purity, s12-category-granularity, s13-agreement-by-category | blocked: data_missing | I listed all 585 archive files: rat IMU, pose and exports only. There are no observer labels or videos. "kpms_label" files hold syllable numbers. S13 also lacks a category for each syllable. |
| mouse-gmm-33-clusters, fig7b-new-regions-under-ldopa, fig7c-susm-similar-before-ldopa, fig7c-susm-falls-after-ldopa, pd-ipsiversive-rotations, lid-contraversive-rotations, fig7d-rotations-track-susm, fig7e-pre-treatment-susm-predicts-rotations, fig8a-overused-clusters, fig8e-upward-movement-roll-bias | blocked: data_missing | No mouse file is in the archive, and the paper's data statement names no other deposit. Nothing is testable. |
| dissect-faster-than-kpms | blocked: other | It needs a GPU and a timed Keypoint-MoSeq run. The DISSeCT CPU half could have been timed. |

The paper states no chance level for any selection.

## B. Problems

1. **[affects a conclusion]** fig4b (`clusters.ipynb` cell 42).
   - The rad/s medians (37: 0.736, 16: 0.283, 40: 0.259, 7: 0.244, 14: 0.212) match the box medians I read from Fig 4B. The deg/s values are about ten times smaller (0.071 for 37).
   - The paper almost certainly computed eta in rad/s and misprinted the unit. Under rad/s the claim is fully reproduced.
   - The claims file fixes deg/s and offers only g or mg. It misses that WaveletComp standardises the signal, which I confirmed in its source.
   - The "adopted" reading is the best of 12 with the printed unit. The other 11 give at most 4 of 7, so the partial outcome depends on that choice.
2. **[affects a conclusion]** fig5c (cells 52–53).
   - Fig 5C3's a_nG and ω panels for cluster 17 appear swapped. The figure's "a_nG" peaks (about 900, 400 and 700) match the notebook's mean power for ω (888, 403, 691). Its "ω" peaks (about 430 and 310) match a_nG x and y (427, 312).
   - The claims file takes its a_nG,x criterion from this figure. The 4 Hz rhythm with an 8 Hz harmonic is present, but in angular velocity.
3. **[affects a conclusion]** Viterbi training cannot select the number of states (`hmm.py` `fit`, `sequences.ipynb` cell 5).
   - On my synthetic sequence with 6 true states, `hmm.grid` with Viterbi chose 9, 6 and 10 over three seeds. Baum-Welch chose 6 each time.
   - On the data, Viterbi's best BIC is about 28,000 worse than Baum-Welch's.
   - S1 Text 5.4 describes Viterbi, but the paper used hmmlearn, whose training is Baum-Welch. That more plausible reading was run with one seed only. This affects fig6a, fig6b, fig6c and s11.
4. **[affects a conclusion]** Paper states collapse onto one fitted state (`hmm.name_states`, `hmm.sequences`).
   - In seed 0, states 8 and 2 share a fitted state, as do 10 and 7, and 3 and 11. The s11 test therefore cannot pass.
   - In seeds +1000 and +2000, "rearing chain" and "lifting the head" are the same two transitions counted twice. Their "3 of 4" is really 2 distinct sequences. Seed 0's count of 2 is unaffected.
5. **[affects a conclusion]** fig6b's main reading is the summed emission, with the most likely cluster as a variant (cell 9). The criterion's "highest emissions" allows both, and the outcome depends on the choice. The paper's "dominant" category makes the sum defensible.
6. **[affects a conclusion]** s3 (`segmentation.py` `errors`; `segmentation.ipynb` cell 9).
   - The two boundary measures disagree in direction.
   - Shakes are taken from segments cut by the Gaussian kernel, which favours that method.
   - The 0.1 level is absent from the helper's defaults and is the most favourable to it.
   - Reading (a), one example shake, is not shown.
7. **[affects a conclusion]** s12a (cell 57): video frames make 0.2 s exactly six frames, so the sign flips between "<" and "≤". The claim says "<".
8. **[affects a conclusion]** kpms-misses (cell 61): the 0.5% cut for a "common" syllable is the author's own. Without it, syllable 85 (30 frames) lies wholly in the scratching cluster.
9. **[does not affect a conclusion]** fig1c: neighbours of shakes fall into "immobile" by default, giving 59.6%. Splitting non-shake outliers at 1 s gives 7.7% and 8.2% of 752, close to Fig 1C's bar, and 17.4% and 18.6% of 333, close to the Methods. The paper's two sets of percentages probably use different denominators.
10. **[does not affect a conclusion]** s2 (`model_selection.ipynb` cell 10): only four K values were run, with two fits at three of them, not ten.
11. **[does not affect a conclusion]** Fourteen of 32 blocks miss about 3.4% of samples, yet are treated as uniform 300 Hz. The deposited features share this.
12. **[does not affect a conclusion]** Cell 46's "eighth" cluster (25) comes from the deg/s ranking. Under rad/s it would be 12.

**Checks that passed**
- `estim_ncp` and the wavelet transform match the R sources.
- `gmm.py` matches scikit-learn and recovered 12 true components.
- Rotation, gravity, pitch and roll signs, azimuth speed and the adjusted Rand index are correct on synthetic input.
- All 45 S6 rows are transcribed correctly.
- I found no hard-coded results and no train/test leakage.

## C. What I could not check

- **Stability of the Baum-Welch HMM:** needs all five seeds of the state grid, plus fig6b, fig6c and s11 on each resulting model.
- **HMM with 16 states fixed:** the paper's sequences and splits at S = 16 under Baum-Welch would separate a wrong state count from a wrong structure.
- **Fig 3C, 3D and 5C on the figures' own scale:** needs mean standardised power spectra for clusters 46, 13 and 37. Only cluster 17 has them.
- **That run 6 is the best Keypoint-MoSeq model:** the notebook asserts it. Printing the descriptor's statement would settle it.
- **S1–S14 Figs:** not supplied, so s2, s2c, s3, s8, s11 and s12 were judged from legends and text.
- **The rad/s finding:** I compared medians by eye. A table of notebook medians beside digitised Fig 4B values would confirm it.
- **Data values:** as instructed, I did not download the dataset or re-run the notebooks, so all data numbers are from their outputs.
