## A. Outcomes

The claims file has 43 claims. My count is 15 reproduced, 9 partially reproduced, 16 not reproduced and 3 blocked. For EEG claims I judge the main seed (10,000 clusterings, as in the paper) and give the other four seeds where they differ. All EEG outcomes rest on the substituted decomposition, M4 reading (b).

| Claim | Outcome | Reason |
|---|---|---|
| fig1d-physr-smaller-error | reproduced | F(1,18) = 25.9 to 32.5, p < 1e-4 in all 8 readings. physR is lower in 19 of 19 (cell 22). |
| fig1d-eccentricity-effect | reproduced | F about 26, p about 1e-5, largest error at 135° (cell 24). |
| fig1d-interaction | reproduced | p = 0.012 to 0.034 in all readings (cell 26). |
| fig1d-error-by-eccentricity | reproduced | 6/6 means within tolerance, all Wilcoxon p < 1e-5. SDs also match (cell 28). |
| fig1d-joyr-increases | reproduced | Means rise. All three tests pass 0.05/3 in every reading. At 0.05/9, 90 vs 135 fails narrowly (0.0062) with the wrapped absolute 3 SD rule and passes with the signed rule (0.0053) (cell 30). |
| fig1d-physr-135-only | reproduced | Both p < 3e-5 (cell 32). |
| fig1d-physr-45-90-same | reproduced | p = 0.066 to 0.16, mean difference about 1° (cell 32). |
| supp-relative-eccentricity | reproduced | +6.50 and −6.53 (tolerance 0.67), p about 4e-6. This needs the wrapped error; unwrapped gives +7.74 at 45° (cell 35). |
| supp-relative-direction | reproduced | p = 0.0096 to 0.016, clockwise more positive (cell 37). |
| supp-relative-interactions | reproduced | Both p < 0.05 in all wrapped readings. The 3-way effect fails in the two unwrapped signed-rule readings (0.08) (cell 39). |
| supp-relative-joyr-larger | reproduced | Only under reading (b)(i): cw 45 p = 0.0056, acw 135 p = 0.0019, threshold 0.0083. The cells named in the text show nothing (p = 0.24, 0.54) (cell 41). |
| supp-relative-flip-110 | partially_reproduced | 2/4 or 3/4 crossings within 110 ± 11 (cell 43). See B3. |
| supp-reaction-time | reproduced | 0.479 and 1.134 s, F = 71.2 (cell 47). |
| supp-reaction-time-no-direction | reproduced | Direction p = 0.79, interaction p = 0.077. The toolbox-threshold variant gives an interaction (p = 0.007), but its trial counts do not fit the paper (cell 49). |
| supp-velocity-bins | not_reproduced | Durations match (3.80, 3.98 s), but 0/10 edges do in the main reading. The toolbox threshold gives 5/10 with durations of about 1.6 s (cell 51). |
| supp-presence | blocked (data_missing) | No questionnaire data in the archive. |
| supp-sickness-increase | blocked (data_missing) | As above. |
| supp-sickness-same | blocked (data_missing) | As above. |
| fig1e-rsc-cluster | partially_reproduced | 14 participants, centroid 9.3 units away. Ratio 1.43, RV 7.5% and spread 609 are out. Three of four other seeds fail (cell 8). |
| fig1e-parietal-occipital-clusters | not_reproduced | Qualifying clusters are 20.4 and 33.8 units away (limit 17.2). Seeds +2000 and +4000 are partial (cell 10). |
| fig1e-eye-neck-clusters | not_reproduced | Eye is 9.8 away, neck 23.0. All seeds fail (cell 12). |
| fig2-neck-amplitude-velocity | partially_reproduced | The amplitude part holds (5 bands rise), but two joyR bands are graded. Seeds +2000 to +4000 give reproduced (cell 18). |
| supp-rsa-neck | not_reproduced | 6.1 / 0.8 / 23.2% against 39 / 0 / 30%. The order is wrong in every seed (cell 20). |
| fig2-eye-amplitude-velocity | partially_reproduced | Theta amplitude falls (rho −1.00, −0.43). Distance is graded in joyR only (cell 22). |
| supp-rsa-eye | partially_reproduced | 20.5 / 21.8 / 25.7%: right order, two values out (cell 24). |
| fig2-brain-amplitude-falls | reproduced | 6/6 combinations in every seed (cell 26). |
| fig2-joyr-broad-distance | partially_reproduced | Alpha is graded in all three clusters. RSC theta is not, in any seed (cell 28). |
| fig2-physr-narrow-distance | not_reproduced | Top bands are 28–30.5 Hz (RSC) and 4–6.5 Hz (parietal) (cell 30). |
| fig2-occipital-physr-none | not_reproduced | 1.05% of fields against a limit of 0.5%; 0.65 to 6.9% over seeds. A near miss (cell 32). |
| supp-rsa-rsc | partially_reproduced | 2.0 / 10.9 / 22.2%: order right, values out (cell 34). |
| supp-rsa-parietal | not_reproduced | 3.9 / 2.6 / 20.5%, wrong order. The other four seeds are partial (cell 36). |
| supp-rsa-occipital | partially_reproduced | 1.0 / 29.7 / 37.5%, order right (cell 38). |
| fig3-neck-ersp | not_reproduced | No FDR-significant bins in the main seed. Seed +2000 is partial and +3000 reproduced (cell 42). See B1. |
| fig3-eye-ersp | not_reproduced | joyR has no significant bins. physR high beta has none (cell 44). |
| fig3-rsc-difference | not_reproduced | Right sign (−0.99 dB, 8–30 Hz), no significant bins, smallest q 0.037 (cell 46). |
| fig3-parietal-occipital-difference | not_reproduced | Right sign (−1.02, −1.47 dB), no significant bins. Two seeds are partial through occipital (cell 48). |
| fig3-rsc-physr-synchronization | not_reproduced | Positive means, smallest q 0.20 (cell 50). |
| fig3-parietal-joyr | not_reproduced | No significant bins (cell 52). |
| fig3-parietal-physr | not_reproduced | Positive means (+1.25 dB alpha), none significant (cell 54). |
| fig3-occipital-joyr | partially_reproduced | Broad desynchronization (82 / 71 / 41% of bins). The early theta rise is not significant (cell 56). |
| fig3-occipital-physr | not_reproduced | Theta is −0.45 dB mid-rotation, no significant bins (cell 58). |
| fig3-alpha-desync-joyr | not_reproduced | Occipital only. Parietal is −0.05 dB and not significant (cell 60). |
| fig3-no-alpha-desync-physr | reproduced | No negative significant bins in any seed or variant. RSC and parietal means are positive. Occipital (−0.13 dB) is only a non-detection (cell 62). |

