**Round 1 verification: Perronnet et al. 2017, ds002336 v2.0.2**

The claims file has 35 claims; the notebook tests 31 and marks 4 as blocked. No attempt record was among my materials, so all outcomes below are my own.

## A. Outcomes

"Seeds" are the five registration seeds. "Main" is the first-listed reading of each open detail, as the claims file prescribes.

| Claim | My outcome | Reason |
|---|---|---|
| fig4-motor-execution | not_reproduced | Main has 0 surviving voxels under all 5 seeds. 7 voxels exceed t = 14.1, but none are in a cluster of more than 10. The cluster-level reading gives reproduced, so this rests on the FWE-level assumption. |
| fig4-execution-imagery-similar | not_reproduced | Main maps are empty (cell 29). Cluster-level gives reproduced. The rule is itself an assumption. |
| fig4-all-nf-premotor-sma | not_reproduced | 0 of 12 cases in main (cell 31). Cluster-level gives reproduced in 4 of 5 seeds, partial in the other. |
| fig4-fmri-feedback-right-network | not_reproduced | 0 of 10 cases in main (cell 33). Cluster-level gives partial. EEG-NF also activates all five regions there. |
| fig4-fmri-nf-insula-visual | not_reproduced | 0 of 2 in main (cell 35). Cluster-level is partial or reproduced, depending on seed. |
| fig4-bimodal-m1-mtg-ipl | not_reproduced | 0 of 3 in main (cell 37). Cluster-level gives reproduced. |
| fig4-bimodal-more-widespread | not_reproduced | A, B and C are all 0 voxels, so C exceeds neither (cell 39). This is a floor effect, not contrary evidence. Cluster-level gives C 5951 against A 2186 and B 2286, and the order C largest also holds with the same 8 participants. |
| fig5-fmri-laterality-nf1 | reproduced | +0.314, t(7) = 3.84, p = 0.0064. All readings and seeds agree. |
| fig5-fmri-laterality-declines | not_reproduced | NF1 − NF3 = +0.060, p = 0.42. No reading or seed reaches p < 0.1. |
| fig5-fmri-laterality-no-condition-difference | reproduced | Main p = 0.69, 0.93, 0.71. SD exceeds the mean in C only, not in A or B. |
| fig5-eeg-nf-right-m1-negative | partially_reproduced | Right −0.078 and A > C hold, but left (+0.204) is larger in absolute value than right. |
| fig9-fmri-laterality-nf1-above-mipre | not_reproduced | +0.131, t(6) = 1.71, p = 0.138. One seed gives p = 0.099. |
| fig6-anova-condition | not_reproduced | F(2,14) = 2.59, p = 0.110. Fragile: three of five seeds give p of 0.068–0.079, and 8 mm smoothing gives p = 0.0498. |
| fig6-bimodal-above-eeg-nf | partially_reproduced | +0.137, t(7) = 1.98, p = 0.089, partial in all seeds. The wider motor area and 8 mm readings reach p < 0.05. |
| fig6-fmri-nf-not-above-eeg-nf | reproduced | p = 0.205. One seed gives p = 0.049, so the absence is weakly supported. |
| fig6-nf-above-mipre | not_reproduced | B p = 0.52, C p = 0.27. |
| fig6-bimodal-above-mipost | not_reproduced | p = 0.198. The wider motor area and 8 mm readings give reproduced in all seeds. |
| fig6-first-runs-above-mipre | not_reproduced | NF1 p = 0.45, NF2 p = 0.61. |
| fig9-posthoc-fmri-nf-above-zero | reproduced | A, B and C all have p ≤ 0.0011. See problem 6. |
| fig7-eeg-laterality-nf2 | not_reproduced | +0.047, t(8) = 1.81, p = 0.108. Both other derivations give reproduced (p = 0.019 and 0.027), so this rests on the derivation assumption. |
| fig7-eeg-laterality-improves-ns | reproduced | NF3 − NF1 = +0.036, with no significant pair in any reading. |
| fig7-eeg-laterality-no-condition-difference | reproduced | p = 0.59, 0.22, 0.35. |
| discussion-asymmetric-tendency | reproduced | fMRI −0.060, EEG +0.036. Directions only; both are far from significant. |
| fig9-posthoc-eeg-nf-above-zero | reproduced | A and B p < 0.0001, C p = 0.013. Without segment removal it is partial. See problem 6. |
| fig8-posthoc-eeg-no-difference | reproduced | Smallest of six p = 0.078. The within-participant z reading gives A–B p = 0.048. |
| fig8-eeg-nf-above-no-nf | not_reproduced | p = 0.31 and 0.12. CSP on 8–30 Hz gives partial. |
| fig8-fmri-nf-above-no-nf | not_reproduced | p = 0.40 and 0.087; both would need p < 0.1 for partial. |
| fig8-bimodal-above-mipre | not_reproduced | p = 0.34. The mean is driven by xp105: +0.021 without it, against +0.438. |
| fig8-nf-runs-above-mipre | not_reproduced | p = 0.32, 0.27, 0.43. |
| fig8-nf3-above-mipost | not_reproduced | p = 0.19. |
| fig9-imagery-without-nf-above-zero | partially_reproduced | Both fMRI tests hold (p = 0.0033, 0.0011), but both EEG tests are significant (p ≈ 0.001), contrary to the paper. |
| questionnaire-one-task | blocked: data_missing | No answers are deposited (see below). |
| questionnaire-fmri-easier | blocked: data_missing | Same. |
| questionnaire-equal-attention | blocked: data_missing | Same. |
| questionnaire-fmri-update-slow | blocked: data_missing | Same. |

