# Round 1 verification report: su-2026

I read the claims file (51 claims), the paper, the helper modules and all three executed notebooks. I checked file lists on DANDI and in the public S3 bucket, and tested the helpers on synthetic data. I did not download data or open the paper's code.

- **Outcomes:** 31 reproduced, 15 partially_reproduced, 3 not_reproduced, 2 blocked.
- **No partial rule:** where a criterion defines no partial outcome, I used it when the direction or one half holds but a value or the other half does not. These are marked †.
- **Main reading:** where the Methods and the code differ, I followed the claims file and took the Methods as main.

## A. Outcomes

### Patch-seq notebook

| Claim | Outcome | Reason |
|---|---|---|
| patchseq-sample | reproduced | All eight counts match (96 cells and 28 mice; 27/8, 15/7, 54/13). |
| patchseq-ne-identity | partially_reproduced | Dbh is found in 60/64 libraries (0.938) and all four markers in 58/64 (0.906). Both are above 90% but below 100%. Only 64 of 96 cells have a library, and reading (c) was not run. |
| patchseq-ap-waveform-spinal-vs-cortex | reproduced | Main p=0.00018; the code's variant gives p=0.0099. |
| patchseq-ap-waveform-spinal-vs-cerebellum | reproduced | Main p=0.040; variant p=0.030. Mouse means in the main reading give p=0.063. |
| patchseq-tau-cortex-vs-spinal | partially_reproduced | Main p=0.0027 with cortex longer. The frozen table gives 4e-5, and no sweep rule gives 4.6e-5. See B3. |
| patchseq-tau-cortex-vs-cerebellum | partially_reproduced | Main p=0.014 with cortex longer. The frozen table gives 0.00031. See B3. |

### Anatomy and gene-expression notebook

| Claim | Outcome | Reason |
|---|---|---|
| lc-definition | partially_reproduced† | Volume (0.1255 mm³) and LC count (1,506.9) match. The adopted sub-coeruleus reading gives 488, outside 367±95. Two other readings fall inside (290 and 329). |
| axon-density | blocked (methods_underspecified) | See "Blocked claims" below. |
| axon-length-and-branching | reproduced | Longest 70.32 cm, slopes 17.72 and 32.98, ANCOVA p≤2.3e-17. The mean of 34.20 cm matches only for the 80 fully traced cells; all 132 give 28.50. |
| single-neuron-primary-targets | reproduced | Mean correlations are +0.649 within forebrain and −0.646 with P/MY. |
| markov-renewal-model | reproduced | Model +0.546/−0.564; shuffled model −0.069/−0.066. See B11. |
| cortical-innervation-by-distance | reproduced | rho=−0.717, permutation p=0.0002. |
| mapseq-consistent | reproduced | +0.398/−0.286. Forebrain-primary somata are more dorsal (4,260 vs 4,497 µm). |
| dorsal-ventral-projection-targets | reproduced | Median depth 4,356 vs 4,731 µm. |
| retrograde-dorsal-cortex-ventral-spinal | reproduced | Median DV −3.751 (cortex) vs −4.355 mm (spinal cord). |
| snrnaseq-single-cluster | blocked (methods_underspecified) | The nuclei count matches (4,743). The silhouette score is NaN at K=1 under both methods, so the criterion cannot be evaluated. See B10. |
| pseudospace-graded-genes | reproduced | Variance explained is 0.799 and 0.459. Both gene pairs have opposite signs. |
| merfish-pseudospace-dorsal-ventral | reproduced | DV rho=+0.438, stronger than ML (−0.326) and AP (+0.183). |
| retroseq-projection-gene-space | reproduced | Medians are ordered cortex, cerebellum, spinal cord; p=3e-31. The Methods' rule leaves only 2 cortex cells, but the code's rule (n=410) agrees. |
| projection-and-expression-axes | reproduced | Angle 19.5°, both axes DV-dominant, bootstrap p=1e-4. Resampling animals gives p=0.038. |

### Task physiology notebook