**Blocked claims, archive check.** I queried the OpenNeuro API for 1.1.0. It lists 602 files with no questionnaire, phenotype, derivative or `sourcedata` file. No part of the three claims can be tested. It also holds no cleaned EEG, ICA or rejection lists under those names, so M4 reading (a) is unavailable.

## B. Problems

1. **[affects a conclusion]** In the main seed, "parietal" and "neck" are the same cluster (cells 10, 12, 14; `pick`).
   - Both have 37 components, 14 participants, RV 27.1% and centroid 54, −77, 12. Parietal is that cluster after ICLabel removes 23 of 37 components.
   - It lies 20.4 and 23.0 units from the two targets. Cell 13 itself says a cluster beyond 17.2 "is another source", yet `pick` falls back to it, and the notebook never says the two coincide.
   - This touches every main-seed neck and parietal claim. The neck cluster is within 17.2 units only in seeds +2000 and +3000, where fig3-neck-ersp comes out partial and reproduced. Those "not reproduced" outcomes are weak evidence against the paper.

2. **[affects a conclusion]** The testability check ignores FDR (cell 13, `untestable`, `decided`).
   - It treats 8 participants as enough because 2/2^n < 0.01. With Benjamini-Hochberg over the whole plane, the share of bins that must sit at the smallest possible p is that p divided by 0.01.
   - That share is 5% of the plane for 12 or more participants, 9.8% for 11, and 19.5% for 10 (main-seed parietal).
   - In my synthetic test, a very strong effect covering 10% of the plane was never detected with n = 10. With n = 13 to 16, effects covering 1 to 2% were missed.
   - The pre-movement theta window is only 2.7% of the plane, so an isolated early burst cannot pass.
   - The p-value floor itself is fair: EEGLAB's `stat_surrogate_pvals` has the same one. The printed "smallest p the test can reach" is misleading, and the fig3 null results, parietal above all, should be described as low power.

