## A. Outcomes

The claims file has 99 claims. Seeds are written +0, +1000 and +2000.

**SWF415 notebook**

| Claim | Outcome | Reason |
|---|---|---|
| fig1f-gfp-narrower | reproduced | Median signal is 0.070 for GFP and 0.335 for GCaMP. 97.4% of GCaMP neurons exceed the GFP 99th percentile. |
| fig1-neurons-per-animal | reproduced | Mean 143.0, SD 11.6. |
| fig1-active-neurons | reproduced | 5.34% inactive (target 5.3 ± 0.53). The bootstrap range is wide, 3.4 to 8.6%. |
| fig1h-timescale-range | partially_reproduced | The range is 0.23 to 94 s (velocity) or 0.23 to 105 s (all), so neither end matches but the span is wide. Reading (c), the three example neurons, was not run. |
| figs1e-ewma-best | reproduced | EWMA has the lowest mean MSE (1.557), with signed-rank p ≤ 8e-21 against each alternative. |
| figs1f-model-degradation | partially_reproduced | Five of six removals pass. Feeding rises 8.4% but p = 0.011. The full criterion is met in 51 of 84 choices of penalty animals. |
| fig2b-encoding-fraction | reproduced | 57.0 to 58.5% pooled, 57.2 to 58.8% as the mean of animals. |
| fig1-encoding-count | reproduced | 81.5 to 83.7 corrected, 89.4 to 90.9 uncorrected. Both are within 83 ± 10. |
| figs2d-gfp-control | partially_reproduced | The paper's corrected test gives 0.88, 0.29 and 0.88%, outside 2.1 ± 0.21. Only an uncorrected count at one seed gives 2.06%. "Almost no neurons" holds. |
| figs2d-wrong-behavior | not_reproduced | 10.4 to 11.0%, and 7.9% for a second set of 11 animals, against 2.7%. One animal reaches about 70%. |
| figs2e-cross-validation | reproduced | 90.7 to 91.9%, within 96 ± 9.6. |
| bgi-generalization | reproduced | With halves counted apart, 89.2% and 46.3%. The mean-of-halves reading misses the second number (38.4%). |
| figs2f-nonencoding-active | reproduced | 94.5% exceed the GFP 99th percentile and 98.0% the 95th. |
| figs2g-residual-decoding | partially_reproduced | Holds for four of five behaviors. Angular velocity fails (0.223 traces, 0.142 residuals). |
| figs2h-decoding-from-encoders | reproduced | p = 0.002 for all three behaviors at every seed. |
| fig2a-velocity-most-prevalent | reproduced | 0.440 > 0.193 > 0.149. Head curvature exceeds feeding in only 7 of 10 animals. |
| fig2b-conjunctive | reproduced | 31.9% on the 10 animals with enough feeding variance, which is the Methods' analysis for Fig. 2B (range 30.0 to 36.6). The headline 29.5% uses all 14 animals and just misses. |
| fig2c-current-behavior | reproduced | 73.5% of encoding fits are below 10 s and 9.1% above 20 s. |
| figs2i-forward-long-timescales | not_reproduced | Medians are 0.091 and 0.033, p = 0.110. The forward median misses 0.12 ± 0.012. One seed gives p = 0.044. |
| fig2d-past-velocity | reproduced | Both readings hold from 0 to -20 s at all seeds. |
| fig2d-no-future | partially_reproduced | Within one SD of 0 at every lag over 5 s, but better than the control at 8 of 10 velocity lags. |
| figs2k-past-head-curvature | reproduced | Above 0 and the control at past lags, and below velocity at all 10. The stricter SD reading holds only at -5.7 s at seed +0. |
| fig2e-velocity-rectified | reproduced | 81.6 to 83.1% under all readings. |
| fig2e-analog-slow-minority | reproduced | Analog 64 and 31, slow 23, rectified 539. |
| fig2e-head-curvature-direction | reproduced | 88 to 95% are tuned in one direction, more of them forward (182 against 77). |
| fig2e-feeding-tunings | reproduced | Analog and rectified bins of both signs are occupied. |
| figs2l-head-angle-range | not_reproduced | The medians differ by 11.2% of the SD, against a 10% bound that is the registry's own. The SDs differ by 9.2%. This is marginal. |
| figs2m-angular-velocity | reproduced | 242 fits at 5 s or more, 368 shorter. |
| fig3a-no-clusters | reproduced | By eye the embedding is one continuous cloud, with one group holding at least 98.8% of points at the 0.1 cut. |
| fig3b-graded-axes | not_reproduced | The gradients are 14 to 37 degrees apart, and feedingness has R² of 0.04 to 0.07. |
| figs3e-two-clusters | reproduced | The mean index peaks at k = 2 at all seeds and scalings. |
| figs3f-pca-variance | reproduced | 42.2% for three PCs, and 18 PCs for 75% (z-scored, as in the code). |
| fig3h-pc-mixtures | not_reproduced | 6.22% need one PC, against an assumed 5% bound. The median is 7 PCs. |
| fig6-encoding-change-swf415 | reproduced | 29.3 to 29.5% pooled over neurons encoding after correction over halves, which is the authors' denominator (B1). The headline 26.7% uses another. |
| figs6a-simulated-control | reproduced | 0 to 1.7% per simulated set, against a lowest recorded animal of 7.3 to 8.2%. |
| figs6b-bleaching | reproduced | Correlations of -0.03 to 0.09, all p ≥ 0.77. |
| fig6c-change-types | reproduced | Gains 26.6, losses 31.1, swaps 7.2, modifications 35.0%. |
| figs6i-behavior-change | partially_reproduced | Positive (r = 0.49, rho = 0.45) but p = 0.078 and 0.106. |
| figs7e-sharp-at-stimulus | reproduced | The heat rise is 0.779, against 0.315 to 0.513 in baseline animals. It fails with the 100-point variant (0.948 against 0.970). |
| figs1a-chemotaxis-normal | blocked (data_missing) | Separate assay, no data in the archive. |
| figs1b-tracking-error | blocked (data_missing) | Needs the SWF360 recording. All 38 files are SWF702. |
| figs2a-calibration | blocked (other) | It concerns the authors' Gen inference, which was not run. See section C. |
| figs4i-silencing-velocity | blocked (data_missing) | Behavioral assay, not deposited. |
| figs4i-asg-reversals | blocked (data_missing) | As above. |
| figs4i-saa-smb-ablation | blocked (data_missing) | As above. |
| figs4i-m4-mc-feeding | blocked (data_missing) | As above. |
| figs7a-recovery | blocked (data_missing) | As above. |
| figs7b-survival | blocked (data_missing) | As above. |

