## A. Outcomes

The claims file has 34 claims: 30 tested and 4 blocked. My outcomes are 13 reproduced, 9 partially reproduced, 8 not reproduced and 4 blocked. Cell numbers are 0-based.

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-accuracy-increases-with-vd | reproduced | t(20) = 15.66, 21 of 21 positive. With RT up to 1.25 s it is 16.72. Both are within 15.7 ± 1.57 (cell 17). |
| fig1b-rt-decreases-with-vd | reproduced | t(20) = -4.29 on all trials, or -3.75 with late responses removed. Both are within ± 0.395 (cell 19). |
| suppfig2d-mean-rt-value-task | reproduced | 771.9 ms, s.e.m. 20.2; 760.8 ms with late responses removed (cell 21). |
| methods-lost-trials-rare | not_reproduced | 203 of 8399 trials (2.42%) have no response within 1.25 s, against a bound of 1% (cell 23). Only the narrower count of onsets with no kept response (0.38%) is below 1%. |
| suppfig1-model-fits-behaviour | reproduced | M1: accuracy r = 0.916, RT r = 0.951. All seeds and M2 are within tolerance (cell 25). |
| supptable2-model-parameters | partially_reproduced | M2 has 2 or 3 of 4 means within tolerance, depending on seed. M1 has 1 of 4. Sigma is always too high (cell 28). |
| suppmethods-leaky-model-lowest-bic | partially_reproduced | The leaky model is lowest in every run (694 to 717). Boundary (848 to 1049) and core (1153 to 4928) are far outside tolerance (cell 30). |
| fig1c-centroparietal-cluster | reproduced | One positive cluster of nine under M1 L2 (P1 and P2) and M2 P2 L2. L1 gives 10. This depends on an inferred montage (B1) and an unplaced significant channel (B2). |
| fig1c-cluster-correlation | reproduced | r = 0.653 to 0.670 in all readings, p < 1e-60 (cell 37). The spread is 0.32, against the paper's 0.15. |
| suppfig1e-best-electrode-correlation | reproduced | r = 0.899 to 0.912 (cell 39). Taking the best of 10 random electrodes already gives 0.828, so the value is weak evidence. |
| fig2a-slower-accumulation-slow-trials | reproduced | Fast exceeds slow under W1 (+0.33, p = 0.72) and W2 (+5.39, p = 3e-5). W1 is essentially zero, and is -0.01 for seed +2000 (cell 43). |
| fig2b-slower-accumulation-difficult-trials | reproduced | Easy exceeds hard under W1 (+0.37) and W2 (+0.84), and in all variants (cell 45). |
| fig2ab-rt-modulation-larger-than-vd | partially_reproduced | W2 supports it strongly (5.39 against 0.84). W1 does not (0.33 against 0.37). The readings disagree, so this is a judgement (cell 47). |
| fig2ab-common-boundary | partially_reproduced | Fast/slow converges robustly. Easy/hard passes in the main run (0.289 < 0.325), but at the response it fails for M2 and seeds +2000, +3000 and +4000 (cell 49). |
| fig2c-slope-predicts-accuracy | reproduced | W2: r = 0.557, interval 0.13 to 0.81. W1: 0.489, with an interval that barely excludes zero. L2 intervals include zero (cell 51). |
| suppfig2b-no-accumulation-passive-viewing | blocked (data_missing) | The control EEG experiment is not in the archive. |
| suppfig2c-accumulation-perceptual-task | blocked (data_missing) | Same. |
| suppfig3a-slopes-weakly-predict-rt | reproduced | Reading (a) gives -0.140 (M2) and -0.126 (L2), within -0.13 ± 0.013, p < 0.001. The main reading narrowly misses at -0.149; judged on it alone, the outcome is partial (cell 55). |
| suppfig3a-short-long-rt-slopes | partially_reproduced | Reading (a), log RT: short r = -0.008 (p = 0.84), long r = -0.210 (p = 2e-8). Both tests hold, but the short value is outside -0.06 ± 0.006 (cell 57). |
| suppfig3b-no-serial-autocorrelation | partially_reproduced | Main R² is 0.0226, above the 0.0209 bound. L2 (0.0207) and seeds +3000 and +4000 pass. R² is small but above the shuffled range (up to 0.0149). The criterion defines no partial outcome, so this is my judgement (cell 59). |
| suppfig3b-slopes-independent-of-alpha | reproduced | R² = 0.0062 with 7 cycles and 0.0072 with 5, against a bound of 0.0088. L2 fails at 0.0097 (cell 62). |
| fig3c-pmfc-tracks-eeg-accumulation | not_reproduced | No surviving cluster under G1, G2, M2, L2 or 22 subjects. Maximum Z near the peak is 0.92 to 1.50, against 3.71 (cell 74). |
| supptable1-other-eeg-clusters | partially_reproduced (weak) | Precentral survives only under L2 V1 (91 voxels, Z = 3.30) and M2 V1 (Z = 3.83, outside tolerance). Lingual never survives. The main G1 and G2 maps have neither (cell 76). |
| results-pmfc-specific-to-eeg-regressor | not_reproduced | The EEG coefficient is never significantly higher. RT is higher as built, p = 0.03. VSTIM and RT clusters cover the location (cell 79). |
| methods-pmfc-without-vd-rt-regressors | not_reproduced | Maximum Z at pMFC is 1.04, and other clusters survive (cell 81). |
| suppfig3cd-pmfc-short-and-long-rt | not_reproduced | Maximum Z is 1.96 to 2.06 for short RT and 0.91 to 0.93 for long RT. Nothing survives (cell 83). |
| suppfig3e-eeg-better-than-boundary | not_reproduced | t between -0.51 and 0.13 in all six combinations (cell 85). |
| fig3d-ppi-vmpfc-striatum | partially_reproduced | Models (a)(c) and (b)(c) give one negative cluster, peak (8, 26, -8) or (6, 24, -6), centred on ventromedial or subgenual cortex. A separate striatal cluster is not shown (B4). |
| results-vmpfc-striatum-modulated-by-vd | not_reproduced | Striatal local maxima are at most 2.30 and none survive. No vmPFC cluster survives, and the mean VD coefficient there gives p ≥ 0.42 (cell 91). |
| supptable1-vd-map | not_reproduced | At most 4 of 13 peaks matched; 7 are needed for partial (cell 95). |
| supptable1-rt-map | partially_reproduced | 20 of 25 (G2 V1) and 18 of 25 (G1 V1); 23 are needed (cell 97). |
| supptable1-vstim-map | reproduced | 15 of 16 under G1, V1 and V2 (cell 99). |
| suppfig4b-accumulation-reward-task | blocked (data_missing) | The reward task is not in the archive. |
| suppfig4c-pmfc-reward-task | blocked (data_missing) | Same. |

