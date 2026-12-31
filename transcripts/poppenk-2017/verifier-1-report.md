# Verifier report, round 1: Poppenk & Norman (2017), ds002311 v1.1.0

I counted 31 claims in the claims file. The notebook tests 20 and treats 11 as blocked. `docs/protocol.md` and `docs/archives/` were not in my directory, so I worked from your brief and the claims file.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| staircase-dot-velocity | blocked (data_missing) | Phase 1 is not in the archive, and no velocity is stored. |
| trials-to-criterion | blocked (data_missing) | Phase 2 is not in the archive. |
| fig2a-localizer-accuracy-at-goal | reproduced | BSR 0.83, range 0.75 to 1.00, both equal to the paper [25]. |
| fig2b-phase5-accuracy-at-goal | reproduced | The main reading (pooled, no response = wrong) gives BSR 1.64. The two variants that leave out no-response trials are significant (2.27 and 2.11) [27]. |
| fig2a-localizer-one-target-more-accurate | reproduced | BSR 3.25; the target is 3.31 ± 0.331 [29]. |
| fig2b-phase5-one-target-more-accurate | reproduced | BSR 6.35 when the 5-target cue and lure accuracies are averaged as two conditions. The four readings that pool trials or use cues only give 7.05 to 8.45, which would be partial [31]. See B1. |
| phase5-one-target-faster | partially_reproduced | Only "all answered, cues only" passes 1.96 (−1.98). It is outside −2.41 ± 0.241 [33]. See B2. |
| localizer-rt-load-no-difference | reproduced | BSR −1.48 [35]. |
| fig2-cue-lure-accuracy-no-difference | reproduced | BSR −0.29, 1.27 and −0.30, almost identical to the paper [37]. |
| cue-lure-rt-no-difference | reproduced | BSR 0.41, 0.67 and −0.38 [39]. |
| classifier-above-chance | partially_reproduced | Accuracy is about 0.65 per volume and BSR about 7, under every reading. This is above chance but higher than 0.58 ± 0.045 and 3.18 ± 0.318. Shuffled labels give 0.485, against the paper's chance level of 0.5 [42]. |
| classifier-insensitive-to-load-on-lures | reproduced | BSR 0.05 (−0.44 to 0.07 over seeds). Both means are about −0.20, not −0.04 and −0.08. The onset-normalized variant gives 2.15 [44]. |
| fig3a-visualization-load | blocked (data_missing) | No ratings are deposited. |
| fig3a-visualization-above-null | blocked (data_missing) | As above. |
| fig3a-visualization-lures-lower | blocked (data_missing) | As above. |
| visualization-within-trial-variance | blocked (data_missing) | As above. |
| visualization-upward-drift | blocked (data_missing) | As above. |
| criterion-visualization-scores | blocked (data_missing) | No train-to-criterion data or ratings are deposited. |
| localizer-five-targets-below-full-recall | blocked (data_missing) | As above. |
| localizer-one-target-at-full-recall | blocked (data_missing) | As above. |
| phase5-below-full-recall | blocked (data_missing) | As above. |
| fig3b-classifier-load | not_reproduced | No combination of 24 passes 1.96 under the claim's seed (maximum 1.72). One of the five registration seeds gives "reproduced". The difference is positive in all 24 [48]. |
| fig3b-classifier-lures-lower | partially_reproduced | Both ratios are below −1.96 in 24 of 24 combinations. None has both within tolerance under the claim's seed. Three of the other four seeds give "reproduced", so this is borderline [50]. |
| classifier-trialwise-normality | partially_reproduced | All BSRs are above 1.96. No combination matches all four values [52]. |
| fig4b-accuracy-reactivated-not-lower | reproduced | BSR −0.42 and −0.67, both differences negative [55]. |
| fig4b-accuracy-load-no-difference | reproduced | BSR 0.35 [57]. |
| fig4c-reactivated-slower | reproduced | Median RT gives 2.50 and 2.60; the paper has 2.51 and 2.62 [59]. |
| fig4c-rt-load-no-difference | reproduced | BSR 0.37; the paper has 0.38 [61]. |
| fig4d-classifier-five-targets-reduced | not_reproduced | BSR runs from −1.49 to 1.11 over all readings and seeds, with n = 20 [63]. |
| fig4d-classifier-other-no-difference | reproduced | Main reading BSR 0.44 and −0.25. Every reading and seed stays below 1.96 in size [65]. |
| fig4-weakening-greatest-five-targets | partially_reproduced | It holds for RT, and for evidence under some readings. It fails for accuracy under both criterion readings [67]. |

**Blocked claims, checked against the archive.** The API lists 332 files:
- 184 images and 138 events files.
- Four task JSON files and six administrative files.
- No README, `participants.tsv`, phenotype, stimuli or sourcedata.

The events columns are `onset, duration, stim, cond, rt, acc, resp, cresp`, where `resp` is the probe or 4AFC answer. No part of the 11 blocked claims can be tested. To confirm the columns I opened three small events files for sub-01 and the small top-level text files, but no images.

## B. Problems

1. **[affects a conclusion] Cell 31, fig2b-phase5-one-target-more-accurate.** The outcome depends on a reading the criterion does not spell out: the mean of the cue and lure accuracies.
   - I accept it. The paper tests "condition means", and the claims file runs this same average as a variant for fig2b-phase5-accuracy-at-goal.
   - It also gives the paper's 0.70 to 1.00 range and BSR 1.51 against 1.52, where pooling gives 0.733 and 1.64 [27].
   - The conclusion must say that pooling gives only a partial result.

