**A. Outcomes**

The claims file has 45 claims. The notebook tests 26 and treats 19 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fig1f-early-reward-rate-drop | reproduced | Cell 19: Stroke−Sham −0.0703 and Rehab−Sham −0.0685 (Bonferroni p ≤ 1e-11), Rehab−Stroke 0.0019 (p = 1). All within tolerance. Readings a and b are identical because there are 100 trials per session. |
| fig1f-late-rehab-recovers | reproduced | Cell 21: Stroke−Sham −0.0383 (p 2e-5), Rehab−Sham −0.0073 (p 1), Rehab−Stroke 0.0310 (p 0.00017). All within tolerance. |
| fig1g-late-accuracy-rehab | reproduced | Cell 23: Rehab−Sham 9.85 (p 0.0005) and Rehab−Stroke 11.55 (p 1.5e-6), both within tolerance. |
| fig1h-rotation-rehab | reproduced | Cell 27: late Rehab−Sham 11.85° (Bonferroni p 0.0048; paper 0.004). Within tolerance. |
| fig1h-aperture-deficit | reproduced | Cell 29: 7.23° (p 0.0014) and 9.11° (p 7e-5), both within tolerance. |
| fig1h-finger-bend-deficit | reproduced | Cell 31: Stroke−Sham −5.98° (p 0.043; paper 0.042). Under reading (b), Rehab−Sham is −9.33° (p 0.0007). Reading (a), Rehab−Stroke, fails (−3.34, p 0.39). |
| fig1i-early-feature-correlations | partially_reproduced | Cell 33, deciding reading: rotation r 0.193 (p 0.22, fails); aperture −0.547 and bend 0.570 are significant but outside tolerance. The code variant (raw performance > 5%, n 39) gives 0.427, −0.474 and 0.454, all within tolerance. See problem 1. |
| fig1i-late-only-rotation | reproduced | Cell 36: rotation r 0.398 (p 0.0016), within tolerance. Aperture p 0.18 and bend p 0.45 are not significant. |
| figs1cd-support-limb-unchanged | reproduced | Cell 38: no significant contrast for movement rate, rotation range or aperture. Late finger bend gives Stroke−Sham p 0.0062 and Rehab−Sham p 0.047, matching Table S1's 0.006 and 0.047. |
| fig2d-ipsilesional-m1-early-decrease | reproduced | Cell 42: −0.612 (BH p 2e-4) and −0.733 (BH p 2e-5), both within tolerance. |
| fig2d-ipsilesional-m1-late-decrease | reproduced | Cell 44: Stroke−Sham −0.484 (BH p 0.0036). Under reading (b), Rehab−Sham is −0.439 (BH p 0.013, the paper's p). Reading (a) fails (+0.045). |
| fig2d-contralesional-m1-late-rehab | reproduced | Cell 46: Rehab−Stroke 0.3595 (BH p 2e-4), within tolerance. Stroke−Sham BH p 0.17, not significant. |
| fig2e-rehab-sensorimotor-maps | reproduced | Cell 48: late Rehab−Stroke is positive at BH p < 0.05 in 7 of 8 ROIs. The one that fails is MOs-medial (p 0.0518), which is also the exception in Table S1. |
| fig2f-contralesional-m1-reward-rate | reproduced | Cell 53, behaviour relative to pre-stroke: early r 0.334 (p 0.033), late r 0.372 (p 0.0035), both within tolerance. n = 41 + 60 = 101, as in the legend. |
| fig2f-contralesional-m1-finger-bend | reproduced | Cell 55: late r −0.417 (p 0.0009), within tolerance. |
| figs2ab-ipsilesional-m1-transient | reproduced | Cell 57: relative to pre-stroke, the reward-rate correlation is significant early only. Bend p ≥ 0.05 in both phases. With raw behaviour both phases are significant; the criterion accepts either reading. |
| figs3-matched-grasps | reproduced | Cell 59: late Rehab−Stroke in contralesional MOp is positive with BH p ≤ 0.018 in both subsets under both scalings. Kept counts (5359/5773, 5775/6752) do not match the paper's 6073/6411. |
| fig3b-prestroke-model-contributions | reproduced | Cell 63: task limb is the largest contributor in ipsilesional MOp (0.31). In contralesional MOp, support limb / task limb = 0.57. Pre-stroke R² is 0.38 and 0.34. |
| figs4-full-model-contralesional-increase | reproduced | Cell 66: 0.346% (BH p 7e-5). |
| fig4a-task-limb-prediction-ipsilesional-reduced | reproduced | Cell 68: −0.211 and −0.218 (BH p ≈ 0.004), both within tolerance. |
| fig4a-task-limb-prediction-contralesional-unchanged | reproduced | Cell 70: no late contrast is significant (BH p 0.99). |
| fig4b-support-limb-prediction-contralesional | reproduced | Cell 72: Rehab−Sham 0.079 (BH p 0.035) is within tolerance. Rehab−Stroke 0.099 (BH p 0.005) is also within tolerance. |
| fig4c-task-variables-not-significant | not_reproduced | Cell 74: Rehab−Stroke 0.255 is within tolerance but significant (BH p 0.032). This is a claim of absence, so significance fails it. Rests on the ROI-target model (problem 2). |
| fig4e-support-limb-prediction-correlations | reproduced | Cell 78, raw behaviour: r 0.324 (p 0.012) and 0.506 (p < 1e-4), each within 0.001 of its tolerance edge. With behaviour relative to pre-stroke, reward rate (0.397) misses tolerance by 0.001. |
| fig4d-task-limb-prediction-correlations | partially_reproduced | Cell 80: the pattern holds (reward-rate p ≥ 0.05; accuracy below the support-limb value). No reading puts both r within tolerance; accuracy r is 0.134 or 0.088 against 0.264. |
| fig4f-task-variable-prediction-correlations | reproduced | Cell 82, relative to pre-stroke: reward-rate r 0.2215 (p 0.089, within tolerance by 0.0005), accuracy 0.294, both below the support-limb values. |
| fig1d-lesion-size, figs1ef-lesion-size-unrelated, figs2c-lesion-volume-no-m1-effect | blocked (data_missing) | Cell 15 shows no MRI data. Archive check: 163 NWB files only, 44–74 MB each; the summary lists behavioural and imaging approaches only; no related resources. A per-mouse scalar hidden in NWB text fields is not ruled out (see C). |
| fig3d-unique-variance-localized | blocked (data_missing) for the whole claim | There are no pixel maps and no AUD ROI, so the cue part cannot be tested. The task-limb and support-limb parts could have been approximated at ROI level (problem 3). |
| fig5b, fig5c, figs5, fig5e, fig5-contralesional-nuclei, fig5h, fig5o, fig5r, fig5stu, fig6bc, fig6d-c2, fig6d-c8, fig6e, fig6gh, fig6i (15) | blocked (data_missing) | The archive holds only per-session behaviour and imaging NWB files, with no histology-sized or non-NWB assets. No part is testable. |

No claim involves a chance level.

**B. Problems**

1. **[affects a conclusion] Cell 33, fig1i-early.** The Figure 1I legend gives n = 99 sessions. The notebook's code variant (performance > 5%) gives exactly 39 + 60 = 99, while the deciding reading uses 102. The combination the paper's n points to, reward rate relative to pre-stroke with the > 5% filter, was not run. That run drops three early sessions and leaves late unchanged, and could turn partial into reproduced. The claims file also misreads here: it treats the filter as only a departure in the code, but the legend's n implies the paper used it.
2. **[affects a conclusion] Cells 60–82, `ridge_cv`.** The targets are 28 ROI traces in place of 100 SVD components, and one alpha is chosen on the ROI R². The linearity argument in cell 60 holds only for a fixed alpha and only if the ROI traces equal ROI averages of the 100-component reconstruction. Fig4c sits at BH p 0.032 against 0.05, and fig4e and fig4f sit within 0.001 of their tolerances, so these outcomes are fragile to this forced deviation. No sensitivity run was made, for example a per-ROI alpha. Separately, the Figure 4A legend counts 8247 grasps against 8112 in Figure 2D, so the paper used a different grasp selection for predictions. The notebook applies the M4 edge rule and does not print its count.
3. **[affects a conclusion] Cell 0 / fig3d.** The claim is treated as wholly blocked. The task-limb and support-limb parts could have been approximated with time-shuffled ROI-level unique variance from the ridge fits already computed. The criterion allows partial for two of three parts.
4. **[does not affect a conclusion] `lmm_contrasts`.** It uses Wald z tests for the 163-session models. emmeans on lmer would use Kenward–Roger df there, giving larger p. Every deciding Figure 1F/1G contrast has Bonferroni p ≤ 0.0005, so nothing changes. The printed intervals are unadjusted. The paper's intervals look Bonferroni-adjusted (about 1.22× wider, e.g. [2.92, 21.0] against [4.49, 19.20]); the tolerances use only the estimates.
5. **[does not affect a conclusion] `design`.** The task-limb regressor uses every TaskLimbEpochs onset, including the "excluded" class. Whether excluded epochs count as movements is unchecked, and their counts are not printed.
6. **[does not affect a conclusion] Cell 59.** The code's keypoint variant is not run, although the criterion says it is shown and the files hold DeepLabCut keypoints. Neither scaling reproduces the paper's kept counts.
7. **[does not affect a conclusion] Cell 15.** The inventory lists HDF5 groups only, from one file, so scalar datasets in /general (surgery, notes, experiment_description) and the subject description text are never shown. This leaves the "no lesion volumes" statement incompletely supported.
8. **[does not affect a conclusion] `m6_table`.** Bend is always relative to pre-stroke, even in rows labelled "raw". It is averaged over all rewarded grasps rather than the full-window ones. Neither choice changes the outcomes.

Helper checks on synthetic inputs all passed: `lmm_contrasts` recovers the planted effects with and without nesting; `_lagged` shifts in the right direction; the partitioned predictions sum to the full prediction minus a per-fold constant; `sbd(x, x) = 0`; and `responses` picks the first frame at or after the onset.

**C. Not checked, and the output that would have allowed it**

- **Lesion volume in the files:** print `general/subject/description` and every dataset under `/general` for one file per group.
- **Meaning of `t_servo_out`:** print the trials-table column descriptions.
- **Epoch classes:** `st[["n_other", "n_excluded"]].describe()`.
- **Fig1i under the paper's n:** reward rate relative to pre-stroke, restricted to sessions with performance > 5%.
- **Fig4 grasp count:** `pred["task_limb"]` rows with keep and post-stroke phase, compared with 8247.
- **Figure 2E per-group counts:** compare with Sham 2417, Stroke 2893, Rehab 2802.
- **Fig4c, fig4e, fig4f sensitivity:** rerun with a per-ROI alpha.
- **Ridge regressors:** the result with the "excluded" epochs dropped from the task-limb regressor.
- **Figs3:** the keypoint matching variant.

I did not re-run the notebook or download the data, so no number above was recomputed from the files.
