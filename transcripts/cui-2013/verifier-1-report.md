# Verification report, round 1: Cui et al. 2013 on CRCNS mt-1

**Independence problem.** The author's outcome table and summary were still in the notebook I was given (`reproduce_cui_2013.ipynb`, cell 40). I had printed the whole notebook before noticing, so I have seen the author's outcomes. The outcomes below come from the printed numbers and the criteria, but this was not a blind review.

`docs/protocol.md`, `docs/archives/` and the attempt record were not in my directory. I followed the task text instead. The claims file has 29 claims: the notebook tests 20 and blocks 9.

## A. Outcomes

"Split 0" is the claim's own seed. "n/5" counts the five random splits.

| Claim | My outcome | Reason |
|---|---|---|
| methods-recordings | partially_reproduced | Cell 11: 84 moving-aperture units, 73 at 60 Hz and a median of 18.02 min all match. The total (84 vs 102), the static/full-screen units (0 vs 18) and the repeats (0 vs 20) do not, because those data are not deposited. Only 68 responses are distinct. |
| methods-exclusions | blocked (data_missing) | There are no M2 units, and 16 M1 responses are lost to duplicate files. The M1 half can be run on 68 responses: the null model wins in 1 at split 0, and in 0 to 4 across splits (paper: 2). |
| methods-fixational-eye-movements | blocked (data_missing) | Eye data are at 60 or 75 Hz, so microsaccades cannot be tested. The drift half can be approximated (see B9). |
| subunit-formulation-equivalent | reproduced | Cell 20: rank-sum p = 0.95 (signed f) and 0.51 (rectified f). The rectified variant is worse in the paired test (p = 9e-6), but that test does not decide. |
| fig2h-preferred-direction | blocked (data_missing) | No random-dot direction tuning. |
| fig3-example-neuron | blocked (metadata_insufficient) | The unit is not named, and cell 39 finds no unique match. |
| fig4a-explained-variance | blocked (data_missing) | No repeated-segment data. |
| fig4b-likelihood-improvement | blocked (data_missing) | The 20 recordings with repeats cannot be identified. |
| fig4c-metrics-correlate | blocked (data_missing) | Needs fig4a. |
| suppression-improves-most | partially_reproduced | Cell 21: 0.88 improved is within tolerance. The splits by type (0.40, 0.24, 0.24) are not. Same outcome in 5/5 splits, but not_reproduced with per-unit sparseness (0.77). |
| best-model-likelihood-gain | reproduced, weakly | Cell 22: only one of eight readings passes (O1b, O2b, median: 15.2, 8.7, 7.4%). The plain reading gives 23.2, 10.1, 14.1%. |
| fig5a-both-components-add | partially_reproduced | Cell 23: both tests give p = 1.5e-8, which the selection builds in. No reading matches all three means. |
| fig5b-circular-variance | partially_reproduced | Cell 24: with the other parts held fixed, medians are 0.55, 0.56, 0.96. NS-Sup exceeds DS-Sup (p = 1e-7). The alternated refit (0.65, 0.66, 0.94) would be reproduced. |
| fig5c-suppression-delayed | not_reproduced (main reading) | Cell 25: E against DS-Sup p = 0.16, and the NS-Sup lag is 48.8 ms. Reading O4b reverses this, and the latency measure is unsafe (B1, B2). |
| fig5d-nssup-farther | reproduced, fragile | Cell 26: 1.18 vs 1.75, p = 0.002. Holds in 2/5 splits and in none of the three variant fits. Raw weights, as Eq. 10 is printed, give the opposite sign (p = 0.006). |
| fig5e-nssup-more-dispersed | not_reproduced | Cell 27: p = 0.095 (0.052 unscaled). 0/5 splits. |
| fig5f-group-counts | not_reproduced | Cell 28: 8, 20 and 15 of 43. The 0–30° bin (5) is not above the inner bins. Partial in 2/5 splits. |
| fig5f-opponent-overlaps | reproduced | Cell 29: 0.44 against 0.25 and 0.30. 5/5 splits and all variants. |
| fig6a-antagonistic-with-nssup | not_reproduced | Cell 30: 2/8 and 2/4, neither above half. Only 8 units; 1/5 splits passes. |
| size-tuning-nssup-strength | blocked (data_missing) | No size tuning data. |
| opponent-below-baseline | blocked (data_missing) | No random-dot tuning or baseline. |
| fig7a-flow-correlations | not_reproduced | Cell 31: 1 of 6 components at every lag reading. One listed reading was not run (B4). |
| fig7b-mo-es-diverge | partially_reproduced | Cell 32: rho = -0.38 and r = 0.93 pass. r = 0.607 just misses the 0.61 lower limit. No reading passes at split 0. |
| fig7b-dssup-drives-divergence | reproduced, very fragile | Cell 33: rho = -0.375, 10/10 levels. Three of the other four splits give 0 or 1 level. |
| fig7c-mo-follows-translation | partially_reproduced, fragile | Cell 34: MO above ES at 4/4 levels (paired) but above DS-Sup only at 0/4. Unpaired gives 0/4. Not reproduced in the other four splits. |
| fig8c-es-decodes-better | reproduced under reading (b) only | Cell 35: errors are lower on all three axes with Poisson noise. Held-out motions (a) and noise-free training (c) show no gain. 4/5 splits. |
| fig8c-nssup-no-further-gain | not_reproduced (main reading) | Cell 36: the full model is better by 5 to 7%, p < 0.05 on all axes. Reverses under the "peak" gain (B5). |
| fig8d-gain-depends-on-type | not_reproduced | Cell 37: antagonistic is worse (-22, -24% for vx, vy) and opponent gains most. Only 4 antagonistic units. |
| decoding-degrades-off-center | reproduced | Cell 38: worse in 6/6 comparisons at both displacements with a centre-trained decoder. That result is close to built in. |

