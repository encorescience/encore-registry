# Verifier report, round 1: gherman-2018 on ds002739 v1.0.0

There are 46 claims in the claims file. My outcomes are 29 reproduced, 7 partially_reproduced, 10 not_reproduced and 0 blocked.

"Adopted" means the author's readings: EEG `O2a samples O5a` and GLM `cba`. EEG claims have n = 23. Cell numbers are BE for `behaviour_eeg.ipynb` and FM for `fmri.ipynb`.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| link-design | partially_reproduced | 24 subjects, 2 × 160 trials, 0.0395 invalid. Subject 1's two runs have no usable EEG, which is within "up to three runs" (BE 8, 9, 15). Subject 2's EEG is present but misfiled. |
| link-dryad-behaviour | reproduced | 24 of 24 match on rating and accuracy, with an RT difference of 0 (BE 17). |
| behaviour-rt-accuracy | reproduced | 994.3 ms and 75.97%. |
| fig1b-full-scale | reproduced | 22 of 24 subjects used all nine ratings. |
| fig1c-confidence-accuracy | reproduced | R = 0.297, t(23) = 13.89. |
| fig1d-confidence-rt | reproduced | R = -0.268, t(23) = -7.79. |
| ratings-autocorrelation | reproduced | R² is 0.072, 0.064 and 0.064, all within 0.063 to 0.077. |
| ratings-identical-blocks | reproduced | R = 0.022, p = 0.247. |
| fig2a-peak-time | not_reproduced | Mean peak is 488 ms (O5a) or 506 ms (O5b) against 708 ± 70.8. The other decoder readings are unreliable (B1). |
| fig2a-topography | partially_reproduced | 2 centroparietal sites in the top 16 (adopted). O5b gives 3 to 4. About 5.8 are expected by chance, so even the pass mark of 3 is weak. |
| fig2s1-rating-locked | reproduced | Maximum 0.5535 (stimulus) against 0.5364 and 0.5410 (prompt). See B6. |
| fig2b-medium-between | reproduced | -0.43 < 0.55 < 1.22, both p < 1e-8. |
| fig2s2-medium-between-out-of-sample | reproduced | 0.15 < 0.55 < 0.78, p = 6e-5 and 2e-4, under O8a and O8b. |
| out-of-sample-agreement | reproduced | R = 0.873 (Pearson) and 0.867 (Spearman). The lower limit is 0.837. |
| fig2c-component-predicts-accuracy | reproduced | t(22) = 6.65 raw and 6.88 z-scored. |
| fig2d-correct-above-error | reproduced | t(22) = 7.47, in 22 of 23 subjects. |
| fig2e-correct-trials-only | reproduced | Order holds, both p < 1e-7. |
| error-trials-only | reproduced | Order holds, both p < 1e-7, no subject left out. |
| component-stimulus-duration | partially_reproduced | Adopted: -0.121 (Pearson) and -0.133 (Spearman), outside -0.165 to -0.135. See B7. |
| component-autocorrelation | reproduced | R² = 0.0269 under O9a, within 0.025 to 0.035. O9b and c give 0.023. About 0.021 is expected with no relation. |
| fig2f-alpha-no-effect | reproduced | p = 0.294 (main) and 0.103 (O13b). |
| component-identical-blocks | reproduced | R = -0.020, p = 0.213. |
| fig2g-repeat-same-direction | partially_reproduced | ANOVA p = 0.002 with High above Low, but corrected Low-High p = 0.157. All six ways and five seeds agree. |
| repeat-no-overall-effect | reproduced | p = 0.147. The deposited y gives p = 0.015 in the same code. |
| repeat-no-effect-opposite-direction | reproduced | p = 0.421. |
| fig3b-model-accuracy | reproduced | Median R = 0.752. Other seeds give 0.721 to 0.754. |
| fig3c-model-rt | reproduced | Mean R = 0.969. Every subject has p < 0.05 in all fits. |
| fig3d-model-neural-confidence | not_reproduced | Median R = 0.18, p = 0.42. No seed set has a median p below 0.23. |
| mediation | not_reproduced | Indirect effect p = 0.24 (bias-corrected) and 0.31 (percentile). Path a is also not significant. |
| yconf-rating-correlation | reproduced | Pearson R = 0.391, SD 0.074. |
| fig4a-ratings-positive-decision | partially_reproduced | 7 of 12 peaks under `cba`. Depends on the reading (B2). |
| ratings-negative-decision | reproduced | 4 of 5 under `cba`. Depends on the reading (B2). |
| fig4b-ratings-negative-rating-phase | reproduced | 23 of 25 under `cba`. Depends on the reading (B2). |
| ratings-positive-rating-phase | reproduced | 4 of 5 under `cba`. Depends on the reading (B2). |
| fig5-vmpfc | not_reproduced | No cluster in any of the 12 readings. Z near the peak is at most 0.5. |
| fig5-precentral | not_reproduced | No cluster in any reading. Z is at most 0.9. |
| vmpfc-not-in-ratings | reproduced | No overlap in either model under `aaa`, the reading the criterion fixes. Very fragile (B3). |
| fig5s1-pcc-without-ratings | not_reproduced | 0 voxels with and without Ratings_DEC, in all 12 readings. |
| rating-phase-no-vmpfc | reproduced | Maximum absolute Z is 0.86 under `aaa`, with no overlap in any reading. |
| fig5s2-rating-phase-clusters | not_reproduced | 0 of 5 regions in all readings. |
| fig5s3-regressor-correlation | reproduced | -0.1295 (O10c, high-pass), and the criterion accepts one reading. Demeaned ratings give +0.41 to +0.47. |
| regressor-vif | partially_reproduced | 1.79 to 1.87 under the fixed readings (2.97 to 3.04 under `cba`). Outside 3.21 to 3.93 but below 5. |
| fig5s4-separate-phase-glms | not_reproduced | Part A (VMPFC) fails in every reading, and both passing grades need it. |
| fig5s5-out-of-sample-regressor | not_reproduced | Neither region is found, under O8a or O8b. |
| response-regressor-control | not_reproduced | Neither region is found. The y map itself barely changes (r = 0.993). |
| fig6-ppi | partially_reproduced | 3 of 4 with the sphere seed (voxel choices a and d), 1 of 4 with c. The seed is a substitute (B4). |

