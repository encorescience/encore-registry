**A. Outcomes (20 claims in the claims file, none blocked in the notebooks)**

| Claim | Outcome | Reason |
|---|---|---|
| trial-counts | reproduced | Cell 19: 67978 / 72000 / 24610 rows, exact match. Each experiment has 3 participants and 600 trials per target level in Experiment 2. |
| fig3-isoluminance-settings | reproduced | Cell 21: L-M range 31.30°, SD 12.33°; S-(L+M) range 3.55°, SD 1.69°. Both readings agree. |
| fig4a-achromatic-summation | reproduced | Cell 23: 4.48 dB, factor 1.676 (paper 4.47 dB, 1.67), which lies between √2 and 2. |
| fig4a-achromatic-dipper-pattern | reproduced | Cell 25: dichoptic slope 1.057 (paper 1.06). Dip, half-binocular above binocular and convergence all hold, under both readings of each part. |
| fig4bc-chromatic-summation | reproduced | Cell 27: 4.659 dB / 1.710 and 4.767 dB / 1.731, both above the achromatic 4.483 dB. |
| fig4-facilitation-and-handle-slopes | reproduced | Cell 29: facilitation 2.626, 2.339, 1.569; handle slopes 0.518, 0.579, 0.338. All within tolerance, and S-(L+M) is smallest on both measures. |
| fig4bc-chromatic-dichoptic-masking | reproduced | Cell 31: 1.304 and 1.210 (paper 1.3 and 1.21). |
| fig4def-psychometric-slopes | not_reproduced | Cell 33: detection β fails all three readings (monocular 3.50, 3.89, 4.86 for AC, L-M, S-(L+M)). High-pedestal β is 1.51, 1.47, 1.32 (reading a) and 1.93, 1.46, 1.36 (reading b), outside 1.17–1.43 under both readings. The dichoptic part holds under reading (a) only. At most one of the three parts holds, and the criterion needs two for a partial. The slopes match the deposited ones (cell 16, median difference 0.007 dB), so the gap is between the paper's text and its own numbers. |
| fig5-threshold-elevation-pattern | partially_reproduced | Cell 35: same-chromaticity holds under readings (a) and (b). For "weakest between achromatic and chromatic", reading (b) holds (mean 7.96 below 13.21) but reading (a) fails by 0.11 dB (AC target with L-M mask 11.85 vs L-M target with S-(L+M) mask 11.74). |
| fig5h-dichoptic-slopes | reproduced | Cell 37: β 3.410, 5.373, 2.833 (paper 3.42, 5.38, 2.83). Every off-diagonal cell is below the smallest diagonal cell. |
| fig6-disc-dippers | reproduced | Cell 39: ratio 1.481 (paper 1.49) and all pattern parts hold. The disc dichoptic slope is 1.123. |
| fig6b-disc-slopes | reproduced | Cell 41: disc dichoptic β is 2.44 (reading a) and 2.39 (reading b). Both are below 4 and above the other arrangements (1.48 and 1.58). |
| summation-range-all-stimuli | reproduced | Cell 43: ratios 1.676, 1.710, 1.731, 1.481 all lie in √2 to 2, and both chromatic ratios exceed the achromatic one. |
| table1-simplex-fits | reproduced | Cell 45: RMSE 1.585, 1.383, 1.466, 1.047; ω 1.003, 1.016, 0.992, 0.881, with the disc ω lowest. The result is stable across all 5 seeds. |
| table1-simplex-s-exponents | partially_reproduced | Cell 47, at the claim's seed: q 11.90 and m 1.069 are within tolerance, but p is 19.96 against 16.01 ± 1.6. The order holds (p and q highest, m lowest). Across seeds p is never within tolerance and the order holds in only 2 of 5 (see problem 1). |
| fig7-bayesian-omega | reproduced | Bayesian notebook, cell 9: wμ MAP 0.979, 1.051, 0.950, 0.879 with the disc lowest. The 95% HDI and the 95% equal-tailed interval (ETI) both contain 1 for every data set and every seed. |
| table1-m-range | reproduced | Bayesian notebook, cell 11: all 8 m values lie in 0.9–1.54 and are within 10% of Table 1, at all 5 seeds. |
| figa3-disc-one-participant | partially_reproduced | Bayesian notebook, cell 13: reading (b) holds (P7's normalized dichoptic threshold is 13.1 dB against 19.5 and 22.0). Reading (a) holds only in part: P7's ω (0.74) is the lowest, but P1 (0.93) and P6 (0.91) are also below 0.98, so the readings do not agree. |
| fig8-cross-pathway-weights | reproduced | Bayesian notebook, cell 15: wRgB 1.20 is within 1.11 ± 0.111 and is the largest weight. wAcB and wByA are the weakest under both readings, and the wRgB HDI [0, 3.51] and ETI [0.18, 4.67] contain 1. This holds at all seeds and in the variant with the condition-9 code error corrected. |
| fig8-swan-prediction | reproduced | Bayesian notebook, cell 17: predicted proportion correct falls below 50% in all three same-chromaticity conditions (minima 19.9%, 24.1%, 40.3%). The data part is described only. P1's L-M and S-(L+M) dips (36–38%) fit "one participant". |

No claim is treated as blocked, so step 4 does not apply.

**B. Problems**

1. **[affects a conclusion]** Main notebook, cells 45 and 47 (`simplex_fit`): the S-(L+M) simplex fit is poorly identified.
   - Across the 5 seeds, p ranges 8.2–20.0 and q ranges 1.8–11.9, and only 6 of 100 starts finish within 0.01 dB of the best fit.
   - At the claim's seed, p = 19.96 sits against the cap of 20.
   - The input means also differ from the deposited ones: P3's S-(L+M) dichoptic threshold at pedestal level 3 is 2.68 dB off (cell 16), which moves the mean by about 0.9 dB. This comes from the psignifit version substitution.
   - The outcome of table1-simplex-s-exponents therefore depends on the seed and on the psignifit version. The notebook does not separate the two.
2. **[may affect a conclusion]** Main notebook, cell 35: reading (a) of fig5 fails by only 0.11 dB. The deposited Experiment 2 thresholds differ from these fits by up to 0.076 dB per cell (cell 16), and an elevation is a difference of two fits. Plausible version differences could therefore flip reading (a), but the elevation matrix from the deposited `MCSthresh` was never printed.
3. **[does not affect a conclusion]** Bayesian notebook, cell 7: the AC dipper fit did not converge cleanly (1454 of 10000 transitions divergent, R-hat 1.063, smallest n_eff 81).
   - wμ is stable across seeds (0.979–0.992), so fig7 is safe.
   - The AC MAPs for p and q (8.40 and 6.74 against 7.06 and 5.63) are unreliable.
   - Those MAPs, from the claim's seed only, are the fixed AC parameters of the fig8 model (cell 15). The sensitivity of fig8 to them was never tested.
4. **[does not affect a conclusion]** Sampling (`bayes.sample`): 4 chains with 10,000 kept draws, against the paper's 64 chains with 100,000 kept. This is stated as a deviation, and the interval margins around 1 are wide enough.
5. **[does not affect a conclusion]** Cell 13 against `dippers.counts`: the markdown says Experiment 1 and 3 target contrasts are rounded to whole dB, but `counts` does not round (only the Experiment 2 jobs do). The match with the deposited thresholds (median difference 0.003 dB) suggests this makes no difference.
6. **[does not affect a conclusion]** `dippers.discriminate` docstring: it says a NaN ends the R `while` loop. In R, `while (NA)` raises an error. The port's behaviour can therefore differ from the R code in degenerate cases. No start failed (cell 45).
7. **[does not affect a conclusion]** Cell 37: the Experiment 2 slopes are never compared with the slopes deposited in MCSdata.RData; only the thresholds are compared (cell 16).
8. **[does not affect a conclusion]** Bayesian notebook, cell 17, `predict_same`: the mask is fixed at 16 normalized units for all three pathways, attributed to qmd plotMCSstan. The predicted curves are identical across all 6 fits, which fits the fact that only Z affects the same-chromaticity predictions. I could not confirm the attribution.

**C. What I could not check**

- **Port fidelity.** The Stan models, `errorfit`/`discriminate`, the bounds (for example p in (1, 3)), the sigma priors Uniform(1e-3, 1e3) and the plotting mask value could not be checked against manuscript.qmd, because the code is not among my materials. Outputs that would settle this: the qmd chunk text, or the MAPs of the deposited stanfit1-4.RData and MCSfit.RData printed beside the refits.
- **Archive listing.** From my sandbox, the OSF API query did not return the file listing, so I relied on cell 3's listing (15 files, hashes matching).
- **Outputs that would resolve problems 1, 2, 3 and 7:**
  - the simplex fit run on the deposited `allthresh` and `allthresh3`;
  - the threshold elevation matrix computed from the deposited `MCSthresh`;
  - the Experiment 2 slopes compared with the deposited ones;
  - the fig8 fit repeated with fixed parameters taken from each Experiment 1 seed, or from Table 1's values;
  - an AC dipper refit with more warmup or a higher `target_accept`, reporting divergences.