**Blocked claims, checked against the archive API.**
- None of the six snapshots (1.0.0 to 2.0.2) has a file whose name suggests a questionnaire, phenotype table or source document.
- `participants.tsv` holds only ID, age and sex, and the README does not mention a questionnaire.
- No part of the four claims can be tested.

The paper states no chance level for any selection.

## B. Problems

1. **[affects a conclusion]** Cells 24–39, all seven fig4 claims. The outcome depends entirely on reading "FWE" as voxel-level. With 8–9 participants the threshold is t = 14.1–17.0, and every map is empty. The claims file orders the readings this way, so the notebook follows it. The conclusions must say that they rest on this assumption and that the cluster-level reading reverses or softens all seven.

2. **[affects a conclusion]** Cell 71, fig7-eeg-laterality-nf2. The outcome flips with the bipolar derivation, which the paper does not specify. FC1–CP1 is a reasonable first choice, but the conclusion must carry the assumption.

3. **[affects a conclusion]** Cells 55, 57 and 63, the fig6 ANOVA, C against A, and C against MI_post.
   - The outcomes change with smoothing and with the motor area. The ANOVA also changes with the registration seed.
   - Readings were varied one at a time, as the claims file asks, so 8 mm smoothing combined with the wider area was never run.
   - These should be described as unstable, not as clear failures.

4. **[affects a conclusion]** Data gap, cells 3–5. The EEG-NF BOLD run of xp102 is missing from every snapshot; I confirmed this through the API.
   - Every fMRI test using A or NF1 loses one participant.
   - xp102's post-hoc ROI comes from a concatenation without that run.
   - The near misses in fig6 cannot be separated from this loss. The notebook discloses the gap.

5. **[does not affect a conclusion]** `right_negative`, cell 49. "Laterality A > C" compares a mean over 8 participants with a mean over 9. In the "xp104 excluded" reading the paired A − C is −0.029, so on matched participants that reading would be "not", rather than the printed "partially". The main reading is positive either way (+0.026).

6. **[does not affect a conclusion]** Circular selection, in two places.
   - *EEG:* CSP filters are trained and evaluated on the same blocks. The notebook's own shuffles give a mean of about 0.38, and all three tests are significant in 22–28% of shuffles. The observed mean exceeds every shuffle. This also bears on the EEG half of fig9-imagery-without-nf-above-zero, for which no shuffle reference is given.
   - *fMRI:* `_in_mni` puts the post-hoc ROI at the maximum of TASK > REST in the same runs that are then tested against zero. The notebook does not state this.
   - Both follow the paper's method, but "above zero" is weak evidence.

7. **[does not affect a conclusion]** `cluster_p` in `xp1.py` is described "as spm_P_RF" but is not the same.
   - SPM divides by the three-dimensional term EM(D); the helper divides by the total expected count.
   - On synthetic data with similar smoothness, the smallest significant cluster was 107 voxels, against 123 with SPM's formula. The helper is therefore slightly lenient.
   - Only the cluster-level readings use it. Small clusters there could drop out, and cluster sizes are not printed.

8. **[does not affect a conclusion]** `_in_mni`, grid mirror. For xp110 the mirrored right ROI has only 100 in-brain voxels, against 215 on the left, and sits about 13 mm lateral to the anatomical mirror. The anatomical-mirror reading gives the same main outcomes.

9. **[does not affect a conclusion]** Cell 20 and `eeg_laterality`. The 100 µV limit is the author's assumption and is stated as one. On 8–30 Hz data it is very lenient, removing 0.12% of laterality segments. The 50 µV, 200 µV and no-removal variants are shown. CSP values are outlier-sensitive: A's mean is 1.56 without removal, against 0.76.

10. **[does not affect a conclusion]** Cell 16. The timing check uses an ROI chosen with the same timing, which the notebook admits. Single-run best shifts range from −3 to +4 s. The events-table and volume-0 timings are run as variants. They change the main outcome only for fig6-bimodal-above-eeg-nf (to "not") and, for volume 0, the discussion claim (to partial).

**Checks that passed**
- Synthetic tests matched expectation for `laterality`, `psc`, `rm_anova` (against statsmodels), `slice_time_correct`, `eeg_laterality`, both `csp_erd` branches, `mixed_effects_t` and the voxel-level threshold.
- The one EEG header I read (xp102, EEG-NF) confirms multiplexed float32 data in µV at 200 Hz, as `load_eeg` assumes.
- Setting aside the stored ROI masks is justified. The README says they come from each session's own GLM, with separate left and right maxima, so they are not the experiment's localizer ROIs.
- I found no hard-coded results and no misreading of the paper's text in the claims file.

## C. What I could not check

- **Registration and segmentation quality.** An overlay of each participant's normalized EPI and ROI boxes on the template would show it.
- **Which regions depend on small clusters (problem 7).** This needs the size and corrected p of each surviving cluster.
- **Whether fig6 holds under joint readings.** This needs 8 mm smoothing with the wider motor area, across seeds.
- **Whether BOLD volume 0 matches the first EEG trigger in each run.** Trigger counts are computed in cell 7 but not printed beside the volume counts.
- **How well the stored scores match each run.** Cell 16 prints the correlation only for the two mismatches; the full table would show the margins.
- **Values read from Figures 4–9 and the equations.** These are not in the supplied text, so I relied on the claims file.
- **`docs/protocol.md` and `docs/archives/`.** Neither was in the directory; I followed the instructions in the request.