## B. Problems

1. **[affects a conclusion] `mtsim.latency`, `Fitter.normalise`, cell 25.** Latency is the argmax of a kernel whose sign is unconstrained.
   - `normalise` flips the sign only when the kernel and the speed tuning are both negative at their peaks. A kernel whose largest lobe is negative is therefore timed on a smaller positive lobe.
   - In a synthetic check, a kernel with its dominant lobe at 100 ms returned 500 ms.
   - This happens in the real fits. In cell 16, the NS-Sup kernels of units 15 and 23 have their largest lobe negative, at about 900 and 580 ms. Their reported latencies are 333 and 352 ms.
   - Many NS-Sup latencies in cell 15 exceed 500 ms, which is implausible. The 0–300 ms variant does not fix the sign problem.
   - The fig5c failure may therefore be an artefact.

2. **[affects a conclusion] Kernel range, O4b (`fit_readings.ipynb` cell 7).** With 24 lags, a reading the claims file allows, fig5c is reproduced (11.9 and 32.4 ms; p = 0.04 and 0.01) and fig5d is not. O4b was run on one split only. The main notebook never says these outcomes flip.

3. **[affects a conclusion] Sign and identifiability of suppression are never checked (`Fitter._linear`, `Pop.groups`).**
   - Weights are constrained to be ≤ 0, but kernels and speed tunings are free in sign. A "suppressive" component can therefore facilitate at some lags.
   - `groups` uses theta_p without looking at the tuning width b. When b is near 0, theta_p means nothing.
   - I ran `fit_unit` on synthetic units. Opponent suppression, and antagonistic suppression alone, were recovered.
   - With antagonistic DS-Sup plus NS-Sup, all 4 seeds gave b of 0.05 to 0.21 and a DS-Sup centre on the wrong side. Two of the 4 selected the NS-Sup-only model.
   - This was one parameter setting, so it shows a risk and not a rate. It bears on the low antagonistic count and on fig5f-group-counts, fig6a and fig8d.

4. **[affects a conclusion] `flow_correlations`, cell 31.** The fig7a criterion also lists "all data" as a reading. Only the test segments were run, and this is not stated. The required count of neurons with a significant nontranslational correlation is also missing.