**Blocked claims, checked on the OpenNeuro API.** Snapshots 1.0.0, 1.0.1 and 1.0.2 hold the same 184 file names. They cover 22 subjects with `task-main` only: 44 BOLD, 44 events, 44 EEG data, 22 EEG event and 22 T1 files. The README describes no other task. It names an earlier accession, ds001219, which the API says does not exist. No part of the four claims can be tested.

## B. Problems

1. **[affects a conclusion]** Cells 8–9, `CHANNELS`, `infer_layout`: the montage check may be circular.
   - The notebook says the names are "the usual order of the same cap" and that the correlations are a check. The `vbd.py` comment says LAYOUT is "the order inferred from the data".
   - If the comment is right, "39 of 42 within 22 degrees" is not independent support. No source for the cap order is cited.
   - Cluster location and the "midline centroparietal" label rest on this.
2. **[affects a conclusion]** Cell 35: channel X64 is significant in every reading (t = 4.6 under M1 P1 L2) but is excluded because it has no position. If it lies beside the cluster, the nine-electrode result becomes ten. The exact match with 9 is therefore fragile, and it also changes with L and seed.
3. **[affects a conclusion]** Cells 72–89: with no group pMFC cluster, an 8 mm sphere at the printed peak replaces it.
   - This is stated as an assumption and is reasonable for a negative result.
   - The ROI claims (specificity, boundary) and the PPI therefore do not test the paper's region. In 14 of 21 subjects the PPI seed is the whole sphere, with no EEG-related voxels.
4. **[affects a conclusion]** `vbd.regions`, cell 89: the striatum box is too generous.
   - It has a volume of 69 cm³ before brain masking, several times the anatomical striatum.
   - It contains both PPI peaks, (8, 26, -8) and (6, 24, -6), which are medial frontal or subgenual rather than striatal.
   - Only 45 to 70 voxels fall in the tighter caudate box.
   - One contiguous cluster counted in both boxes should not be reported as the paper's two clusters.