| Claim | Outcome | Reason |
|---|---|---|
| figs12-trials-per-session | reproduced | Reading (c): mean 338.3, range 94 to 558. |
| iti-mean | partially_reproduced† | The mean matches (4.73 s). The range does not: the maximum is 292 s, and 0.8% of intervals fall outside the widened range. |
| fig4c-choice-history | reproduced | The pooled fit gives McFadden R² 0.573, 0.881 predicted, tau 1.52. The per-mouse mean fit is unusable (B9), but per-mouse medians agree. |
| fig5a-engagement-reward-history | reproduced | Lag-1 reward 1.583±0.219 across 38 mice. |
| fig5e-switch-history | reproduced | Lag-1 no-reward 1.758±0.167 across 33 mice. |
| ed9h-spontaneous-lick-preference | reproduced | Reading (b) only: r=0.364, just inside the lower bound of 0.351. Reading (a) gives 0.341. See B4. |
| fig6c-choice-change-rpe | partially_reproduced† | With the criterion's Q-model term, rho is 0.677, 0.936 and 0.983, all outside 0.756 to 0.924. Only the regression's own logit gives 0.814. |
| fig4g-go-cue-excitation | reproduced | 206 of 207 (0.995), all increases. |
| fig4h-tonic-phasic-anticorrelation | reproduced | r=−0.362 and −0.387, both within tolerance. |
| figs15f-tonic-modulation-vs-engagement | partially_reproduced† | r=−0.371, p=4.4e-7, outside −0.59±0.059. |
| fig5b-baseline-predicts-ignore | reproduced | Reading (b) 46.9%; reading (a) 53.6% is outside. Rates are higher before ignored cues (3.71 vs 3.19). See B1. |
| fig5c-ignore-ventral | partially_reproduced | p=0.036 with a ventral gradient, but R²=0.110. One edge session moves p to 0.062. |
| fig5d-ignore-on-anatomy-axes | partially_reproduced† | r=0.316 and 0.300, both significant but below 0.324. |
| fig5g-switch-dorsal | partially_reproduced | Reading (a): p=0.047, dorsal, R²=0.092. Reading (b): p=0.074. This rests on the switch definition and on one edge session. |
| fig5h-switch-on-anatomy-axes | not_reproduced | Main reading r=0.197 (p=0.067) and 0.178 (p=0.098). No variant reaches tolerance. |
| fig5k-cortical-input-switch | reproduced | Groupings (a) p=0.011 and (c) p=0.014. This rests on the grouping: (b), with 8 neurons, gives p=1. |
| figs17i-baseline-axons-vs-spiking | reproduced | Sessions vs neurons Fisher p=0.019. Cortex-projecting vs others p=0.69 and 0.18, a weak absence with n=8. |
| fig6-outcome-responsive-fraction | reproduced | 79.7%, 73.9% and 74.9%, all within 76.8±7.68. |
| fig6a-outcome-space | not_reproduced | The distribution is nonuniform (kNN p=0.013) and the anterior component agrees. The DV slope is ventral in all three settings (−2.64, −1.75, −0.79), and the criterion needs dorsal. |
| figs18d-outcome-not-on-anatomy-axes | reproduced | All p≥0.088. The test could only detect \|r\|≥0.21, and within mice r reaches −0.29 (p=0.007). |
| fig6f-outcome-angles-nonuniform | partially_reproduced | Methods windows give z=26.2 and 28.0, outside tolerance. The code's windows give 19.46, which matches. |
| fig6f-cortex-projecting-rpe-biased | not_reproduced | Methods windows give p=0.19 and 0.26, with the direction as claimed. The code's windows give W=0.038, p=0.013, close to the printed values. n=8, against 15 in the paper's code. |
| fig6g-rpe-vs-no-reward-populations | reproduced | rho=0.94, p=0.0048; the other group's t=11.4. See B12. |
| fig6h-opposing-behavior | reproduced | Slopes +0.145 and −0.087, Welch p=6e-19. |
| fig6i-axons-rpe | reproduced | Outcome +0.186, chosen value −0.274, angle comparison p=0.0002 in every window. |
| fig6j-cortical-input-more-positive | reproduced | Groupings (a) and (c) have p<2e-6. Grouping (b) gives p=0.033, 0.069 and 0.0089. |
| figs14-waveform-space | partially_reproduced† | Slope symmetry and PC1 have p=0.0002, and peak-to-trough time rises dorsally. On the notebook's own scale (0 = symmetric), dorsal spikes are less symmetric (1.03 vs 0.54). |
| ed15c-waveform-axis-vs-gene-and-projection | partially_reproduced† | The waveform axis is DV-dominant (0.904). Its difference from the expression axis is not significant (W=5.47, p=0.075). |
| figs15q-spontaneous-vs-task-licks | reproduced | r=0.533, inside the 0.539 limit. This depends on a baseline subtraction; without it r=0.874. See B5. |
| figs15t-crosscorrelogram-outcome-axis | partially_reproduced† | The outcome axis is significant in most settings. The absence is not stable: switch (b) gives p=0.0085 to 0.049, and respond-vs-ignore ranges from 0.010 to 0.253 across fold splits. |
| figs16-pupil-spiking | partially_reproduced† | tau is 3.07 or 3.43 s, within tolerance. The trial-wise correlation goes the wrong way: 7 positive, 31 negative. The lagged correlation is positive (0.178 at 1 s). |

### Blocked claims
- **axon-density:** I agree it is blocked. DANDI holds only NWB, JSON and TSV files, with no imaging. For brain 744783 the bucket has raw, fused and one denoised volume, and I saw no axon segmentation among the folders I listed.
- **What could be tried:** the criterion does supply a density measure (axon-positive volume over region volume). With a segmentation, the ipsilateral half could be attempted. The denoised volume was not tried or mentioned.

## B. Problems

1. **[affects a conclusion] The drift regressor is missing and this is never stated.** The Methods and the claims file require mean spike amplitude in every spiking regression.
   - `choice_measures` and `outcome_fit` in `lcne.py` omit it. No text in the notebook says so; cell 6 only prints that no `spike_amplitudes` column exists.
   - The Methods' removal of abrupt-drift periods is not mentioned either.
   - This touches fig5b, 5c, 5d, 5g, 5h, 5k, 17i and all Fig. 6 spiking claims. The shifted null in cell 34 is already 8.7%, not 5%.
