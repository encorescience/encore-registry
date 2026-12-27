## A. Outcomes

For the profile models I use random-effects reading R2 (one intercept per monkey and round). The notebook takes it from the authors' `dprime_stats.R`. It affects the claims noted below.

| Claim | Outcome | Reason |
|---|---|---|
| fig1d-parathreshold-snr | reproduced | Cell 14: 9.65, 16.67, 9.40 and 19.16% against 9.6, 17.8, 10.3 and 20.1%. All four are within tolerance, also when fitted per run or to run means. |
| threshold-snr-interference-m1 | blocked (data_missing) | The listing has no M1 interference test at the 70% threshold SNR. |
| fig1e-high-snr-cue-effect | reproduced | Cell 18: F(2, 359) = 4.63, p = 0.010. Body 71.6% and face 73.4%, against 75.9% with no cue. |
| fig1e-parathreshold-duration-effect | reproduced | Cell 20: F(4, 374) = 67.42. The Tukey tests of level 2 against 0, 1 and 4 all pass in the right direction. |
| fig1e-parathreshold-no-cue-effect | reproduced | Cell 22: F = 0.26, p = 0.77. |
| fig2c-duration-effect | reproduced | Cell 24: F(4, 1094) = 196.1, within 191.83 ± 19.18. All four Tukey tests pass. |
| fig2c-no-cue-effect | reproduced | Cell 26: main effect p = 0.56, Friedman at level 2 p = 0.49. |
| fig2c-no-visual-field-effect | reproduced | Cell 28: p = 0.77 under (b) and 0.86 under (a). |
| fig2d-association-no-condition-difference | reproduced | Cell 30: chi-squared 1.641, p = 0.80, 144 + 94 runs. |
| fig2d-no-hemifield-effect | reproduced | Cell 32: F(2, 1187) = 0.50, p = 0.61. Reading (b) gives p = 0.81. |
| fig3a-dprime-snr5-interaction | reproduced | Cell 36: 0.408 (0.249, 0.575). It holds under R1 to R3. |
| fig3a-dprime-snr5-consistency | reproduced | Cell 38: M1 0.516, M2 0.284, both intervals exclude zero. Four of five rounds in each monkey. |
| fig3a-dprime-general-improvement | reproduced | Cell 40: 0.209, 0.331 and 0.135. SNR 2 and 3 exclude zero, and no interaction does. |
| fig3a-no-selective-dprime-low-snr | reproduced | Cell 42: both group intervals include zero. At SNR 2 this averages opposite significant effects, M1 -0.24 and M2 +0.47. |
| fig3b-pairing-visual-field-trend | reproduced | Cell 44: 0.127 at SNR 3, the largest of the six levels. The interval includes zero. |
| fig3b-dprime-snr5-by-visual-field | reproduced | Cell 46: the full pattern holds under R2 and R3. Under R1 the RVF group interval includes zero. |
| fig3b-dprime-snr2-rvf | partially_reproduced | Cell 48: M2 0.615 excludes zero and M1 does not. The group lower bound is 0.001 and excludes zero in only 2 of 5 seeds (R2, R3) and 0 of 5 (R1). |
| tables3-lvf-sensitivity | reproduced | Cell 50: all eight LVF intervals are above zero under R1 to R3. |
| fig3c-rt-interaction | reproduced | Cell 52: -5.06 and -6.92 ms, both exclude zero. Under R1, SNR 1 does not. |
| fig3c-rt-snr2-each-monkey | reproduced | Cell 54: -5.43 and -8.62 ms, both exclude zero. |
| fig3d-criterion-bias | reproduced | Cell 56: -0.198, -0.158 and -0.089. SNR 0 and 1 exclude zero. |
| fig3d-criterion-snr0-each-monkey | reproduced | Cell 58: -0.138 and -0.269, each the most negative of six levels. Only M2 excludes zero. |
| fig4a-increased-categorical-response | reproduced, on the authors' map only | Cell 60: 6 of 6 peaks at p < 0.005. The Methods threshold gives 5 of 6, without V1. See B2. |
| fig4a-decreased-categorical-response | reproduced, on the authors' map only | Cell 62: 3 of 3 at both thresholds. See B2. |
| figs6a-conjunction | reproduced, on the authors' map only | Cell 64: 8 of 8 at one-sided 0.05, the reading the claims file favors. Two-sided gives 6 of 8 and p < 0.005 gives 0 of 8. |
| fig4b-right-hemisphere-positions | blocked (data_missing) | No voxelwise per-run betas or preprocessed runs are deposited. |
| fig4b-left-hemisphere-positions | blocked (data_missing) | Same reason. |
| tables4-no-categorical-change-in-patches | reproduced | Cell 70: no interval excludes zero in any parametric seed. The closest is M1 right am, by 0.009. |
| tables5-no-network-categorical-interaction | reproduced | Cell 72: -0.376 and -0.155, both include zero. |
| fig5b-visual-response-by-network | reproduced | Cell 74: paired 0.520, object 0.429, both exclude zero. This matches Table S5B, not the assignment in the Results. |
| fig5c-hemisphere-interaction | reproduced | Cell 76: 0.653, 0.694 and 0.705, all exclude zero. |
| tables4-right-patches-more-affected | partially_reproduced | Cell 78: right 11 as expected. Left is 4 against 5 ± 0.5 at the main seed. See B4. |
| tables6-no-tsnr-asymmetry | blocked (methods_underspecified) | tSNR is undefined in the paper, and no script name in the listing points to it. The evidence for the block is not shown. See B3. |
| fig6-plasticity-location-differs | reproduced, on the authors' maps only | Cell 66: V1 1.82 against 0.08, TAa 2.01 against -0.02, and the reverse in V3 and PITv, with no overlap. Holds only under reading (b); (a) leaves no clusters. |
| figs5-pixel-svm | blocked (other: faulty reconstruction of the input images) | As run, native size gives not_reproduced (faces 88.7 and 92.9%) and stretched gives reproduced. Neither can be relied on. See B1. |
| figs5-alexnet-svm | reproduced, provisional | Cell 6: faces 95.5 to 97.5%, bodies at least 99.9%. It uses the same faulty images, and faces fail before the rectifier. See B1 and B5. |
| figs5-monkeys-below-classifiers | reproduced | `classify_alexnet` cell 9: gaps of 34 to 52 points at the lowest SNR, 16 of 16 larger than at the highest. The gaps are too large for B1 to plausibly reverse them. |

