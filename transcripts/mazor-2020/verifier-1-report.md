**Verdict: 29 claims reproduced, 4 partially reproduced, 5 not reproduced, 0 blocked, out of the 38 in the claims file.** I ran no analysis on the recordings. I tested the helper functions on synthetic inputs and queried the archive's file list. `docs/` (the protocol and archive pages) was not among my files, so I worked from your instructions alone.

"Main" below is the notebook's 35-participant primary reading. Cell numbers are 0-based: B = `behaviour_mazor_2020.ipynb`, F = `fmri_mazor_2020.ipynb`.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| performance-matched | reproduced | Accuracy is 75.1% and 76.1%, d' is 1.479 and 1.502. Paired tests give t = -0.90 and -0.30 (B17). |
| responses-balanced | reproduced | Rates are 0.493 (p = 0.70) and 0.503 (p = 0.83), within tolerance (B19). |
| highest-confidence-most-common | reproduced | Level 6 has the highest mean count for all four responses, and also in proportions (B21). |
| confidence-higher-for-yes | reproduced | 4.71 against 4.09, t(34) = 4.82 (B23). |
| maximum-confidence-share | reproduced | Shares are 45.5% and 26.2%, t = 5.63. Without the top rating, t = 2.39, p = 0.022 (B25). |
| auroc2-yes-above-no | reproduced | t(34) = 8.29, yes higher (B27). |
| auroc2-no-below-discrimination | partially_reproduced | "No" is below the baseline (t = -5.63 and -5.45). "Yes" is significantly above it under both readings (t = 4.03 and 4.21), where the paper has p = 0.07 (B29). |
| auroc2-equal-for-orientations | reproduced | t(34) = 0.06, p = 0.95 (B31). |
| rt-correct-faster | reproduced | Raw means are 850 and 939 ms; log-time t = 10.49 (B33). |
| rt-yes-faster | reproduced | Raw means are 850 and 896 ms; t = 3.37, p = 0.002 (B35). |
| button-presses-equal | reproduced | No level differs (smallest p = 0.143). Levels 1 and 6 need more presses than 3 and 4 in both tasks (B37). |
| zroc-slopes | reproduced | Discrimination slopes are 1.007 to 1.015 and detection slopes 0.68 to 0.71, in all readings (B39). |
| model-sdt | reproduced | "Yes" exceeds the other three (t > 23, all seeds). With signal SD 1 the yes/no difference is gone in 4 of 5 seeds; the fifth has p = 0.038 (B43). |
| model-dynamic-criterion | reproduced | With the Appendix values, detection is positive in all 5 seeds and discrimination is never positive. It fails if the Appendix values are combined with the code's criterion search (B45). |
| model-attention-monitoring | reproduced, fragile | All four quadratic terms are positive in every seed. The linear yes/no difference is significant at the base seed (p = 0.0003) but in only 3 of 5 seeds (B47). |
| confidence-linear-rois | reproduced | All four signs are as stated, p ≤ 0.007, in every reading (F18). |
| confidence-linear-no-interaction-rois | reproduced | None of the 12 tests is significant in any reading (F20). |
| confidence-linear-no-interaction-fpc | reproduced | Nothing survives at voxel or cluster level under any mask (F22). |
| wholebrain-no-task-by-confidence | reproduced | No cluster survives in either direction (F24). |
| rtpj-confidence-by-response | not_reproduced | The main cluster has 14 voxels at the exact printed peak, z 3.70, FWE p = 0.615. It survives (40 voxels, z 4.76) only with the authors' physiological columns, which are not in the dataset (F26). |
| rtpj-quadratic | reproduced | Overall t = 5.57; detection minus discrimination t = 2.11, p = 0.042. The task part is lost with physiology (p = 0.130) and with 39 participants (p = 0.074) (F28). |
| rtpj-linear-interaction-survives | not_reproduced | t(33) = 0.81, p = 0.43; not significant in any reading (F30). |
| prespecified-rois-no-quadratic | partially_reproduced | The ventral striatum is significant (t = 2.34, p = 0.025); the other three are not. With slice timing first it is p = 0.055, which would be "reproduced" (F32). |
| prespecified-rois-no-interaction-categorical | reproduced | None of 16 tests is significant in main. One is (vmPFC, linear yes minus no) under O7b, p = 0.041 (F34). |
| fpc-positive-quadratic | reproduced | FPl, FPm and BA46 give p = 0.003, 0.031 and 0.003. FPm fails under O7b (p = 0.071) (F36). |
| fpc-quadratic-in-detection | reproduced | FPm t = 2.89 and FPl t = 4.35; holds in every reading (F38). |
| fpc-no-quadratic-in-discrimination | reproduced | p = 0.99 and 0.35; null in every reading (F40). |
| fpm-linear-interactions | partially_reproduced | Detection is more negative than discrimination (t = -2.50, p = 0.018). Yes minus no is not significant (t = 0.90, p = 0.38) (F42). |
| wholebrain-quadratic-detection-clusters | not_reproduced | One cluster survives (45 voxels at [6,35,32]) and it holds none of the three printed peaks. With the authors' physiology it holds the pre-SMA peak, which would be "partial" (F44). |
| wholebrain-no-quadratic-discrimination | reproduced | Nothing survives; the largest cluster has 4 voxels (F46). |
| rba10-linear-by-task | reproduced | t(34) = -3.09, p = 0.004, in the authors' cluster. With physiology p = 0.060 (F48). |
| quadratic-similar-for-yes-and-no | reproduced | None of five regions differs (smallest p = 0.147) (F50). |
| metacognitive-efficiency-uncorrelated | reproduced | 0 of 12 Spearman correlations are significant (F52). |
| variance-ratio-uncorrelated | reproduced | 0 of 6 are significant and all are below 0.25 in absolute value, under (i) and (ii) (F54). |
| switch-against-repeat | partially_reproduced, provisional | The four "none" regions hold. FPl is p = 0.0547 under (a)(i), which rounds to 0.05 and passes, but p = 0.060 to 0.134 under the other three readings (F56). The pair coding is also wrong (B1). |
| global-confidence-correct-trials | not_reproduced | vmPFC is positive (t = 3.36) and BA46 negative (t = -3.64), both opposite to the paper; pMFC and ventral striatum also pass correction (F58). |
| no-main-effect-of-task | reproduced | None of seven ROIs is significant (smallest p = 0.29). No main whole-brain cluster survives, but one does in each of two variants (p = 0.046 and 0.047) (F60). |
| cross-classification-visibility | not_reproduced | Neither region passes correction in any split, correction or sidedness; the smallest corrected p is 0.147 (F62). |

