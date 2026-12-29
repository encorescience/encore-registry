**Verifier report, round 1: Huang, Liu et al. 2017 (eLife 6:e18834) on CRCNS tes-1**

The claims file has 25 claims. The notebook tests 4 of them, blocks 7 for missing data and blocks 14 as too large to run.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| electrode-counts | reproduced | Cell 23: all ten per-subject usable and recorded counts and both totals (1205 of 1380) match exactly, under all three P014 readings and in both releases. |
| fig3a-linear-with-intensity | blocked (data_missing) | I checked the archive (S3 listing and filelist.txt): there is one 1 mA-calibrated value per electrode, with no per-current values and no raw recordings. |
| fig3b-frequency-drop | blocked (data_missing) | Same as above: there are no per-frequency values. |
| fig3c-stability | blocked (data_missing) | Same as above: there are no per-session values. |
| voltage-correlation | blocked (too_large) | It needs the optimized conductivities, which were not run. The reason given is the run-time budget, not the size of the data (problem 5). |
| fig5e-p03-field-correlation | blocked (too_large) | The r part needs the optimized model. The N part can be tested from the recordings: cell 26 gives 69 pairs for P03 (voxel distances, each electrode counted with its own pair), outside 45 ± 4.5. The other pair-counting readings are not output for P03. |
| field-correlation-per-subject | blocked (too_large) | Needs the optimized and median conductivities. |
| fig5fg-pooled-correlation | blocked (too_large) | The r values need the optimized model. Cell 25 already shows the pair counts. No reading puts the cortical N inside 405 ± 40.5: 453, 259, 253, 135, 863 and 648 with the mid-line P014 montage, 591 and 340 with all four. The depth N is inside 164 ± 16.4 only under voxel distances with directed pairs (176 with the mid-line montage). |
| depth-fields-as-strong | reproduced | Cell 25 gives cortical and depth SDs of 0.0593 and 0.0658 V/m on the current release. That reading uses voxel distances, directed pairs and P014B, and the ratio is 1.11 against the paper's 1.10. It also holds with pairs counted once. On the earlier ("old") release every SD is exactly half (0.030 and 0.033), so the outcome rests on which release matches the paper (problem 2). |
| fig6a-max-field-midline | blocked (too_large) | Needs the optimized conductivities. |
| p014-lateral-montages | blocked (too_large) | Needs the optimized conductivities. Cell 9 settles which montage is which: B is mid-line, A fronto-lateral, C lateral occipital. |
| max-field-08-at-2ma | blocked (too_large) | Needs the optimized conductivities. |
| prediction-error-maxima | blocked (too_large) | Needs the optimized conductivities. |
| fig6c-deep-field | blocked (too_large) | Needs the optimized conductivities. |
| fig7-literature-slopes | not_reproduced | Cell 28: no reading of the 24 has all three within tolerance. On the old release the three values are about 0.49–0.55, 0.40–0.42 and 0.32–0.39, all out. On the current release the mean voltage and field slopes are in (0.80–0.85 and 0.64–0.79), but the P03 field slope (0.97–1.09) is outside 0.72 ± 0.072. The Corrected P03 value (0.862 on the current release) is also out. |
| optimal-conductivities | blocked (too_large) | The conductivity search was not run. |
| median-better-distribution | blocked (too_large) | Needs the median of the optimized conductivities. |
| median-magnitude-not-different | blocked (too_large) | Needs the median of the optimized conductivities. |
| individual-anatomy-matters | reproduced (fragile) | Cell 32, with pairs chosen and spaced by MNI coordinates: own model higher, mean difference 0.057, t(89) = 3.91, p = 1.8e-4, which meets "p < 0.05 under one reading". The primary voxel-pair reading fails (cell 31: t(89) = 0.66, p = 0.51). The registration-matched control reverses the sign (own model read through MNI: t(89) = −2.19, p = 0.031). The nominal reading (p = 0.021) is implemented wrongly (problem 1). |
| extended-fov-better | blocked (data_missing) | Confirmed: there is no RMcut segmentation and the original field of view is not marked. Partly testable, but not checked (section C). |
| csf-matters-for-magnitude | blocked (data_missing) | Confirmed: the archive holds only the realistic-model segmentations. There is no intact model, and the craniotomy voxels are not marked. |
| three-layer-skull-no-gain | blocked (data_missing / methods_underspecified) | There is one skull label, and the spongiosa threshold is not reported. |
| dti-no-advantage | blocked (data_missing) | Confirmed: the archive has no DTI data. |
| calibrated-magnitude-unbiased | blocked (too_large) | Needs the median of the optimized conductivities. |
| peak-under-electrodes | blocked (too_large) | Needs the optimized conductivities. |