5. **[affects a conclusion]** Cells 43–62: several outcomes flip with the seed or with M or L. These are fig2ab-common-boundary, suppfig3a-slopes-weakly-predict-rt, suppfig3b-no-serial-autocorrelation, suppfig3b-slopes-independent-of-alpha and the W1 comparisons. Conclusions should say so and should not mix favourable readings across claims without comment.
6. **[affects a conclusion]** Cell 47: W1 is a poor window for fast trials, because it includes pre-stimulus time when RT is below 600 ms. The authors' reply to reviewers says the 600–100 ms window is "now only used" for the model correlation. This favours W2. W2, however, uses windows of different length for fast and slow trials.
7. **[does not affect a conclusion, as far as shown]** `fmri_args`, `subject_glm`, `neural_series`: trials flagged as noisy are removed from the averages and slopes but not from the fMRI EEG regressor. This is not stated. They are about 2.4% of trials, but they are the amplitude outliers of an amplitude-modulated regressor. No variant is shown for the central null result.
8. **[does not affect a conclusion, as far as shown]** The 171 late responses (RT over 1.25 s) stay in the EEG slopes and fMRI models, although the paper excludes lost trials. Variants without them exist only for behaviour and the model fit.
9. **[does not affect a conclusion]** Cells 13–14: excluding sub-14 is reasonable but not proven. The Table 2 ordering fits sub-13 and sub-14 equally well. Leaving out sub-13 is shown only for the behavioural tests. The 22-subject EEG map also shows no pMFC effect (maximum Z 1.45).
10. **[does not affect a conclusion]** Cell 28: M1 is the main reading, though M2 matches Supplementary Table 2 better (mean nDT 0.293 s against 0.348 s for M1; the paper gives 0.29 s). M2 and L2 are run for the main EEG map only, not for the reduced, split, boundary or PPI models.
11. **[does not affect a conclusion]** Cells 94–97: the note that `localZ` is NaN "when the sphere leaves the brain mask" is wrong.
    - `group_z` sets voxels outside the mask to 0. NaN marks voxels missing in at least one subject.
    - Two unmatched RT peaks, (24, -4, 72) and (-16, -2, 74), lie in such gaps. Matching both would give 22 of 25, still below 23.
12. **[does not affect a conclusion]** Cell 97: peak matching is lenient for RT. One cluster of 97,255 voxels, about 41% of the brain mask, matches most positive peaks under G1.
13. **[does not affect a conclusion]** The fMRI pipeline replaces FSL with its own FILM and FLAME 1 versions, uses ANTs SyN for FNIRT, a different MNI template and no B0 unwarping.
    - These are disclosed, except that the template difference is only in the `template()` docstring.
    - The VSTIM map (15 of 16) and event locking (40 of 43 runs at 9 to 11 volumes) argue against a gross pipeline failure.
14. **[does not affect a conclusion]** Cell 61: the cited wavelet source was not read, so 7 cycles is a default. This is disclosed, and 5 cycles gives the same result in the main reading.

**Helper tests on synthetic data.** I found no coding error.
- `film` recovered known betas, with null Z s.d. of 1.01 to 1.06.
- `flame1` gave a null Z s.d. of 1.03, and 0.91 with no between-subject variance.
- `_ks_logp` matched an independent calculation, and the simulator matched an independent one.
- `slope`, `trial_slopes`, `neural_series` timing, `noisy_trials`, `electrode_clusters`, `alpha_power`, `pbcor`, `fixed_effects` and the high-pass filter behaved as expected.
- A three-subject recovery run with 2,000 simulations recovered lambda closely, but k, sigma and nDT poorly. This fits the weak subject-level match in cell 28.

**Claims file.** I found no misreading of the paper text or supplement in the items I compared. The Supplementary Table 1 peaks and Supplementary Table 2 rows agree. Its W1 reading is weaker than presented (see 6).

## C. What I could not check

- **Protocol and archive page:** `docs/` is not in my materials. I could not read the rule for readings that differ, so those outcomes are my own judgement.
- **Main-text figures:** only text and the supplement were supplied. I could not compare the Figure 1c inset or the Figure 3d slices.
- **Montage:** a cited cap order, X64's correlations with its neighbours, and cluster results with X64 placed at its best site would settle B1 and B2.
- **Noisy and late trials in fMRI:** EEG-regressor maps without them would settle B7 and B8.
- **sub-13 against sub-14:** the EEG cluster and pMFC result with sub-13 left out instead would settle B9.
- **Registration quality:** only a T1-to-template correlation is given (0.908 to 0.949). EPI-to-T1 overlays, or a group mean EPI in MNI space, would let me judge alignment at pMFC.
- **PPI anatomy:** cluster overlap with an anatomical atlas of caudate, putamen, accumbens and vmPFC would settle B4.
- **PPI and ROI claims under M2 and L2:** these were not run.
- **Anything needing the raw data:** I did not download the data or re-run the notebook. The duplicate sub-05 run 1, the sub-14 timing offset and the coverage gaps are taken from its outputs.