**Blocked claims:** the notebook lists none, and I agree. The archive's file list (1,095 files) confirms that there are no physiological recordings. That limits the first-level models but blocks no claim.

**Chance level:** cross-classification chance is 50% in both the paper's design and the notebook. On random data `cross_classify` averaged +1.7 points over 150 draws, which I take as sampling noise.

## B. Problems

1. **[affects a conclusion] `fmri.pair_kind`, F56.** The paper pairs trials of the same stimulus *category*, for example signal present followed by signal present.
   - The function compares raw `stimulus` codes. In detection, "present" is coded 1 or 3 by grating orientation, so a present trial followed by a present trial of the other orientation is not a pair.
   - My synthetic test confirmed this. About a quarter of valid detection pairs are lost (14.6 against 19.5 per 40-trial block). Reading (b) has the same fault.
   - FPl sits at p = 0.0547, so the outcome could move either way. Fix the coding and rerun.

2. **[affects a conclusion] Missing readings for switch-against-repeat, F56.** The criterion names O3 and O7. The table omits the voxel mean (O7b), although those betas exist, and slice timing first, which was never fitted for this model. Neither omission is stated in the notebook.

3. **[affects a conclusion] No physiological regressors, F11, F26, F44.** The Methods include them and the dataset lacks them, so O4(b) is the right main reading. However, two "not reproduced" outcomes become "partially reproduced" with the authors' columns: rtpj-confidence-by-response and wholebrain-quadratic-detection-clusters. The conclusions should say that these failures may reflect missing data.

