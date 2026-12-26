## A. Outcomes

The claims file has 38 claims, and the notebook has a cell for each. My outcomes are 16 reproduced, 9 partially reproduced, 6 not reproduced and 7 blocked.

"Main reading" means the reading the notebook adopts. Cell numbers are 0-based indices.

| Claim | My outcome | Reason |
|---|---|---|
| tuned-electrode-counts | blocked (data_missing) | Four of five placements are archived. The four-recording counts (reading b: 268/291/267/228, tMuA 74–130) cannot be compared with five-placement totals. Beta and gamma landing near 260 and 292 is not a match. |
| hg-most-tuned | not_reproduced | High gamma is never the largest under either [T] reading or any seed (cell 23). Gamma leads in reading b (287–289 vs 265–271) and beta in reading a (206–213 vs 117–122). |
| fig1e-hg-peak | reproduced | The peak is at 94.5 Hz (z 8.47) and high gamma has the largest component mean (cell 26). There is also a local maximum at 47 Hz with 66% of the peak height, and one at 378 Hz, so "unimodal" is loose. |
| fig1e-multiunit-response | reproduced | All 7 bins exceed 2 SE (ratios 11–18) in the main reading. The mean is 0.75 z, 9% of the peak. |
| fig1-hg-exceeds-5sd | reproduced | High gamma is the largest component, and 60.8% of presentations exceed 5 SD at 0 dB. At -10 dB it is 30.5%, which would be partial. R6_B16 reaches only 19.7%. |
| fig1-low-frequencies-unmodulated | reproduced | Pooled bins below 10 Hz are 0.05–0.48, below the lowest component (0.74) and below 1 SD. Part (a) fails within R6_B10, R6_B16 and R18_B12 taken singly. |
| fig2-v-shaped-tuning | partially_reproduced | tMuA passes. High gamma fails at half maximum in both tuning readings, because no tone reaches it below 0 dB (widths [7,0,…]). It passes at levels 0.3 and 0.4. |
| fig2g-boundaries-overlap | not_reproduced | In the main reading the minimum pairwise overlap is 10% of tones and the largest difference is 18.4 dB. Only "steepest-a" meets (b), and it squeezes every boundary into about 5 dB. |
| fig2c-tonotopy | blocked (metadata_insufficient) | The files give no anatomical axes. Part of it is testable; see B3. |
| fig2d-neighbours-differ | reproduced (depends on the definition) | With [Q-max], 19 pairs exceed 1.5 octaves, and the plotted FRAs peak at clearly different tones. The adopted Eq. 6 reading gives 0 pairs. The FRAs of the two shown pairs still correlate at 0.82 and 0.88. |
| fig2h-median-bf | reproduced (uninformative) | The pooled median is 9.12 kHz, within 7.65–9.35. An untuned FRA gives 7.97 kHz, also within tolerance. Every octave-averaged reading fails, and [Q-max] gives 6.6 kHz. |
| fig2h-bf-by-component | reproduced | p = 3.6e-3 (chi2 15.6) in the main reading, so p < 0.001 does not hold there. A few readings exceed 0.05. |
| bf-correlated-across-components | reproduced | Median R is 0.947 (Hz) and 0.949 (octaves), near the top of 0.825–0.955. Every pair has p < 1e-5. |
| fig2i-median-bandwidth | reproduced (fragile) | The pooled median is 1.40 octaves, within 1.35–1.65, by pooling (b) only. Tuning a (1.26) and every "-b" scaling fail. Component medians run from 0.87 to 2.44. |
| fig2i-bandwidth-decreases | partially_reproduced | p = 4e-40 and tMuA is below beta, but the median rises from high gamma (1.19) to ultra-high gamma (1.28). |
| fig3-model-fit-quality | not_reproduced | The minimum R2 is negative and the tMuA median is 0.585. The highest tMuA median under any reading run is 0.851, so the partial rule fails too. |
| fig3-weights-localized | not_reproduced | No pooling puts every component, or the mean, in 63–77%. Means are 94.5 (a), 100 (b) and 59.2 (c). Weights are still strongly local (an even spread gives 0.9%). |
| fig3c-dv-exceeds-ap | blocked (metadata_insufficient) | The criterion requires a known orientation. R32_B7 is partly testable; see B3. |
| fig3c-lower-frequencies-spread | partially_reproduced | Along y the criterion holds in all readings. Along x the medians rise from beta to ultra-high gamma (0.142 to 0.241) and only tMuA drops. Some readings and one seed pass along x with rho of only -0.1 to -0.2. |
| fig3ab-tmua-weights-smaller | partially_reproduced | High gamma is larger at 4 of 4 positions in the main reading, but at 2 of 4 with all electrodes as regressors and response a. The ±y difference holds throughout. The ±x difference is affected by B2. |
| fig4f-peak-near-100hz | partially_reproduced | Recordings peak at 94.5 Hz. The simulation peaks at 47.2 Hz, or 84.2 Hz with the stored baseline, both outside 90–110. The criterion defines no partial outcome; read strictly, this is not reproduced. |
| fig4g-correlation-mean-normalized | not_reproduced (hinges on B1) | Medians are 0.775 and 0.823 against 0.87–0.95. The authors' stored baseline gives 0.901 and 0.919, both within. |
| fig4g-correlation-zscored | not_reproduced (hinges on B1) | Medians are 0.839 and 0.872 against 0.585–0.815, and above the mean-normalized ones, the reverse of the paper. The stored baseline gives 0.785 (within) and 0.826. |
| fig4f-simulation-lacks-low-frequency-zscore | reproduced | Beta is 0.155 vs 0.189, and beta plus gamma 0.231 vs 0.336. Both baselines agree. R6_B10 alone goes the other way. |
| fig4c-layer-time-to-peak | blocked (data_missing) | There are no spike times in the archive. |
| fig5a-simulation-magnitude-and-frequency | partially_reproduced | Rank correlations are 0.93 and 0.96, but magnitude falls from 35 Hz (27.9) to 38 Hz (21.0). Every step holds without the 35 Hz file. |
| fig5c-experiment-magnitude-and-frequency | partially_reproduced | In the main reading magnitude rises at every step, while frequency goes 0.41, 0.59, 0.57, 0.54, 0.51, 0.59. Three "peak once" readings pass fully, and several Eq. 6 "each" readings fail. |
| fig5c-curves-correspond | partially_reproduced | Both curves lie above unity, but only 5 of 8 simulated points fall within the SD. See B5. |
| fig6a-infragranular-largest-raw | reproduced | Layers V (0.603) and VI (0.423) are largest under both measures. Layer III is 0.32–0.36 of the largest, which is not "very little". |
| fig6b-layer-shares-high-gamma | partially_reproduced | V is 56.29% (limit 56.1), VI 29.88% (limit 31.5) and the rest 13.83%. The order holds and V plus VI is 86.2%. |
| fig6-layer5-lesion | reproduced | The layer V drop is largest at 94 Hz (11.52 vs 4.41 for VI) and over 65–170 Hz (9.26 vs 3.90). |
| fig6d-contribution-grows-with-depth | reproduced | The slope is positive under both windows (5.71 per mm). With p = 0.12, six points, and layer VI at half of layer V, the evidence is weak. |
| fig6f-layer-regression | blocked (data_missing) | Neuron counts and somatic membrane potentials are absent. |
| fig7ab-segments-by-depth | blocked (data_missing) | There is no segment table. |
| fig7c-slices-largest-raw | reproduced | The slices from 800 to 1400 um are the three largest under both measures. |
| fig7d-slices-share-high-gamma | reproduced | The share is 56.8%, and the three slices are the largest, under both windows. |
| fig7h-slice-regression | blocked (data_missing) | Segment counts and membrane potentials are absent. |
| secondary-peak-375hz | reproduced | 104 of 267 electrodes have a peak at 378 Hz, 46 of them above 2 SE and 44 of those in R32_B7. No simulated run has one there. See B6. |