## B. Problems

1. **[affects a conclusion] The rebuilt base images are wrong (`classifiers.load_base_images`; `classify_pixels` cells 3 to 6).**
   - **What is wrong:** The "face, rebuilt" and "body, rebuilt" panels are covered in dark speckle, while Figure S1 shows smooth grey images. The notebook prints a face mean of 74.8 and SD of 58.1. I measured 107 and 20 on the faces of Figure S1.
   - **Where the fault lies:** The share of pixels covered (0.927) is what the SNR levels predict, so the fault is in the grey values and not the mask. I did not find the cause. Partly transparent pixels accepted by `alpha > 0` are one candidate.
   - **Effect:** I ran the notebook's own functions on Figure S1 faces at native size, Model I, 5% SNR, with synthetic backgrounds. Smooth faces gave 98.7% (folds over images) and 98.5% (over identities). With matching speckle and darkness they gave 91.3% and 88.4%, close to the notebook's 88.7% and 85.6%. The face failure is therefore probably an artifact.
   - **Limits of that test:** The Figure S1 faces are low resolution and were enlarged. Model II and bodies were not tested.
   - **Second sign:** Figure S5A has faces near 100% and bodies near 98%. The notebook has the opposite order.
   - **Text to correct:** Cell 5 says the images are "close to the authors'". That is not supported.

2. **[affects a conclusion] The whole-brain claims do not run the criterion's model (cells 59 to 66).** The criteria ask for a linear model on per-run betas. The notebook thresholds the authors' t and p maps at peaks that Table 1 appears to take from those same maps, so agreement is close to guaranteed. Cell 59 states this limit, and it must accompany the outcome of all four claims. The Table 1 cluster sizes match p < 0.003 (group) and p < 0.07 two-sided (conjunction), which are thresholds the paper never states.

3. **[affects a conclusion] Trial results are cited but not shown (cell 0).** The tSNR block rests on "the answer changed with the voxels taken", and the Figure 4B block on a pipeline that "agreed only weakly". No numbers are given for either. The tSNR criterion names two readings to run, and raw runs and patch masks for both are deposited. Neither appears in the notebook.