None of the claims involves a chance level.

### B. Problems

1. **[affects a conclusion]** `tes.pairs(coords="nominal")` does not implement the claims file's detail 3. That detail changes only the distance the voltage difference is divided by (10 or 5 mm); the pair is still the closest electrode within the radius. The helper instead pairs the next contact by index (+1, −1, +8, −8) and applies no radius test. On a synthetic strip it paired contacts 15 mm apart. Cortical pair counts rise to 648–1097. This is the reading that gives p = 0.021 for individual-anatomy-matters, and it also enters depth-fields-as-strong and fig7.
2. **[affects a conclusion]** Cell 0 assumes the earlier ("old") release holds the voltages the paper used, and calls the current release "twice the voltages". Cell 4 confirms the factor is exactly 2.0. But the notebook's own results point the other way: the paper's depth and cortical SDs are matched on the current release under the most natural reading, while the old release gives exactly half. The release question is never resolved, yet it decides depth-fields-as-strong and whether fig7 fails on all three numbers or only on one.
3. **[affects a conclusion]** individual-anatomy-matters, cells 31–32:
   - Other subjects' models are placed through an affine fitted by least squares to each subject's own electrode cloud (`tes.fit_affine`). This is an unvalidated assumption. The fit is extrapolated outside each implant's coverage and is not robust: P06 has a 40.5 mm maximum residual.
   - Own-model r uses native coordinates, while other-model r goes through this crude registration. Registration error alone therefore favours the own model.
   - The matched control (own model via MNI) was computed only for voxel pairs, where it reverses the sign. It is not given for the MNI-pair reading on which the claim passes.
4. **[affects a conclusion]** Cells 25–26 contain, or could easily contain, the pair counts that the claims file says can be checked from the recordings: N = 45 for P03, and 405 and 164 pooled. The notebook does not evaluate them against fig5e or fig5fg. Under the readings shown, the cortical count fails.
5. **[affects a conclusion]** Fourteen claims are blocked as "too_large" because of run time, not data size. The notebook's own figure (89 evaluations in 4.5 min at 2 mm for P03) implies a coarse search over 13 montages takes a few hours. The blocking is a budget choice and should be recorded as "other: run time".
6. **[does not affect a conclusion]** `tes.Model` matches the analytic resistance on synthetic bars. This holds for a uniform bar, a two-material series bar and anisotropic 1.5 mm voxels, to 1e-6 relative error. The anode is correctly identified as the pad with the larger y. The solver tolerance is checked in cell 18. The substitution of a voxel finite-volume model for the paper's FEM is stated.
7. **[does not affect a conclusion]** The model's sign is flipped per montage from the sign of the voltage correlation (cells 19–20). This is stated, and the paper says the sign was fitted but not how it was referenced; it changes only the sign. Treating the subgaleal electrodes as insulating is a stated, reasonable assumption.
8. **[does not affect a conclusion]** The Corrected-segmentation variant and the variant counting voxel coordinates from 0 (cell 29) are shown only per montage for four montages, not propagated to the aggregate criteria. The per-montage changes do not bring P03 inside tolerance.
9. **[does not affect a conclusion]** Using the MNI distance as a "localized coordinates" reading measures distances in normalized space, not physical ones. It is defensible for r but not for magnitudes.

### C. What I could not check

- **Which release the paper's numbers correspond to.** The correction (doi:10.7554/eLife.35178) was not supplied. Reporting both releases side by side for every criterion, with a statement of which one matches, would have settled problem 2 only if the correction's text were available.
- **I could not re-run any number.** I did not download the data. My checks are on the helpers with synthetic inputs and on the printed outputs.
- **Missing outputs that would have let me check more:**
  - per-subject pair counts for P03 under every reading, and pooled cortical and depth N checked against fig5e and fig5fg;
  - a corrected nominal reading (closest-within-radius pairs divided by the nominal distance);
  - own-via-MNI against other-model r for the MNI and nominal pair readings;
  - the fraction of co-registered electrodes that land in the other subject's brain, and the affine residuals after dropping outliers;
  - fig7 aggregates using the Corrected segmentations.
- **extended-fov-better.** Whether each subject's `P*mri.nii` is zero below the skull base was not checked. If it is, that would mark the original field of view and allow a truncated model (RMcut) to be approximated for that claim.