## B. Problems

1. **[affects a conclusion] Simulation baseline (cells 68, 71, 73).** The main result uses 100–1000 ms after onset, as [Z] says.
   - The authors' code (`analysis.py`, `get_baseline_periods`) uses the trials table's "b" rows. In these files those are the 0.3 s before each stimulus.
   - With that baseline, mean normalization passes under both frequency ranges, z-scoring passes under 10–1100 Hz, and the paper's ordering of the two returns.
   - The notebook shows this only as a variant. Any "not reproduced" for the two fig4g claims must say that it depends on this choice.
   - The claims file does not mention the code's rule in [Z], which I report as an omission.

2. **[affects a conclusion] Excluded neighbours count as zero weight (`fit_component`, `W[t] = 0`).** Under regressors "a", electrodes that were not offered to the model get weight 0 instead of missing.
   - I confirmed this on synthetic data. In a simple grid test, a true neighbour weight of 0.4 gives a median of 0 when 36% of electrodes are tuned, which is the tMuA share in R32_B7.
   - This lowers tMuA medians in fig3ab and fig3c-lower-frequencies. It also affects the shares in fig3-weights-localized and any x–y comparison.
   - Regressors "b" are free of it. There the tMuA median at +x is 0.158, not 0.0.

3. **[affects a conclusion] The grid's orientation is partly recoverable.** The Results describe Figure 2a/b as spanning "1.8 mm anteroposterior (AP) and 0.4 mm dorsoventral (DV)". Eight contacts at 200 um span only 1.4 mm, so AP must be the 16-contact axis, which is x in R32_B7 (3000 x 1400 um).
   - This assumes the archived recording was placed as in that figure. The direction (anterior or posterior) stays unknown.
   - fig3c-dv-exceeds-ap in R32_B7: at 200 um no component is larger along y, and two are significantly larger along x. Over all distances all five are larger along y. The two readings conflict.
   - fig2c-tonotopy in R32_B7: best frequency changes mainly along x (rho 0.70, against -0.26 along y), and neighbours differ less along y in the main reading (0.082 vs 0.155 octaves).
   - Neither the claims file nor the notebook uses this passage.