5. **[affects a conclusion] Decoder gain, `clones`/`respond`, cell 36.** "Sum" versus "peak" gain is the author's own choice and is not in the claims file.
   - Under "peak" with the same noise reading, the full model is not better (-6.9, -4.5, +1.5%), so fig8c-nssup-no-further-gain would be reproduced.
   - The 1-s count window and 10 repeats per motion are also the author's choices. They appear only in a docstring.

6. **[affects a conclusion] Held-out decoding is uninformative (`decode`, cell 35).** It fits 201 parameters to 200 motions without regularisation, giving errors up to 568%. The reproduced outcome rests on in-sample error with noise. The 1000-motion held-out variant shows no significant ES gain.

7. **[affects a conclusion] Penalty strengths, `PEN`, `fit_readings.ipynb` cell 4.** They are declared as assumptions. Only their effect on likelihood was varied, on eight units. Their effect on latency, distance, dispersion and overlap was not tested. The oscillating kernels in cell 16 suggest it matters.

8. **[affects a conclusion] Dependence on the split.** Outcomes change with the split for best-model-likelihood-gain, fig5d, fig5f-group-counts, fig6a, both fig7b claims, fig7c, fig8c-es-decodes-better and fig8d. For fig7b-dssup-drives-divergence and fig7c, split 0 is the most favourable of the five. These should not be reported as firm.

9. **[does not affect a conclusion] fixational-eye-movements, cells 12–13.** The criterion blocks only the microsaccade part, but the notebook blocks the whole claim. Of the six drift values, 1.55 deg/s (53 most-kept recordings, smoothed) falls within 1.515 ± 0.09. The choice of 53 is the author's, and microsaccades are not removed.

10. **[does not affect a conclusion] Flow amplitudes, cell 3.** Translation SD ranges from 0.70 to 14.25 deg/s across files, while gradients are mostly near 1 or 2 per s. The notebook prints this range without comment and does not check that units agree across files. If they do not, the fits and Figure 7 simulations of those units would be wrong.

11. **[does not affect a conclusion] Cell77.** It has 215,916 spikes in 18 min, about 200 Hz, which is doubtful for a single unit. The notebook does not flag it. It is not among the units with both components at split 0.

12. **[does not affect a conclusion] Repeated stimulus blocks, cells 8 and 10.** In Cells 6, 11, 13, 14 and 15, a test segment can have its stimulus twin in the training data. This is disclosed, but no run without these units is shown.

13. **[does not affect a conclusion] Convergence, cell 14.** 9 to 21% of split-0 fits stopped at the 8-round limit. No check of the effect is given.

**What checked out**
- The fixation mask, overlap, direction difference, 20-Hz threshold setting and expansion field behave correctly on synthetic inputs.
- The null-model rate comes from training data, and smoothness is chosen inside the training set.
- Handling of the duplicated multisite files and the Cell6 offset is supported by the outputs.
- I found no misreading of the paper in the claims file. Two criteria are incomplete: methods-recordings has no partial rule, and fig5b does not say which refit decides.

**Archive check for blocked claims.** The bucket holds one data zip, one scripts zip, the description, a file list and checksums. The zip's directory lists only Cell1 to Cell84 and a README. The description's field list, as far as I read it, names no M2 data, repeats, random-dot tuning or 500-Hz eye traces. Only the M1 null-model rule and an approximate drift speed can be tested.

## C. What I could not check

- **Velocity field.** I did not open `GetVelField.m`, `DemoScript.m` or `LogSpeedTune.m`, because they are dataset files. I could not confirm that the flow is centred on the moving aperture, or the sign and units of each component. Printing the script text next to a numerical comparison with `field` would settle it.
- **The README inside the data zip.** The notebook never shows it. Its text should be printed, as it may explain the multisite files or the spikes after the stimulus.
- **Sign of suppression (B1, B3).** Needed per unit: b for each component, kernel minimum and maximum, net kernel sum, and latency at the largest absolute lobe.
- **fig5c and fig5d under 24 lags.** Needed: all five splits.
- **fig7a on all data.** Needed: the error table and the count of significant nontranslational correlations.
- **Alternated refit for fig5b.** It is computed for every split but printed only for split 0.
- **Values read from figures.** I did not re-measure those in the claims file against the PDF.