**NeuroPAL notebook**

| Claim | Outcome | Reason |
|---|---|---|
| fig4-neuropal-encoding-fraction | reproduced | 48.8 to 52.9% under all readings. |
| figs4b-neuropal-behavior | reproduced | Reversal p = 0.0091 and head curvature p = 0.0012, both in the stated direction. |
| figs4c-e-neuropal-activity | partially_reproduced | PCA and cv ratios are within 10%. The signal ratio is 0.824. |
| fig4-classes-recorded | reproduced | 76 classes in the DANDI labels, and 80 to 82 in the deposit's label tables. |
| fig4-left-right-asymmetry | partially_reproduced | ASE, IL1 and IL2 meet the rule. SAAD misses (r = 0.241, n = 6). No other class passes. |
| fig4a-velocity-classes | reproduced | 7 of 7 under both readings. |
| fig4a-smd-head-curvature | reproduced | 2 of 2 under both readings. |
| fig4a-new-forward-classes | reproduced | 2 of 2 under both readings. |
| fig4a-reverse-uniform-head | not_reproduced | Reverse classes are more spread out (43.2 against 29.8). The head-curvature part holds. |
| fig4a-long-timescale-classes | partially_reproduced | Four of five reach 10 s and AVK is at 9.8 s. One of five reaches 20 s. |
| fig4bc-head-steering-antagonism | partially_reproduced | SMB is sorted by its own tuning, so it cannot count. Three of the four remaining pairs are opposite and RMED/V has the same sign (B2). |
| fig4bc-gain-by-direction | reproduced | 3 of 3 under both readings. |
| fig4bc-smd-smb-forward-tuning | reproduced | All four classes meet both measures. |
| fig4bc-rmdd-switch | partially_reproduced | The fractions switch (12 against 2%, then 2 against 5%). The slope stays dorsal in reverse (0.042). |
| fig4a-feeding-pharyngeal | not_reproduced | Reading (a) yields 0 or 1 class. In reading (b) 21 to 24% are pharyngeal and AVK fails. |
| fig4a-feeding-signs | reproduced | 5 of 5 under both readings. |
| figs4g-event-averages | partially_reproduced | 12 of 14 at 10 s but 11 of 14 (79%) at 5 s. M1 and MI go the wrong way at both. |
| fig4a-variability-index | reproduced | AVA and AIM rank at 11 and 22%. The five variable classes rank at 71 to 99%. |
| figs5bc-labeling-confidence | partially_reproduced | Label confidence is unrelated (r = 0.04, p = 0.69). The ROI match score was not tested. |
| figs5e-generalization | reproduced | 0.696 > 0.504 > 0.266. |
| link-connectome-classes | reproduced | 158 of 159 neuron names and 92 of 93 classes have a node. |
| fig5a-connected-more-correlated | partially_reproduced | Electrical is highest (0.188, p = 1e-6) and unidirectional passes. Bidirectional has p = 0.059. |
| fig5b-inputs-outputs | partially_reproduced | Outputs pass (p printed as 0.0000). Inputs do not (p = 0.13). |
| fig5cd-localization | partially_reproduced | Velocity is wider than head curvature on both axes. Feeding is wider than velocity on the layer axis (0.674 against 0.510). |
| fig5e-lower-layers | reproduced | 83% in the lowest third against 35% recorded, p = 5.6e-7. |
| fig5f-long-timescale-middle | reproduced | 85% in the middle third against 53%, p = 0.0013. Only 6 of 13 classes are interneurons. |
| fig5g-variable-community | reproduced | 78% in one third against 49%, p = 0.005. |
| fig5h-variable-interconnected | reproduced | Percentiles 99.1 (count) and 100 (fraction). |
| fig6-encoding-change-neuropal | reproduced | 22.4 to 23.6% pooled. |
| fig6a-within-across-overlap | partially_reproduced | Fig. 6A gives r = 0.82. Fig. S6C is positive but p = 0.066. |
| fig6b-changing-interconnected | not_reproduced | Percentiles 93.9 (White) and 92.4 (Witvliet). |
| figs6d-cell-types | not_reproduced | Interneurons are at 28.0%, above the random 95% limit of 26.7. This is marginal, and inside at one seed. |
| fig6fg-synchronous-changes | reproduced | 6, 6 and 7 of 8 animals, against 2.7 by chance. |
| figs6e-static-control | partially_reproduced | Holds in 7 of 8 animals. 2022-06-28-07 fails. |
| fig6h-co-change-clusters | not_reproduced | p = 0.097, 0.305 and 0.205. |
| fig6h-clusters-connected | not_reproduced | The smallest p is 0.041, in one cluster. |
| fig6i-co-change-connected | not_reproduced | Unidirectional passes (p = 0.003). Electrical does not (p = 0.126) and is not highest. |
| fig7b-immediate-avoidance | partially_reproduced | Pumping falls under every reading. Velocity over 0 to 30 s against an equal time before has p = 0.28. |
| fig7b-persistent-state | partially_reproduced | Pumping stays low in every window. In 30 animals reversals rise only in minutes 1 to 3. |
| fig7de-transient-responses | reproduced | All three classes exceed 0.05 by the literal rule. The AFD part is not credible (B4). |
| fig7g-sustained-responses | reproduced | 22 of 32 classes keep their direction in minutes 1 to 2, for example NSM and IL1V. |
| figs7c-response-location | partially_reproduced | Excited classes are enriched in one region (p = 0.00019). Inhibited classes are also enriched in the lowest layer (p = 0.034). |
| figs7d-sustained-location | reproduced | All segment p ≥ 0.11. |
| fig7f-persistent-activity | reproduced | Eight classes pass, but the rule does not separate them from chance (B5). |
| fig7-heat-encoding-change | partially_reproduced | p = 0.028, but the heat figure is 30.4% against a lower bound of 31.5. It would probably pass with the authors' denominator (B1). |
| figs7f-feeding-decoders | reproduced | The 16 kept classes match the Methods. AIN, M3, M4 and MC are the four significant ones. |
| fig7-stereotyped-changes | partially_reproduced | AVK, RME and RMDD are significant. Only 7 of 16 feeding classes exceed 50%. |
| figs7h-heat-baseline-variability | reproduced | r = 0.60 and rho = 0.60, both p < 1e-9. |
| fig7j-i2-mi-m1 | reproduced | I2 falls (p = 1.3e-5). MI (1.2e-4) and M1 (0.002) rise. |
| fig7j-uncoupled-from-feeding | reproduced | Pumping is lower in every shared bin for all four classes. M4's top bin holds only 124 points after the stimulus. |
| fig7j-mi-m1-pauses | reproduced | Means are higher in pauses under both readings, but no test is significant (p ≥ 0.13). MI is higher in only 5 of 13 heat-animal detections. |