3. **[affects a conclusion]** Decade categories use an unstated bin edge that contradicts the paper's figure (behaviour cell 43, `decades`).
   - Bins are [20,30), [30,40) and so on, so the 25° category is empty and 150° is clipped into 145.
   - Supplement Figure 2 shows data at 25°, which requires 30° to fall there, i.e. (20,30].
   - That change also moves 60, 90 and 120. 120° would move from the 125 to the 115 category, right at the crossing. The count of 2 to 3 of 4 could change either way.

4. **[affects a conclusion]** The occipital cluster used downstream does not meet M4 (cell 14, `pick`). It has 13 participants, below the 14 required. The qualifying one is 33.8 units away. The fallback to at least 10 participants is the author's own rule. It is stated and sensible, but all main-seed occipital results depend on it.

5. **[affects a conclusion]** Clustering is unstable (cells 8 to 14). Outcomes change with the seed for 12 of the 25 EEG claims. The check seeds use 1,000 solutions, not 10,000, so part of the spread may come from that.

6. **[affects a conclusion]** ICLabel cleaning was run under one reading only (`members`). "Brain and other, threshold 0.7" is read as dropping components with an artefact class above 0.7. Keeping only components with brain or other above 0.7 is at least as literal, and would change cluster membership and n.

7. **[does not affect a conclusion]** Cell 13's text is out of date and inconsistent.
   - It says the main-seed occipital cluster keeps 6 participants; the output says 13.
   - It says the selection rule was fixed before results were seen, while describing a check added after a first full run.
   - No claim is marked blocked by that check in this run.

8. **[does not affect a conclusion]** Epoch ranking departs from Supplement Methods III (`cluster_ersp`, `epoch_sets`). The supplement averages each epoch over time per component, then takes the SD and Mahalanobis distance across components. The code averages components first and uses 13 one-second bins for everyone. The code comment and docstring describe something else. It only changes which 10% of epochs go.

9. **[does not affect a conclusion]** The velocity grading rule in the claims file (M6) is very permissive. On pure noise, `grading` marked about 40% of bands as graded in my simulation. "Graded" bands with rho 0.03 to 0.15 (cells 18, 28, 30) carry little evidence. This is a limit of the criterion, not a coding error.

10. **[does not affect a conclusion]** The "joyR times 1.5" explanation of the velocity edges (cell 51) is post hoc. It reaches 10/10, but nothing in the paper supports it. It must stay a conjecture.

11. **[does not affect a conclusion]** Some open points were not run for the EEG claims. The quantile over both conditions (M1) was not run at all. The M5 variants were run on the main seed only. In behaviour the two quantile readings are almost identical.

12. **[does not affect a conclusion]** Smaller undisclosed or loosely worded steps:
    - Clustering ERSPs use every second trial (`eeg_subject`).
    - The dipole RV includes the out-of-head penalty (`fit_dipoles`).
    - Cell 4 calls the interpolated-channel count "near the paper's" at 22.5 ± 14.7 against 17.6 ± 9.5, with sub-18 at 68 channels.

**Checks that passed**
- `rm_anova` matches statsmodels. I did not check its Greenhouse-Geisser branch against a reference.
- `detect`, `infomax`, `kmeans_labels`, `spectrograms` with its warp, `noise_rdm` and `rsa` behave correctly on synthetic data.
- Clustering weights are applied to the right columns.
- All numbers derive from loaded data. There is no train/test split, so no leakage.
- I found no place where the claims file misreads the paper.

## C. What I could not check

- **Flip at 110° with the other bin edge.** Needs the per-category means and medians, or the crossings recomputed with (20,30] bins.
- **Direction of positive yaw.** `heading_error` assumes yaw rises for clockwise rotation, and cell 3 prints only absolute turns. The match to the paper's signed means makes it very likely right. Printing the signed outward turn by direction would settle it.
- **ICA convergence.** `it1`, `it2` and `grad` are logged but not printed. With about 15 samples per squared channel and a median RV of 0.18 to 0.34, this matters.
- **Dipole accuracy.** I did not run `head_model`, `coregister`, `fit_dipoles` or `iclabel`. A simulated-dipole recovery test in the notebook would help, since every cluster claim depends on location.
- **Parietal and neck claims on properly located clusters.** Needs RSA and ERSP outcomes listed only for seeds whose clusters lie within 17.2 units, and component overlap between clusters.
- **ICLabel reading.** Needs participant counts and outcomes under "brain or other above 0.7".
- **Near-threshold ERSP results.** Needs the number of bins at the smallest possible p for each map, or a cluster-based test alongside FDR.