**Blocked claims.** The notebook treats none as blocked, and I agree. I queried the archive:
- Only snapshot 1.0.0 exists, with 226 files.
- The sub-02 and sub-03 EEG files have equal sizes but different checksums. Their first 116 header bytes differ in creation time.
- Three 10 kB pieces per run are identical between them. This supports the notebook's duplicate finding.
- No other file in the snapshot could hold subject 1's EEG.

## B. Problems

1. **[affects a conclusion] The O4b decoder readings are not validly computed** (`fit_window`, `az_curve`, `at_window`).
   - The leave-one-out weights are a few undamped Newton steps from the full fit. This works for the adopted `samples` decoder: my synthetic Az agreed with exact refitting to within about 0.003.
   - It fails when trials are separable or nearly so. With 63 channels and 130 to 250 trials, exact Az was 0.71 to 0.88. The code gave 0.18 to 0.44 without a penalty and 0.94 to 1.00 with ridge.
   - The notebook shows the same failure. In BE 37 the out-of-sample Low mean is +110 and High is -108. In BE 41 R is 0.44 to 0.49.
   - All `mean` and `mean, ridge` peaks (382 to 401 ms) and everything built on them should be disregarded. "Not reproduced under every reading" is therefore unproven for fig2a-peak-time.
   - The adopted-reading outcomes are unaffected.
   - `loo_exact` is described as the check of this step, but no cell runs it.

2. **[affects a conclusion] Four ratings-map outcomes depend on the O10 choice** (FM 7, 10, 11, 13, 14).

   | Claim | `cba` | `aaa` |
   |---|---|---|
   | fig4a-ratings-positive-decision | 7/12, partial | 12/12, reproduced |
   | ratings-negative-decision | 4/5, reproduced | 1/5, not reproduced |
   | fig4b-ratings-negative-rating-phase | 23/25, reproduced | 18/25, partial |
   | ratings-positive-rating-phase | 4/5, reproduced | 2/5, not reproduced |

   - O10c was picked because it yields the paper's -0.13, which is itself a tested claim. The deposited regressor was also cited. This is a reasonable inference, but it is circular for fig5s3-regressor-correlation.
   - The statement that the choice came before any group map cannot be verified.
   - Both outcomes should be stated for these claims.

3. **[affects a conclusion] vmpfc-not-in-ratings rests on a hair's breadth and on a different GLM reading** (FM 22).
   - Under `aaa` the sphere's maximum Z prints as 2.57, equal to the threshold.
   - In the full model, all 11 other readings overlap. Under the adopted `cba`, all 257 voxels are significant in both models.
   - Inside the authors' own cluster, even `aaa` overlaps by 189 and 232 voxels.
   - The criterion gives "reproduced", but the evidence does not support an absence.