## B. Problems

1. **[affects a conclusion]** `chg`, SWF415 cell 79 and NeuroPAL cells 84 and 119: wrong denominator for the change percentages.
   - The headline divides by neurons encoding in either half without correction over halves.
   - The authors' code (CePNEM-plots cell 39, CePNEM-auxiliary cell 22) divides by neurons encoding after that correction. The Methods (Time ranges) describe the same correction.
   - On that basis SWF415 gives 29.3 to 29.5%, which is within tolerance. The notebook prints this but lists the claim as not reproduced.
   - The NeuroPAL notebook never prints it. Scaling by the SWF415 ratio (1252/1141) gives roughly 33% for heat and 25% for baseline, both within tolerance. This is my estimate, not an output.

2. **[affects a conclusion]** NeuroPAL cell 43, `Classes.BY_TUNING`: circular test for SMB.
   - SMBD and SMBV are assigned by the sign of their own head-curvature tuning, so opposite signs are guaranteed.
   - The claims file says SMB cannot test the claim and must be shown apart. The notebook counts it as the fourth pair and does not mention the circularity.

3. **[affects a conclusion]** SWF415 cell 25: the GFP claim is listed as reproduced although the corrected test gives 0.29 to 0.88%. The authors' code uses the corrected count for Fig. S2D. The 2.06% match is uncorrected and falls to 1.76 and 0.88% at the other seeds.