2. **[affects a conclusion] Spatial tests run below the paper's own minimum sample.** The Methods say spatial analyses were done only with at least 100 valid samples. Cells 37 to 43, 53 and 55 use n=78 or 87 without saying so. The claims file also omits this rule.
3. **[affects a conclusion] Sweeps with missing quality values are treated as failures.** In `sweep_rule` (`lcne_patch.py`), a NaN bridge balance or bias current fails the comparison. The criterion applies the rule only "where the files hold the values". The number of missing values is not printed. The rule cuts tau from 94 to 69 cells and decides between reproduced and partial for the cortex-vs-spinal claim.
4. **[affects a conclusion] Video licks are loaded but never used.** The ed9h criterion asks for video licks where a session has them. `load_session` reads `tongue_movements`, but cell 22 uses only lick-sensor times and does not say so. The match is marginal.
5. **[affects a conclusion] The baseline subtraction in cell 75 is not in the criterion.** The in-trial baseline is subtracted from both curves, citing "cell 17 of the code". The 0.2 s bins the criterion names are not implemented. The outcome depends on this step.
6. **[affects a conclusion] The unit sample is smaller than the paper's, and this is not explained.**
   - There are 207 units against 241, 87 with a position against 115, and 8 cortex-projecting against 15.
   - Selection depends on a refitted learning rate; 88 sessions fail that cut.
   - Without the session filter, the ignore gradient has p=0.23 and the switch gradient p=0.63.
7. **[affects a conclusion] The text in cell 82 does not match the outputs above it.** It appears to come from another run.
   - It says the switch gradient is significant in none of the four sets; the table gives p=0.0415 for the main set.
   - It says 90 units with a position; the table has 87.
   - It gives Rayleigh z as 27.5 and 20.9; the table has 25.0 and 19.5.
   - It says session 785956 was "left out"; it was added.
8. **[does not affect a conclusion] Cell 9 misstates convergence.** It says R-hat is at most 1.10 for 99% of session parameters. Cell 8 prints a 99th percentile of 1.123.
9. **[does not affect a conclusion] The main per-mouse fit of fig4c diverges without comment.** In cell 16 a coefficient reaches 150 and the mean reward curve does not decay. The likely cause is near-separation in mice with few trials.
10. **[affects a conclusion] snrnaseq-single-cluster is listed as tested but cannot be.** In cell 25 the score has no value at K=1, and BIC keeps falling to K=15. The MMIDAS runs hold 4,845 cells, not 4,743. The criterion shares this flaw, because it asks for a K=1 score.
11. **[does not affect a conclusion] Step size in the Markov model.** `_grow` advances 1 µm per step but applies a transition matrix counted per reconstruction segment (about 10 µm in the Methods). The Methods simulate 10 µm steps. Region changes may be about ten times too frequent. The signs would probably hold, but this was not checked.
12. **[does not affect a conclusion] The fig6g test is close to circular.** Neurons are grouped by the sign of their outcome response, then tested across bins split by outcome. The criterion prescribes this, but the notebook should say it.
13. **[does not affect a conclusion] patchseq-ne-identity, reading (c) is missing without explanation.** Cell 16 also counts raw k-mer reads instead of CPM, which is not stated as a deviation.
14. **[does not affect a conclusion] Tetrode units pass the ISI rule by default.** `unit_table` fills their missing values with 0. Cell 6 shows the values are absent, but no text gives the consequence.
15. **[does not affect a conclusion] Relevant author files are not mentioned.** The bucket holds `LC-NE-beh-ephys-summary_2026-07-12_03-45-06/`, with `combined_unit_tbl.pkl` and `features_combined_beh_all.pkl`. From their names they may hold unit selection, labels or features. I did not open them.

**Helper checks that passed:** `ols` and `logit_fit` match statsmodels. False-positive rates were 2.7% to 6.5% for the Rayleigh, Watson-Wheeler, spatial and axis tests. The CCA axis matches scikit-learn, and mesh volume and containment are correct. The Q-model recovers RPE with r≥0.99.

## C. What I could not check

| Not checked | Output that would settle it |
|---|---|
| Whether any amplitude or drift signal exists in the files | The full list of `units` columns and any drift-related objects |
| Effect of missing sweep values (B3) | NaN counts per rule, and tau with those sweeps kept |
| Effect of video licks (B4) | Number of sessions with `tongue_movements`, and r using them |
| Whether passages cited from the paper's code say what the notebook claims, including the fig15q subtraction | The cited lines quoted in the notebook |
| Why 34 units are missing | A table of excluded units by failed criterion, including the 5 unused cortex-projecting units |
| Whether waveform units are all Neuropixels 2.0, as the claim requires | Probe type per session |
| Markov step size (B11) | Median SWC segment length, and a run with 10 µm steps |
| Whether mixed reward delays occur within a session, since `trial_table` uses the smallest | Number of sessions with more than one delay |
| Definition of a partial outcome | `docs/protocol.md` was not among my materials |