4. **[affects a conclusion] The left patch count depends on the seed (cell 78).** It is 4 in three of five parametric seeds and 5 in the other two. It is 5 in all ten residual and case-resampling runs, the latter being the authors' method. The outcome is on the border between partially reproduced and reproduced.

5. **[affects a conclusion] AlexNet passes narrowly and depends on the reading (`classify_alexnet` cells 5 to 7).**
   - Faces before the rectifier give 93.1 to 93.8% (Model I) and 88.2 to 89.5% (Model II), below the 95% limit. The paper does not say which response was used.
   - The full 10 instances in Model II were run only for faces, in one reading and one seed. With 4 instances, faces fall to 93.0 to 95.7%.
   - The criterion asks for z-scores from training images. The notebook uses all images and checks the difference only for Model I, where it is small (96.57 against 96.37%).

6. **[affects a conclusion] The group result of fig3b-dprime-snr2-rvf is within simulation noise (cell 48).** The main seed gives a lower bound of 0.001 and "excludes 0". Taken alone, that would read as reproduced.

7. **[does not affect a conclusion] The type of conjunction is not settled (cell 64).** The criterion lists the minimum statistic and SPM's global null. The notebook does not say which the deposited map is, or that only one could be tested. It also leaves unexplained why 57,287 voxels have a p value but t = 0.

8. **[does not affect a conclusion] The claims file's cue coding is not the one behind the paper's numbers (fig2c-no-cue-effect).** The file says face, body and none decides. Cell 26 returns the paper's F = 0.3176 and all five Friedman values only with paired, control and none, and with the misfiled session m2_20180803 included. Both codings support the claim.

9. **[does not affect a conclusion] The claims file's model for tables3-lvf-sensitivity does not give the paper's estimates.** The file follows the formula printed in Table S3, which gives 0.396 for the control category at SNR 2, against 0.52. The scripts' model with pairing x visual field gives 0.520 (cell 50). The printed table therefore appears to report the LVF effect in the post phase. I found no other misreading in the passages I checked.

10. **[does not affect a conclusion] SNR test run counts differ from the paper (cell 16).** They are 18, 15, 18 and 14 against 17, 18, 12 and 11, with no explanation.

11. **[does not affect a conclusion] The Figure 1E sessions postdate the first association session (cell 12).** They run from 2018-10-29 to 2018-11-30, and the first association session was 2018-06-25. The paper presents this test as establishing the cues beforehand. This should be stated beside the three fig1e claims.

**Helper functions checked.** On synthetic data, `lmm` matched statsmodels REML estimates and `tukey` matched statsmodels. `boot_lm` agreed with ordinary least squares intervals. `cluster_map` treated connectivity correctly. `folds` kept identities apart, and shuffled labels gave 48%.

**Blocked claims, checked against the live listing (5,334 entries, 43.2 GB).**
- **threshold-snr-interference-m1:** The `high_vs_parathreshold` folder holds only the ten sessions of October and November 2018. The earliest session in `stimulation_effects` is 2018-06-29. No part can be tested.
- **fig4b, both hemispheres:** There are 203 raw runs (about 34 GB), timing files, templates and single-monkey localizer maps. There are no beta images, preprocessed runs or group localizer map. The sign of the deposited group t map along the anterior-posterior axis could be described, but that is not the claim's test.
- **tables6-no-tsnr-asymmetry:** Both readings could be computed from the deposited raw runs. The paper's own means (about 21 to 27) could help tell which reading is closer.

## C. What I could not check

- **Protocol and archive page:** `docs/protocol.md` and `docs/archives/` are not in the directory, so I worked from your instructions alone.
- **Cause of the speckle:** I did not open any dataset file. A histogram of alpha and grey values for one deposited stimulus would settle it, with the agreement between samples at shared pixels and a rebuilt image beside Figure S1.
- **Details credited to the authors' scripts:** These include `monkey_rd`, the run and session lists, the 200-trial cut and `lm.boot`. Printing the relevant lines would allow a check. The matching run counts and F values support the run lists.
- **Trial pipelines for tSNR and Figure 4B:** I would need tSNR per hemisphere, monkey and phase with p values under both readings, and the correlations with the deposited betas and group map.
- **Second-level fMRI models:** These cannot be checked without per-run beta maps, which are not deposited.
- **AlexNet Model II:** Accuracy with 10 instances for every reading and seed, on corrected images, would settle B5.