4. **[affects a conclusion]** NeuroPAL cells 107 and 109: the transient-response rule is not specific.
   - 78 of 94 classes exceed 0.05.
   - AFD rests on one detection. Its value of +0.445 is against the recording mean, and its change from the 4 s before is -0.066, so its activity was already high.
   - No pretended-stimulus control was run.

5. **[affects a conclusion]** NeuroPAL cell 117: the criterion "at least one class" cannot fail in practice. A pretended stimulus in baseline animals gives 9 of 95 classes beyond 0.075, against 8 with the real one. The neuron rate differs modestly (10.4 against 6.5%).

6. **[affects a conclusion]** SWF415 cell 41: the headline uses all 14 animals. The Methods say Fig. 2B uses "the same analysis" as Fig. 2A, which leaves out animals without feeding variance. The code does this with `enc_stat_dict_pt`. The result of 31.9% is shown only as a variant.

7. **[affects a conclusion]** NeuroPAL cell 59: the ROI match score is neither tested nor mentioned as untested. The authors' code reads it from per-recording files that the Zenodo record does not list.

8. **[does not affect a conclusion]** `cepnem.py`: the sampler is overconfident.
   - The notebook's own rank test (SWF415 cell 83) fails for 7 of 10 parameters. The true c_v and c_h fall outside the central 90% in 13.6 and 15.2% of cases.
   - My synthetic test shows the same (14.0 and 14.3%) and improves to 11.5 and 11.0% with a log(s) step of 0.025. This supports the grid explanation.
   - Half-decays agree with the authors' (r = 0.96 for encoding fits). The docstring's "far finer than the priors" is misleading. Marginal results should be read with this in mind.