4. **[affects a conclusion] Outcomes near threshold depend on the reading.**
   - They are prespecified-rois-no-quadratic, prespecified-rois-no-interaction-categorical, fpc-positive-quadratic, rtpj-quadratic and rba10-linear-by-task.
   - The tables show this; the conclusions must state it.

5. **[affects a conclusion] Appendix 3 may be mislabelled, F58.**
   - The authors' "global confidence" map correlates 0.89 with the notebook's *main effect of correct trials* and -0.04 with its confidence modulator.
   - That main effect also gives vmPFC -3.22, pMFC -2.42 and BA46 +4.55, close to the printed -3.06, -2.48 and 3.77. FPl does not match (-1.61 against +1.52).
   - This is strong evidence of a wrong contrast, not proof. The outcome stays "not reproduced".

6. **[affects a conclusion] Seed dependence of model-attention-monitoring, B47.** In my 40 extra simulations the linear yes/no difference was significant in 48%, and all four quadratic terms in 98%. The direction was the same in all five notebook seeds, but one run of 35 simulated participants is close to a coin flip.

7. **[does not affect a conclusion] Regions under O9.** The introduction says the authors' clusters are used "where this analysis finds none". `fmri.regions` uses them always, even though F44 finds its own medial frontal cluster and the physiology variant finds an rTPJ cluster. These clusters come from the same participants, so tests in them are not independent of selection.

8. **[does not affect a conclusion] Unsettled run timing, F8 and F9.** In six runs the best-fitting clock is 6.7 to 26.9 s away from the one used. They are kept, with no check that leaves them out. Its effect on the cluster claims is unknown.

9. **[does not affect a conclusion] SPM replaced by Python and ANTs.** This is stated and reasonable. Agreement with the authors' maps is moderate (0.60 to 0.85), so exact cluster sizes should not be expected.

10. **[does not affect a conclusion] Unsourced or unprinted settings.** The readout time (0.030625 s) and echo difference (2.46 ms) are typed into `preprocess` and `field_hz` without a source. O5(b) is not run because the authors' `orth` field is 0, but that value is never printed.

11. **[does not affect a conclusion] AUROC2 variant, B29.** Setting one participant's two detection areas to 0 gives yes minus no t = 7.84, against 7.83 printed. It does not recover the paper's other two values (-4.20 against -4.89, and 1.41 against 1.84), so it explains the discrepancy only in part.

12. **[does not affect a conclusion] Dropped participants in cross-classification, F62.** Split (a)(i) uses 26 of 29 participants. This shows only in the degrees of freedom.

13. **Claims file, reported and not corrected.**
    - [affects a conclusion] switch-against-repeat says "same stimulus" where the paper says "same stimulus category". This probably led to problem 1.
    - [does not affect a conclusion] M5 says that onsets count from the sixth volume. In this dataset that holds for only two participants, and the notebook rightly follows the data (B7).

**Checks that passed:**
- **On synthetic inputs:** meta-d', the zROC slope, polynomial coefficients, the Bayes factor, slice timing and the HRF peak. Smoothness was estimated slightly high, and cluster error was about 3% on null data.
- **Atlas labels:** the indices match FSL's own label files.
- **Sample:** the 35 participants and their run counts match the paper exactly.

## C. What I could not check

- **Switch against repeat with correct pairs.** Needed: F56 rerun with detection stimuli coded present or absent, under O7b and slice timing first as well.
- **Normalization quality.** The match to the template falls to 0.62 (MP02364), and only numbers are given. Needed: overlays of the normalized structural and mean functional images for the worst cases.
- **Influence of the six badly timed runs.** Needed: F26 and F44 repeated without them.
- **Whether the surviving medial frontal cluster overlaps the authors' pre-SMA cluster.** Needed: the voxel overlap, and the region tests repeated in this analysis's own cluster.
- **Claims about the authors' files** (`orth` = 0, the 35 names and runs, onset shifts, `makeFig2.m`). I did not open the repository. Needed: these values printed by a cell.
- **Field-map direction.** It was tested in three participants, with small differences in match (for example 0.342 against 0.332). Needed: the same comparison for everyone.