2. **[affects a conclusion] Cell 33, phase5-one-target-faster.** The RT claim is not treated the same way as the accuracy claim.
   - The mean of the cue and lure median RTs was not run, although cell 31 uses that reading for accuracy.
   - The per-run median, cues only, gives −2.41, exactly the paper's value, but is labelled "not among the criterion's readings".
   - The paper does not say whether medians are taken per run, so this is an open detail that would change partial to reproduced. The claims file should have listed it.

3. **[affects a conclusion] `anatomy`, `epi_to_t1`, cell 15: the recall masks are unstable.**
   - The worst-case Dice between masks of the same participant under different registration seeds is 0.36 to 0.67 when made from the T1w. Overlap with the EPI-only mask is 0.39 to 0.54.
   - The outcomes of fig3b-classifier-load and fig3b-classifier-lures-lower change with the registration seed.
   - The DK / mean kept / TR 4 ratio for fig4d-classifier-five-targets-reduced runs from −0.95 to 0.24.
   - "Not reproduced" for these claims therefore partly reflects the substitute for FreeSurfer. It is weak evidence against the paper.

4. **[affects a conclusion] `anatomy`: labels are filled only where the carried label is 0.** Grey-matter voxels that land on fsaverage's white-matter or ventricle labels keep those labels and drop out of the mask. The docstring says each voxel "takes the nearest label of the parcellation", and `anatomy_from_epi` handles this differently (`lab < 1000`). This probably thins the masks and adds to problem 3. I could not measure the size of the effect.

5. **[affects a conclusion] Cells 6, 15, 46 and 63: data are lost to unreadable files.**
   - The classifier uses 21 participants, 17 of them with all three Phase 5 runs, and 20 for Phase 6. The paper used 23.
   - Sub-02 and sub-16 have EPI-only masks of 5,816 and 5,441 voxels, against roughly 2,500 to 3,400 for the others. The sub-02 mask visibly covers non-cortical tissue [20].
   - The loss is disclosed, and variants without these participants are shown. The two null classifier results have less power than the paper's.

6. **[affects a conclusion] Cells 13, 55, 57 and 67: late answers in Phase 6.**
   - Counting answers after 2.5 s as wrong gives −1.45, −0.94 and −0.30. The paper has −1.47, −0.95 and −0.29.
   - The files show a 2.51 s display, not the 3 s in the paper, so the authors probably scored accuracy this way.
   - The two fig4b outcomes do not change. For fig4-weakening-greatest-five-targets, accuracy would then also be greatest after 5 targets, giving "reproduced" under four of the five seeds, including the claim's own.
   - Keeping it as a variant follows the criterion, but the conclusion should state it.

7. **[does not affect a conclusion] Cells 16 and 17: no distortion correction is applied.** The argument that the images are already corrected is weak. No extra shift beats each neighbouring shift in only 9 of 14 participants, and the fieldmap's unit is assumed. The notebook does say this is not proof. Misalignment could add to problem 3.

8. **[does not affect a conclusion] Cell 52: the normality test has almost no power here.** An equal mixture of two normals two SDs apart gives a mean p of 0.472, against 0.494 for normal data. The result does not support the paper's inference against all-or-none recall. Some participants also have only 10 or 20 trials per condition, not 30.

9. **[does not affect a conclusion] Cell 44: the null result on lures depends on the measure.** The 4 to 18 s onset-normalized variant gives 2.15 (1.32 to 2.46). The means of about −0.20 fall outside both of the paper's confidence intervals.

10. **[does not affect a conclusion] Cell 18: timing is loose in some single runs.** Between 0 and 3 runs per run type sit more than one volume from the group curve. The lag curve, which peaks at the paper's delay, supports the timing overall.

**Checks that passed**
- **Quotes:** every quote in the claims file matches the paper's text, and I found no misreading that changes a test.
- **Synthetic tests:**
  - `bsr` agrees with the analytic value.
  - `cross_validate` equals a brute-force two-output ridge to 1e-10.
  - The folds are balanced.
  - The baselines and windows of `phase5_values` and `memory_values` are right.
  - `cue_volume`, `highpass`, `despike` and `Rigid` behave as described.
- **Atlas labels:** the DK and Destrieux label numbers match the named gyri.
- **Leakage:** I found no label leakage. Scaling and filtering use the whole run but no labels, and shuffled labels give 0.485.
- **RT units:** the correction is well supported. No value lies between 2,496 and 2,535,566.

## C. What I could not check

1. **Registration quality per participant.** `reg_r` is computed but never printed. Printing it, with the EPI-to-T1w mutual information per seed and mask overlays for all 21 participants under at least two seeds, would show whether problem 3 comes from failed registrations or thin masks.
2. **The effect of problem 4.** This needs mask sizes, and the Phase 5 and 6 ratios, with labels filled from cortical labels only.
3. **The missing RT reading in problem 2.** This needs the BSR for 1-target median RT minus the mean of the cue and lure 5-target medians, both pooled over runs and per run.
4. **Behavioural values.** I did not recompute them from the events files, because the brief rules out downloading the data. A per-participant table of accuracy and median RT by condition would allow it.
5. **Whether the 23 damaged files can be recovered.** They match the archive's checksums, so the damage is in the deposit. The notebook does not report an attempt to repair them.