9. **[does not affect a conclusion]** SWF415 cell 27, wrong-behavior control: the ±200-point lag limit and the choice of animals are the author's. No other lag range was run, and the NeuroPAL variant in the claims file is missing. One animal drives much of the excess.

10. **[does not affect a conclusion]** `hierarchical`, NeuroPAL cell 20: 48 of 95 class fits stopped at the iteration limit. In a synthetic test with low spread, the fit collapsed to a variability of 0.04 where the true value was above 0.2. The lowest indices may be understated. Rankings are stable across seeds.

11. **[does not affect a conclusion]** NeuroPAL cell 21: Forwardness, Dorsalness and Feedingness omit the paper's σM/σD factor and use median behavior ranges in place of appended behaviors. Signs are unaffected, printed sizes are not comparable, and the missing factor is not stated.

12. **[does not affect a conclusion]** NeuroPAL cell 31: the two deposit-only animals are left out without saying so. Signal for heat animals uses the whole recording, where the criterion asks for the pre-stimulus part. SAAD misses narrowly on six animals.

13. **[does not affect a conclusion]** NeuroPAL cell 27: the five-split cross-validation is prepared (`SPL`, `TST`) but never used, although 20 baseline animals have no gap. The claim fails on signal regardless.

14. **[does not affect a conclusion]** SWF415 cell 91: the 100-point variant fails the criterion. Unstimulated animals also show large rises near the split (1.921 at +78 points). The NeuroPAL variant was not run.

15. **[does not affect a conclusion]** SWF415 cell 15: reading (c) of the timescale range was not run and is not mentioned.

16. **[does not affect a conclusion]** `SEEDS`: three seeds were used where the protocol asks for five, with shorter chains for the further two. This is stated.

17. **[does not affect a conclusion]** SWF415 notebook: eight blocked claims appear only in the opening table, with no reason or evidence given.

18. **[does not affect a conclusion]** Cell 0 of both notebooks still holds the author's full outcome table, so this round was not blind. I set outcomes from the outputs and criteria, and differ on five claims: figs2d-gfp-control, fig2b-conjunctive, fig6-encoding-change-swf415, fig4bc-head-steering-antagonism and, in the other direction, none of the remaining 95 beyond these four.

19. **[does not affect a conclusion]** Claims file, places to correct:
    - fig2b-conjunctive and fig2b-encoding-fraction do not say that the Methods' Fig. 2B analysis excludes animals without feeding variance.
    - fig6-encoding-change-swf415 does not say which correction defines "encode in at least one half".

**Checks that passed.** The Gaussian process likelihood, Benjamini-Hochberg correction and elastic net agree with reference implementations. The lag-decoder splits keep a gap of at least 101 points. The change test follows the authors' code. The replacement of truncated pumping in five files is justified and disclosed.

## C. What I could not check

- **Blocked claims.** The DANDI API lists 38 files, all SWF702. The Zenodo record lists seven files, none described as an assay or SWF360 dataset. I did not open them. A listing of the recording names in `fit_results_lite` would settle figs1b.
- **figs2a-calibration.** It needs only recorded behavior and public code, so it is testable in principle by running the authors' Gen inference on simulated traces. The notebook tests its own sampler, which is a different question.
- **fig7-heat-encoding-change and fig6-encoding-change-neuropal.** I could not confirm the percentages or p-value with the authors' denominator. Printing `C.whole(...)` counts per animal in cells 84 and 119 would do it.
- **fig4bc-head-steering-antagonism.** Tuning by the D/V in the SMB labels, where the files give it, would allow a non-circular test.
- **fig7de-transient-responses.** The same rule at a pretended stimulus in baseline animals would show its chance rate.
- **figs5bc-labeling-confidence.** ROI match scores per neuron are needed, or a statement that they are not deposited.
- **Hierarchical fits.** The objective and variability index with a higher iteration limit would show whether the 48 unconverged classes matter.
- **Loaded data.** I did not download recordings or re-run the notebooks, so I relied on their printed comparison of the DANDI files with the deposit.
- **Figure-only values.** Asterisks and values shown only in figures, and Table S1, are not in the paper text supplied.