4. **[affects a conclusion] The median best frequency cannot separate tuned from untuned.** The notebook's own reference is 7.97 kHz, and my noise FRAs gave 7.92 kHz. The claim's status should carry this.

5. **[affects a conclusion] Figure 5 depends on the 35 Hz file.** Its background is 3.7–4.9 times that of the other runs (cell 17), so it may not be the same simulation series.
   - Without it, fig5a holds at every step.
   - Without it, the simulated curve's mean offset from unity prints as +0.00, yet cell 82 reports "same side True" from the sign of that rounded-off value. The simulated concavity comes from this file.

6. **[does not affect a conclusion] The 375 Hz test has one usable bin.** Only 378.0 Hz is within tolerance.
   - A given bin is a local maximum by chance about one third of the time (0.338 on noise), so 104 of 267 (39%) is close to chance. The 46 above 2 SE are the evidence.
   - Simulated runs have local maxima at 337 Hz (29 Hz run) and 424 Hz (23, 32 and 38 Hz runs), just outside tolerance.

7. **[does not affect a conclusion] The stored baseline of the recordings was not run.** R18_B12 and R32_B7 store 100–180 ms after onset, and the authors' code would use those rows. The notebook notes this but always uses 100–300 ms. I cannot rule out an effect on fig4g or on the 5 SD fraction.

8. **[does not affect a conclusion] Tuning reading a is very conservative.** On synthetic FRAs with an amplitude effect and no frequency tuning, reading a flagged 0% and reading b 5.5%. This supports adopting b. In b the second shuffle has no effect on the statistic.

9. **[does not affect a conclusion] tMuA readings are only partly crossed.** With tuning a, most Figure 2 tables use only the 4 SD reading. Figure 3 uses tuning b throughout, and regressors b or response b with 4 SD only.

10. **[does not affect a conclusion] The 60 Hz check is on the wrong recording for the 47 Hz peak.** Cell 27 tests R18_B12, but the dip at 60 Hz that creates the 47 Hz maximum is mainly in R32_B7. Line noise in the baseline is a possible cause.

11. **[does not affect a conclusion] Samples are not independent.** Tests treat electrodes as independent, though they are strongly correlated within a grid, and R6_B10 and R6_B16 come from one rat. Five channel pairs in R32_B7 are near duplicates and were kept, which inflates some R2 values. The paper's tests share the first weakness.

12. **[does not affect a conclusion] Undescribed series in the simulation files.** The files also hold `ECoG_i` (sample points on the electrode) and `Poly` (potentials at 100 um steps in depth, per layer or slice). The notebook does not mention them.

**Checks that passed**
- The published MD5 list matches the notebook's table.
- `band_amplitude` matches a direct filter (r > 0.99999), and the lasso path matches scikit-learn.
- Eq. 6 with weight a, and the bandwidth function, recover known values.
- The test set is separate from the selection and estimation resamples, so I found no leakage.
- Using the R18_B12 tone sequence for R6 is well supported (split-half r 0.88 and 0.65, near 0 when shifted).

**Blocked claims, checked against the archive**
- The bucket holds 13 NWB files: 4 recordings and 9 simulation files. The fifth placement is absent.
- I listed the datasets in the headers of three simulation files (layers, slices, 20 Hz). They hold extracellular potentials, stored spectra and trials, with no spikes, membrane potentials or segment counts.
- For the two regressions, only the contributions and approximate depths are available, so they cannot be fitted.
- `Poly` could give a rough multiunit proxy for fig4c, but that is not the cell-averaged spike rate the criterion needs.

**Claims file**
- I found no misquoted number.
- Two omissions matter: the 1.8 mm by 0.4 mm passage (B3) and the code's baseline rule (B1).

## C. What I could not check

- **Voltages and the full run.** I did not download the data or re-run the notebook, so loading and seeds were checked only through code and printed outputs.
- **`docs/protocol.md` and `docs/archives/`.** Neither was among my materials. I queried the archive through its public bucket listing, and I could not check how the protocol treats a missing partial rule (fig4f-peak).
- **Effect of B2.** Needed: Figure 3 tables with non-regressors set to missing, and tMuA readings under regressors b.
- **Effect of B7.** Needed: the fig4g and 5 SD outputs for R18_B12 and R32_B7 with the stored 100–180 ms baseline.
- **Chance level of the 5 SD fraction.** Needed: how often the high gamma maximum in a 50 ms window of silence exceeds 5.
- **Chance level of the bandwidth.** Needed: the bandwidth of shuffled FRAs, as was done for best frequency.
- **Reliability of the fig2d pairs.** Needed: [Q-max] from odd and even trials for the 19 pairs.
- **The 47 Hz peak.** Needed: the notch variant on R32_B7.
- **The paper's figures.** Only its text was supplied, so claims judged by eye rest on the claims file's assumed measures.