4. **[affects a conclusion] The fig6-ppi seed is not the one in the criterion** (FM 2, 37).
   - The criterion takes the seed from the group VMPFC cluster, which was not found. The author used an 8 mm sphere at the printed peak.
   - The claims file allows that fallback only for the two absence claims, so it is the author's assumption.
   - The outcome changes with voxel choice (3/4 or 1/4). Choice b could not be run, because 46 runs had no seed voxels.
   - Centrings i and ii are algebraically the same model, so they are not two independent readings.

5. **[affects a conclusion] The paper's peak-window rule cannot be recovered, and the y_CONF fMRI claims depend on it** (BE 29, FM 17).
   - The authors' own Az curves under the stated rule give 598 ms, not 708. Only 10 of 24 of their windows match the rule (O5a), and 5 end too late.
   - The legend says the period ends "on average" at least 100 ms before mean RT. That could be a group-level condition, a reading O5 does not list. This is a gap in the claims file.
   - The authors' windows alone do not recover the VMPFC. They do so only with y shifted so its minimum is 0 (1248 voxels).
   - The shift makes missed trials count as the lowest confidence. The write-up should say that the VMPFC effect appears to depend on this coding.

6. **[does not affect a conclusion] The fig2s1 margin comes from the last window** (BE 34). The stimulus-locked maximum is at 1000 ms, after many subjects' mean RT. At the printed 100 ms steps before that, the curve is at most 0.531, below both prompt-locked maxima. The criterion as written is still met. The two curves also use different numbers of leave-one-out steps (2 and 1), which my tests show is negligible.

7. **[does not affect a conclusion] component-stimulus-duration is borderline** (BE 47). O5b with Spearman gives -0.1352, just inside the -0.135 limit. The criterion cites only O1, so I kept the adopted window and "partial". If O5 readings count, it is "reproduced".

8. **[does not affect a conclusion] Convergence is not reported** (BE 28, 29). The text says many O4b windows are separable, but `out["bad"]` is never printed. The "not converged" column covers only the chosen window's full fit.

9. **[does not affect a conclusion] FSL is replaced by custom code** (`conffmri.py`). FNIRT and boundary-based registration become ANTs, and FILM and FLAME 1 are rewritten. This is disclosed. My synthetic checks were acceptable:
   - First-level t had an SD of 1.03.
   - The group false-positive rate was 5.6% at |Z| > 1.96.
   - The high-pass filter and the amplitude-mixing step were correct.
   - The deposited rating-phase map correlates 0.86 with the one here.

10. **[does not affect a conclusion] Subject 1 is dropped even where EEG is not needed** (FM 8). The rating-phase-only GLM uses neither y nor alpha, so part C of fig5s4 could have had 24 subjects.

11. **[does not affect a conclusion] Event-to-BOLD identity is unconfirmed for two runs** (FM 5): subject 6 run 2 and subject 11 run 1. The notebook says so.

**Other checks**
- I found no hard-coded results. Deposited values are kept as variants, except that subject 1's deposited amplitudes enter the 24-subject variant maps and the common voxel mask.
- Tests of the KS statistic, bend correlation, repeated-measures ANOVA, mediation and `p_repeat` on synthetic data showed no errors.
- The peak coordinates in the claims file match Supplementary file 1.
- Apart from the O5 gap in B5, I found no misreading of the paper in the passages I checked.

## C. What I could not check

- **Valid O4b results.** Needed: Az curves and peaks from exact refitting (`loo_exact`) or a damped solver, plus a `loo_exact` comparison on real windows for the adopted decoder.
- **Registration quality.** Only correlations are shown, and EPI-to-template values are low (0.14 to 0.37). Needed: outline overlays per subject, at least for subjects 6 and 9, and coverage of the orbitofrontal and VMPFC area.
- **Whether missed trials drive the shifted-y VMPFC effect.** Needed: the shifted-y model with missed trials in their own regressor.
- **Robustness of vmpfc-not-in-ratings.** Needed: the unrounded maximum Z and the distance from the sphere to the nearest significant cluster under `aaa`.
- **When the `cba` reading was chosen.** No output can show this.
- **Real-data numbers.** I did not download the dataset or re-run the notebook, so these rest on its stored outputs.
